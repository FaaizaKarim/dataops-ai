# DataOps AI

A data quality pipeline that turns messy raw CSV data into clean, validated, analysis-ready data.

Tested on the NYC 311 Service Requests dataset (300,698 rows, 53 columns).

Quality score improved from 90.9 to 98.1, and every cleaning decision is recorded in an audit report.

## Tech Stack

- Python 3.10
- Pandas and NumPy for cleaning and vectorised operations
- Regex for HTML entity and text cleaning
- pytest for tests
- Git and GitHub for version control

## How to Run

1. Clone the repo and open the folder.
2. Create and activate a virtual environment:
   `python -m venv venv` then `venv\Scripts\activate`
3. Install packages: `pip install pandas numpy pytest`
4. Put the dataset file `NYC311data.csv` inside `data/raw/`.
5. Run the pipeline: `python main.py`
6. Run the tests: `python -m pytest tests`

The cleaned file and the audit report are saved in `data/processed/`.