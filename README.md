# Citizen Dev MVP - Function App Prototype

Prototype repository for an Azure Functions Python (isolated-style) template.

Repo layout:
- .github/ - GitHub Actions workflows
- docs/ - prompts and guidance for citizen developers
- infra/ - infra notes and ARM/Bicep placeholder
- src/funcapp/ - Azure Functions app code

This prototype includes **8 HTTP-trigger functions**:

### Basic Functions
- **HelloHttp**: a dummy HTTP trigger for local testing
- **GenerateSample**: generates sample CSV for testing
- **TestPage**: browser-based interactive test UI

### CSV Processing Functions
- **ProcessCsvHttp**: accepts CSV content (in request body) and returns summary statistics
- **ValidateCsvSchema**: validates CSV structure against expected schema
- **TransformCsv**: transforms CSV by adding calculated columns or filtering rows
- **CsvToJson**: converts CSV to JSON format (array or object)
- **MergeCsv**: merges two CSVs on a common key column (inner/left/right join)

See `docs/function_reference.md` for detailed API documentation.
See `docs/prompts_for_citizen_devs.md` for example prompts and usage.
