from src.pipeline import run_pipeline

if __name__ == "__main__":
    before, after = run_pipeline(
        "data/raw/NYC311data.csv",
        "data/processed/clean.csv",
        "data/processed/report.txt",
    )
    print("Before:", before)
    print("After:", after)