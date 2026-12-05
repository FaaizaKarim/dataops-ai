import pandas as pd
import numpy as np
import html
from src.regex_rules import HTML_ENTITY_PATTERN
from src.schema import SCHEMA

def drop_empty_columns(df, log, threshold=0.99):
    empty_share = df.isna().mean()
    to_drop = empty_share[empty_share >= threshold].index.tolist()
    cleaned = df.drop(columns=to_drop)
    log.add(
        "drop_empty_columns",
        f"Removed {len(to_drop)} columns: {to_drop}",
        f"{int(threshold * 100)} percent or more values missing",
    )
    return cleaned, to_drop


def fill_missing_values(df, log):
    df = df.copy()
    n_desc = int(df["Descriptor"].isna().sum())
    df["Descriptor"] = df["Descriptor"].fillna("Unknown")
    log.add("fill_descriptor", f"Filled {n_desc} values with Unknown", "Text column, only 2 percent missing")
    n_y = int(df["Y Coordinate (State Plane)"].isna().sum())
    median_y = df["Y Coordinate (State Plane)"].median()
    df["Y Coordinate (State Plane)"] = df["Y Coordinate (State Plane)"].fillna(median_y)
    log.add("fill_y_coordinate", f"Filled {n_y} values with median {median_y}", "Number column, median is safe from outliers")
    return df

def remove_duplicates(df, log):
    n_before = len(df)
    deduped = df.drop_duplicates()
    n_removed = n_before - len(deduped)
    log.add("remove_duplicates", f"Removed {n_removed} duplicate rows", "Exact duplicate rows found" if n_removed else "No exact duplicate rows found")
    return deduped

def strip_whitespace(df, log):
    df = df.copy()
    text_cols = df.select_dtypes(include="object").columns
    n_changed = 0
    for col in text_cols:
        original = df[col]
        stripped = original.str.strip()
        n_changed += int((original.fillna("") != stripped.fillna("")).sum())
        df[col] = stripped
    log.add("strip_whitespace", f"Changed {n_changed} values", "Removed leading and trailing spaces from text columns")
    return df

def cast_dates(df, log, columns):
    df = df.copy()
    for col in columns:
        s = df[col]
        has_slash = s.str.contains("/", na=False)
        a = pd.to_datetime(s.where(has_slash), format="%m/%d/%Y %I:%M:%S %p", errors="coerce")
        b = pd.to_datetime(s.where(~has_slash), format="%m-%d-%y %H:%M", errors="coerce")
        parsed = a.fillna(b)
        failed = int((parsed.isna() & s.notna()).sum())
        df[col] = parsed
        log.add("cast_dates", f"{col}: {failed} values could not be converted", "Converted text to datetime using two known formats")
    return df


def flag_outliers_iqr(df, log, column, factor=1.5):
    df = df.copy()
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    upper = q3 + factor * (q3 - q1)
    flag = np.where(df[column].isna(), False, df[column] > upper)
    df["is_outlier"] = flag
    n_flagged = int(flag.sum())
    log.add("flag_outliers_iqr", f"{column}: flagged {n_flagged} values above {round(float(upper), 2)}", "IQR rule, flagged only and not removed")
    return df


def fix_html_entities(df, log):
    df = df.copy()
    pattern = HTML_ENTITY_PATTERN
    total = 0
    for col in df.select_dtypes(include="object").columns:
        has_entity = df[col].str.contains(pattern, regex=True, na=False)
        n = int(has_entity.sum())
        if n:
            df.loc[has_entity, col] = df.loc[has_entity, col].map(lambda v: html.unescape(v.lower()).upper())
            total += n
    log.add("fix_html_entities", f"Fixed {total} values with HTML entities", "Converted entities like &AACUTE; to real characters")
    return df

def enforce_schema(df, log, schema=SCHEMA):
    df = df.copy()
    for col, kind in schema.items():
        if col not in df.columns:
            continue
        before_missing = int(df[col].isna().sum())
        if kind == "zip":
            nums = pd.to_numeric(df[col], errors="coerce")
            df[col] = nums.astype("Int64").astype("string")
        elif kind == "int":
            df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
        elif kind == "float":
            df[col] = pd.to_numeric(df[col], errors="coerce").astype("float64")
        failed = int(df[col].isna().sum()) - before_missing
        log.add("enforce_schema", f"{col} -> {kind}: {failed} values could not be converted", "Type set from schema file")
    return df