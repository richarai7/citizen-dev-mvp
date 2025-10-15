# Logging and Debugging Guide

## Local Development Logs

### 1. Azure Functions Core Tools Console Output
When you run `func start`, logs appear directly in the terminal/console:
- HTTP request/response info
- Function execution traces
- Python logging output (from `logging.info()`, `logging.error()`, etc.)

**Example:**
```powershell
cd "c:/Users/rrai3/Documents/Citizen Dev MVP/src/funcapp"
func start
```

All logs will stream to that terminal window in real-time.

### 2. Python Application Logs
The function code uses Python's `logging` module:
```python
import logging
logging.info('HelloHttp triggered')
logging.error('Something went wrong')
```

These appear in the `func start` console output.

### 3. Local Storage Emulator Logs (if using Azurite)
If you use `UseDevelopmentStorage=true` in `local.settings.json`, Azurite logs appear in its own console/terminal.

---

## Azure (Cloud) Logs

### 1. Application Insights (Recommended)
Connect your Function App to Application Insights for full observability:
- Live metrics
- Request traces
- Exceptions
- Custom events
- Query with Kusto (KQL)

**Portal Location:**
Azure Portal → Your Function App → Monitoring → Application Insights → Logs

**Example KQL query:**
```kusto
traces
| where timestamp > ago(1h)
| order by timestamp desc
| take 50
```

### 2. Log Stream (Real-time)
**Portal Location:**
Azure Portal → Your Function App → Monitoring → Log stream

Shows real-time logs from your deployed function app.

### 3. Diagnose and Solve Problems
**Portal Location:**
Azure Portal → Your Function App → Diagnose and solve problems

AI-powered diagnostics for common issues.

### 4. Azure CLI (from terminal)
```powershell
# View recent logs
az webapp log tail --name YOUR_FUNCTION_APP_NAME --resource-group YOUR_RG

# Download logs
az webapp log download --name YOUR_FUNCTION_APP_NAME --resource-group YOUR_RG --log-file logs.zip
```

### 5. VS Code Extension (Azure Functions)
Install the Azure Functions extension for VS Code:
- Right-click your Function App
- Select "Start Streaming Logs"

---

## Testing Your Logging

### Add More Detailed Logs
Edit your function to log more details:

**Example (process_csv):**
```python
def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info(f'ProcessCsvHttp triggered - Content-Type: {req.headers.get("Content-Type")}')
    try:
        body = req.get_body()
        logging.info(f'Received {len(body)} bytes')
        summary = summarize_csv_bytes(body)
        logging.info(f'Processed CSV: {summary["row_count"]} rows')
        return func.HttpResponse(json.dumps(summary), mimetype='application/json')
    except Exception as e:
        logging.exception('Error processing CSV')
        return func.HttpResponse(str(e), status_code=500)
```

### Test Locally and Watch Logs
```powershell
# Terminal 1: Start function app
func start

# Terminal 2: Send test request
curl http://localhost:7071/api/hello

# Check Terminal 1 for logs
```

---

## GitHub Actions Logs

Workflow execution logs are in:
**GitHub Repository → Actions tab → Select workflow run → Select job → Expand steps**

---

## Quick Reference

| Scenario | Where to Look |
|----------|---------------|
| Local development | Terminal running `func start` |
| Deployed function (real-time) | Azure Portal → Log Stream |
| Deployed function (historical) | Azure Portal → Application Insights → Logs |
| CI/CD pipeline | GitHub → Actions tab |
| Download all logs | `az webapp log download` |
| VS Code debugging | Azure Functions extension → Stream Logs |

