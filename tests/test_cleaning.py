import pandas as pd

from src.cleaning import remove_duplicates, strip_whitespace, drop_empty_columns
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