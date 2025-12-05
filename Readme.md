# Weather Fetcher (s3-backup-tool)

A tiny Python CLI that looks up the current weather for a given city using the
Open-Meteo public API (no API key required). The script is named `s3_backup.py`.

## Files

- `s3_backup.py` — CLI script. Accepts a city name as a command-line argument or
  runs interactively.
- `requirements.txt` — Python runtime dependencies.

## Requirements

- Python 3.8+ (a virtual environment is recommended)
- `requests` (listed in `requirements.txt`)

## Setup

1. (Optional) Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Running

- Interactive (prompts for a city):

```powershell
python s3_backup.py
```

- Pass city as an argument:

```powershell
python s3_backup.py London
```

- Using the included virtualenv Python (example path on Windows):

```powershell
C:/Users/akhil/OneDrive/Desktop/s3-backup-tool/.venv/Scripts/python.exe s3_backup.py Paris
```

## Example output

```
Weather in Paris:
Temperature: 3.3°C
Windspeed : 2.9 km/h
Condition : 45
```

## Pushing to GitHub

If you want to push these changes to your GitHub repository, the typical sequence
of commands is:

```powershell
# Stage changes
git add .

# Create a commit
git commit -m "Add weather CLI, README, and requirements"

# If you haven't set the remote yet, add it (replace URL with your repo URL)
# git remote add origin https://github.com/<username>/<repo>.git

# Push to the current branch (develop)
git push origin develop
```

If you'd like, I can also create a suggested `.gitignore` or rename
`s3_backup.py` to `weather_cli.py` before you push. Tell me what you'd prefer.# Weather Fetcher

A simple Python script that fetches real-time weather for any city using the
Open-Meteo public API (no API key required).

---

## 🚀 Features

- Converts city name to latitude/longitude
- Fetches live temperature, wind speed, and weather conditions
- Uses Open-Meteo: a free weather API
- Beginner-friendly and easy to extend

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run the script

- Interactive mode (prompts for a city):

```
python s3_backup.py
```

- Pass city as an argument:

```
python s3_backup.py London
```

Note: The repository's script file is named `s3_backup.py` and uses the Open-Meteo
public API (no API key required). If you use the provided virtualenv, run the
script with its Python executable: e.g.

```
C:/Users/akhil/OneDrive/Desktop/s3-backup-tool/.venv/Scripts/python.exe s3_backup.py Paris
```
