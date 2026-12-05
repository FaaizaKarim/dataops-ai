from src.ingestion import load_csv
from src.cleaning import (
    cast_dates,
    enforce_schema,
    drop_empty_columns,
    fill_missing_values,
    remove_duplicates,
    strip_whitespace,
    fix_html_entities,
    flag_outliers_iqr,
)
from src.cleaning_log import CleaningLog
from src.quality import quality_score
from src.report import build_report


def run_pipeline(input_path, output_path, report_path):
    log = CleaningLog()
    df = load_csv(input_path)

    df = strip_whitespace(df, log)
    df = fix_html_entities(df, log)
    df = cast_dates(df, log, ["Created Date", "Closed Date", "Due Date", "Resolution Action Updated Date"])
    df = enforce_schema(df, log)
    before = quality_score(df)

    df, _ = drop_empty_columns(df, log)
    df = fill_missing_values(df, log)
    df = remove_duplicates(df, log)
    df["resolution_hours"] = (df["Closed Date"] - df["Created Date"]).dt.total_seconds() / 3600
    df = flag_outliers_iqr(df, log, "resolution_hours")
    after = quality_score(df)

    df.to_csv(output_path, index=False)
    outlier_info = log.entries[-1]["detail"]
    report = build_report(before, after, log, outlier_info=outlier_info)
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)
    return before, after