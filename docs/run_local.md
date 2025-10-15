# Run locally

Prerequisites:
- Python 3.11
- Azure Functions Core Tools (v4)

From PowerShell (in repo root):

```powershell
cd "c:/Users/rrai3/Documents/Citizen Dev MVP/src/funcapp"
python -m venv .venv; .\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pytest
pytest -q
```

## Start the function app

```powershell
func start
```

## Testing endpoints (PowerShell - no curl needed)

```powershell
# Test hello endpoint
Invoke-RestMethod -Uri "http://localhost:7071/api/hello"

# Test with name parameter
Invoke-RestMethod -Uri "http://localhost:7071/api/hello?name=Alice"

# Generate sample CSV
Invoke-RestMethod -Uri "http://localhost:7071/api/generate_sample"

# Process CSV from file
$csv = Get-Content "..\..\docs\sample.csv" -Raw
Invoke-RestMethod -Uri "http://localhost:7071/api/process_csv" -Method Post -Body $csv -ContentType "text/csv"

# Generate and process CSV in one command
$sampleCsv = Invoke-RestMethod -Uri "http://localhost:7071/api/generate_sample"
Invoke-RestMethod -Uri "http://localhost:7071/api/process_csv" -Method Post -Body $sampleCsv -ContentType "text/csv"
```

**See `docs/test_commands.ps1` for more examples.**

---

## Troubleshooting: "Python was not found"

- Use the Python launcher `py` which is often available on Windows even when `python` isn't:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
py -3.11 -m pip install --upgrade pip
py -3.11 -m pip install -r requirements.txt
py -3.11 -m pip install pytest
py -3.11 -m pytest -q
```

- If `py` is not available, install Python 3.11 from https://www.python.org/downloads/windows/ and during installation choose "Add Python to PATH".

- Docker alternative (no local Python install):

```powershell
# from repo root
docker run --rm -v ${PWD}:/app -w /app/src/funcapp mcr.microsoft.com/devcontainers/python:0-3.11 bash -lc "python -m pip install -r requirements.txt pytest && pytest -q"
```

- Ensure Azure Functions Core Tools are installed for `func start`. See https://learn.microsoft.com/azure/azure-functions/functions-run-local
# Run locally

Prerequisites:
- Python 3.11
- Azure Functions Core Tools (v4)

From PowerShell (in repo root):

```powershell
cd "c:/Users/rrai3/Documents/Citizen Dev MVP/src/funcapp"
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
func start
```

To test the CSV endpoint:

```powershell
curl -X POST http://localhost:7071/api/process_csv -H "Content-Type: text/csv" --data-binary @..\..\docs\sample.csv
```
