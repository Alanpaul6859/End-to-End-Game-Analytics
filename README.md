# Game Analytics: Unlocking Tennis Data (Mock Sportradar Project)

This repository is a self-contained, **mock-data** implementation of the
*Game Analytics: Unlocking Tennis Data with Sportradar API* project.

It simulates Sportradar API responses for:
- Competitions
- Complexes & Venues
- Doubles Competitor Rankings

and loads them into a SQL database (SQLite for simplicity), then exposes an
interactive Streamlit app for analysis.

## Tech Stack

- Python 3.9+
- SQLite (via SQLAlchemy)
- Streamlit
- Pandas

## Project Structure

```text
tennis_analytics_mock/
├── app.py                     # Streamlit application
├── config.py                  # DB configuration
├── db.py                      # SQLAlchemy engine helper
├── load_mock_data.py          # Create tables & load mock data
├── mock_data.py               # Realistic ATP/WTA-style mock data
├── requirements.txt
├── sql/
│   ├── create_tables.sql
│   ├── competitions_queries.sql
│   ├── complexes_venues_queries.sql
│   ├── competitor_rankings_queries.sql
└── data/
    ├── competitions_mock.json
    ├── complexes_mock.json
    ├── doubles_rankings_mock.json
```

## Setup Instructions

1. **Create virtual environment (optional but recommended)**

   ```bash
   python -m venv .venv
   source .venv/bin/activate    # Linux / macOS
   # .venv\Scripts\activate   # Windows
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database with mock data**

   ```bash
   python load_mock_data.py
   ```

   This will create a local SQLite DB file `tennis.db` and populate all tables:

   - `categories`
   - `competitions`
   - `complexes`
   - `venues`
   - `competitors`
   - `competitor_rankings`

4. **Run the Streamlit app**

   ```bash
   streamlit run app.py
   ```

5. **Open in browser**

   Streamlit will print a local URL like `http://localhost:8501`. Open it in your browser to use the dashboard.

## Notes

- The structure closely follows the assignment specification (SportRadar Tennis APIs) but uses local mock JSON instead of real API calls.
- You can later replace `mock_data.py` with true API integration if you obtain a real Sportradar key.
- All required SQL queries are in the `sql/` folder for direct submission.
