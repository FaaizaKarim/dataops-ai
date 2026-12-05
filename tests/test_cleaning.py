import pandas as pd
from src.cleaning import remove_duplicates, strip_whitespace, drop_empty_columns, cast_dates, enforce_schema, fill_missing_values, fix_html_entities, flag_outliers_iqr
from src.cleaning_log import CleaningLog


def test_remove_duplicates_removes_one_copy():
    df = pd.DataFrame({"name": ["Ali", "Ali", "Sara"], "age": [25, 25, 30]})
    out = remove_duplicates(df, CleaningLog())
    assert len(out) == 2

def test_strip_whitespace_removes_extra_spaces():
    df = pd.DataFrame({"name": ["Ali ", " Sara", "Omar"]})
    out = strip_whitespace(df, CleaningLog())
    assert out["name"].tolist() == ["Ali", "Sara", "Omar"]

def test_drop_empty_columns_drops_only_empty():
    df = pd.DataFrame({"a": [1, 2, 3], "b": [None, None, None]})
    out, dropped = drop_empty_columns(df, CleaningLog())
    assert list(out.columns) == ["a"]
    assert dropped == ["b"]

def test_cast_dates_handles_both_formats():
    df = pd.DataFrame({"d": ["12/31/2015 11:59:45 PM", "01-02-16 0:55"]})
    out = cast_dates(df, CleaningLog(), ["d"])
    assert out["d"].iloc[0] == pd.Timestamp("2015-12-31 23:59:45")
    assert out["d"].iloc[1] == pd.Timestamp("2016-01-02 00:55:00")

def test_enforce_schema_makes_zip_text():
    df = pd.DataFrame({"Incident Zip": [10034.0, 11105.0, None]})
    out = enforce_schema(df, CleaningLog())
    assert out["Incident Zip"].iloc[0] == "10034"
    assert out["Incident Zip"].iloc[1] == "11105"
    assert pd.isna(out["Incident Zip"].iloc[2])

def test_fill_missing_values_uses_unknown_and_median():
    df = pd.DataFrame({
        "Descriptor": ["Noise", None, "Parking"],
        "Y Coordinate (State Plane)": [10.0, None, 30.0],
    })
    out = fill_missing_values(df, CleaningLog())
    assert out["Descriptor"].tolist() == ["Noise", "Unknown", "Parking"]
    assert out["Y Coordinate (State Plane)"].tolist() == [10.0, 20.0, 30.0]

def test_fix_html_entities_converts_entity():
    df = pd.DataFrame({"street": ["YOLANDA S&AACUTE;NCHEZ PL", "MAIN STREET"]})
    out = fix_html_entities(df, CleaningLog())
    assert out["street"].tolist() == ["YOLANDA SÁNCHEZ PL", "MAIN STREET"]


def test_flag_outliers_iqr_flags_but_keeps_rows():
    df = pd.DataFrame({"x": [1, 2, 3, 4, 5, 100]})
    out = flag_outliers_iqr(df, CleaningLog(), "x")
    assert len(out) == 6
    assert out["is_outlier"].tolist() == [False, False, False, False, False, True]