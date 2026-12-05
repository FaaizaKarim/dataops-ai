def quality_score(df):
    total_cells = df.shape[0] * df.shape[1]
    missing_pct = df.isna().sum().sum() / total_cells * 100
    dup_pct = df.duplicated().sum() / len(df) * 100
    invalid_pct = count_invalid_rows(df) / len(df) * 100
    completeness = 100 - missing_pct
    uniqueness = 100 - dup_pct
    validity = 100 - invalid_pct
    final = (completeness + uniqueness + validity) / 3
    return {
        "completeness": round(float(completeness), 2),
        "uniqueness": round(float(uniqueness), 2),
        "validity": round(float(validity), 2),
        "score": round(float(final), 2),
    }

def count_invalid_rows(df):
    bad = None
    if "Incident Zip" in df.columns:
        zip_bad = df["Incident Zip"].notna() & ~df["Incident Zip"].astype("string").str.fullmatch(r"\d{5}", na=False)
        bad = zip_bad if bad is None else (bad | zip_bad)
    if "Created Date" in df.columns and "Closed Date" in df.columns:
        order_bad = df["Closed Date"] < df["Created Date"]
        bad = order_bad if bad is None else (bad | order_bad)
    if "Latitude" in df.columns:
        lat_bad = df["Latitude"].notna() & ~df["Latitude"].between(40.4, 41.0)
        bad = lat_bad if bad is None else (bad | lat_bad)
    if bad is None:
        return 0
    return int(bad.sum())