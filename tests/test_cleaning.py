import pandas as pd

from src.cleaning import remove_duplicates
from src.cleaning_log import CleaningLog


def test_remove_duplicates_removes_one_copy():
    df = pd.DataFrame({"name": ["Ali", "Ali", "Sara"], "age": [25, 25, 30]})
    out = remove_duplicates(df, CleaningLog())
    assert len(out) == 2