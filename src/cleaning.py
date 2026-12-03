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