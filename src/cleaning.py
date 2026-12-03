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