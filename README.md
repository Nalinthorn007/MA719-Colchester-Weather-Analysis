# MA719 Final Project — Dry days and temperature in Colchester

## The question

How many days were dry in Colchester from 7 to 13 December 2026, and were the wet days colder than the dry days?

## Main finding

Five days were dry (less than 1.0 mm of precipitation) and two were wet (10 and 13 December). Wet days were warmer on average, with a mean high of 11.40 °C versus 9.48 °C on dry days and a mean low of 6.90 °C versus 2.70 °C.

## Data source

The original JSON response was saved on 16 December 2026 from the [Open-Meteo Weather Forecast API](https://open-meteo.com/en/docs) for Colchester (requested coordinates 51.89, 0.90, Europe/London). It contains seven daily maximum and minimum temperatures in °C and total precipitation in mm. Total precipitation includes rain, showers and snow.

## Files

| File | Purpose |
| --- | --- |
| `analysis.ipynb` | Loads the JSON, checks the table, compares wet and dry days, draws the chart and runs pytest. |
| `weather_colchester.json` | Original Open-Meteo response for the seven dates. |
| `weather_tools.py` | Functions to classify a day, count dry days and calculate a mean. |
| `test_weather_tools.py` | Seven pytest tests, including the 1.0 mm boundary and empty lists. |
| `requirements.txt` | Pinned Python dependencies. |
| `.python-version` | Project Python version. |
| `.gitignore` | Excludes the local environment, caches and notes. |

## Run locally

From PowerShell in this folder, create the environment with uv and open the notebook.

```powershell
uv venv --python 3.12.13 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab analysis.ipynb
```

Use **Kernel → Restart Kernel and Run All Cells**. The notebook reads the saved JSON and needs no API request. In VS Code, select `.venv/Scripts/python.exe` as the kernel. To run just the tests, use `.\.venv\Scripts\python.exe -m pytest -q`.
