# HTTP Trigger Functions Reference

This document describes all available HTTP triggers in the Function App.

---

## Basic Functions

### 1. **hello** (GET/POST)
Simple greeting function for testing connectivity.

**Endpoint**: `/api/hello`

**Methods**: GET, POST

**Parameters**:
- Query param: `?name=YourName`
- JSON body: `{"name": "YourName"}`

**Example**:
```
GET /api/hello?name=Ray
```

**Response**:
```
Hello, Ray! This is the prototype HTTP trigger.
```

---

### 2. **generate_sample** (GET)
Generates a sample CSV for testing.

**Endpoint**: `/api/generate_sample`

**Methods**: GET

**Response**: CSV content with sample data

**Example**:
```
GET /api/generate_sample
```

---

## CSV Processing Functions

### 3. **process_csv** (POST)
Analyzes CSV and returns summary statistics.

**Endpoint**: `/api/process_csv`

**Methods**: POST

**Content-Type**: `text/csv`

**Request Body**: Raw CSV content

**Response**:
```json
{
  "row_count": 5,
  "columns": ["id", "name", "amount"],
  "numeric": {
    "amount": {
      "sum": 950.0,
      "mean": 190.0,
      "min": 100.0,
      "max": 300.0
    }
  }
}
```

**Use Case**: Ray uploads a CSV and wants quick summary statistics

---

### 4. **validate_csv_schema** (POST)
Validates CSV structure against expected schema.

**Endpoint**: `/api/validate_csv_schema`

**Methods**: POST

**Content-Type**: `application/json`

**Request Body**:
```json
{
  "csv_content": "id,name,amount\n1,Alice,100",
  "expected_columns": ["id", "name", "amount", "category"],
  "required_columns": ["id", "name"]
}
```

**Response**:
```json
{
  "valid": false,
  "actual_columns": ["id", "name", "amount"],
  "expected_columns": ["id", "name", "amount", "category"],
  "required_columns": ["id", "name"],
  "missing_required": [],
  "missing_expected": ["category"],
  "extra_columns": [],
  "row_count": 1,
  "timestamp": "2025-10-15T02:35:00.000Z"
}
```

**Use Case**: Ray wants to ensure uploaded CSV matches expected format before processing

---

### 5. **transform_csv** (POST)
Transforms CSV data by adding columns or filtering rows.

**Endpoint**: `/api/transform_csv`

**Methods**: POST

**Content-Type**: `application/json`

**Request Body**:
```json
{
  "csv_content": "id,name,amount\n1,Alice,100\n2,Bob,200\n3,Carol,300",
  "operations": [
    {
      "type": "add_column",
      "name": "tax",
      "formula": "amount * 0.07"
    },
    {
      "type": "filter",
      "column": "amount",
      "operator": ">",
      "value": 150
    }
  ]
}
```

**Supported Operations**:
- `add_column`: Add calculated column with formula
- `filter`: Filter rows based on conditions

**Filter Operators**: `>`, `<`, `>=`, `<=`, `==`, `!=`

**Response**:
```json
{
  "transformed_csv": "id,name,amount,tax\n2,Bob,200,14.0\n3,Carol,300,21.0",
  "row_count": 2,
  "columns": ["id", "name", "amount", "tax"],
  "timestamp": "2025-10-15T02:35:00.000Z"
}
```

**Use Case**: Ray needs to calculate tax on amounts and filter high-value transactions

---

### 6. **csv_to_json** (POST)
Converts CSV to JSON format.

**Endpoint**: `/api/csv_to_json`

**Methods**: POST

**Content-Type**: `text/csv`

**Query Params**:
- `?format=array` (default) - Returns array of objects
- `?format=object` - Returns object keyed by first column

**Request Body**: Raw CSV content

**Response** (format=array):
```json
{
  "data": [
    {"id": 1, "name": "Alice", "amount": 100},
    {"id": 2, "name": "Bob", "amount": 200}
  ],
  "row_count": 2,
  "columns": ["id", "name", "amount"],
  "format": "array",
  "timestamp": "2025-10-15T02:35:00.000Z"
}
```

**Use Case**: Ray needs JSON format for API integration or Power BI

---

### 7. **merge_csv** (POST)
Merges two CSVs on a common key column.

**Endpoint**: `/api/merge_csv`

**Methods**: POST

**Content-Type**: `application/json`

**Request Body**:
```json
{
  "csv1": "id,name\n1,Alice\n2,Bob",
  "csv2": "id,amount\n1,100\n2,200",
  "key_column": "id",
  "join_type": "inner"
}
```

**Join Types**:
- `inner`: Only matching rows from both CSVs
- `left`: All rows from csv1, matching from csv2
- `right`: All rows from csv2, matching from csv1
- `outer`: All rows from both CSVs

**Response**:
```json
{
  "merged_csv": "id,name,amount\n1,Alice,100\n2,Bob,200",
  "row_count": 2,
  "columns": ["id", "name", "amount"],
  "join_type": "inner",
  "timestamp": "2025-10-15T02:35:00.000Z"
}
```

**Use Case**: Ray has customer data in one CSV and transaction data in another, needs to merge them

---

### 8. **test_page** (GET)
Interactive browser-based test UI for all functions.

**Endpoint**: `/api/test_page`

**Methods**: GET

**Response**: HTML page with test buttons

**Usage**: Open `http://localhost:7071/api/test_page` in browser

---

## Common Patterns for Citizen Developers

### Pattern 1: Validate → Transform → Process
```
1. Upload CSV
2. Call validate_csv_schema to check format
3. Call transform_csv to add calculated columns
4. Call process_csv to get summary stats
```

### Pattern 2: Generate → Test → Validate
```
1. Call generate_sample to get test data
2. Modify locally
3. Call validate_csv_schema to ensure format
```

### Pattern 3: Merge → Convert → Analyze
```
1. Call merge_csv to combine datasets
2. Call csv_to_json for API integration
3. Call process_csv for analytics
```

---

## Error Handling

All functions return appropriate HTTP status codes:
- `200` - Success
- `400` - Bad Request (invalid input)
- `500` - Internal Server Error

Error responses include:
```json
{
  "error": "Description of what went wrong"
}
```

---

## Example Copilot Prompts for Ray

**Validate a CSV**:
> "Check if my CSV has columns id, name, and amount. The id and name are required."

**Add calculated column**:
> "Add a 'total_with_tax' column that multiplies amount by 1.07"

**Filter data**:
> "Keep only rows where amount is greater than 500"

**Merge datasets**:
> "Merge my customer CSV with transaction CSV using customer_id as the key"

**Convert format**:
> "Convert my CSV to JSON so I can send it to an API"
