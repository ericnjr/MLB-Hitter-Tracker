# MLB Hitter Analytics

A Python application that retrieves MLB Statcast data for any hitter and generates season‑by‑season analytics, percentile trends, and comparison charts. The app includes a simple Tkinter interface and a multi‑tab dashboard for visualizing hitter performance.

## Features

- Search any MLB hitter by name  
- Automatic Statcast data retrieval (2015–2024)  
- Season‑level summaries (EV, LA, xwOBA, xBA, xSLG, batted balls)  
- Custom analytics:
  - Power Index  
  - Contact Index  
  - Production Index  
  - Value Index  
  - Rolling averages  
  - Percentiles  
  - Consistency, peak, and trend scores  
- Interactive dashboard with:
  - **Dashboard tab** — value, production, power, and contact index charts  
  - **Trends tab** — percentile trends across seasons  
  - **Comparison tab** — compare two hitters side‑by‑side  

## Project Structure

```
app/
 ├── analytics.py      # Computes all indices, percentiles, rolling metrics
 ├── data.py           # Player lookup + Statcast ingestion + season summary
 ├── comparison.py     # Compare two hitters
 ├── visuals.py        # Tkinter + Matplotlib dashboard (3 tabs)
 ├── ui.py             # Simple search window
 └── main.py           # App entry point
```

## Installation

```bash
git clone https://github.com/<your-username>/<repo>.git
cd <repo>
pip install -r requirements.txt
```

## Running the App

```bash
python app/main.py
```

A small search window will open. Enter a hitter’s name (e.g., `Aaron Judge`) to load the dashboard.

## Requirements

- Python 3.9+  
- pybaseball  
- pandas  
- numpy  
- matplotlib  
- tkinter (included with most Python installations)

## Notes

- Statcast data is fetched live using `pybaseball.statcast_batter`.  
- Analytics are computed per season and displayed in the dashboard.  
- Comparison mode supports any two hitters with available Statcast data.

## License

MIT License
