# Prompts and Guidance for Citizen Developers

This document contains example prompts and usage patterns for Ray (the citizen developer) to interact with the prototype Function App.

## Quick Start: Test All Functions

Open in your browser: `http://localhost:7071/api/test_page`

This interactive page lets you test all functions with one click!

---

## Function 1: Process CSV (Summary Statistics)

### What it does
Analyzes your CSV and returns row count, column names, and statistics (sum, mean, min, max) for numeric columns.

### Example Copilot Prompt
"Ray has a CSV with sales data. Show me the total revenue, average order value, and number of transactions."

### Usage
```powershell
$csv = Get-Content "sales.csv" -Raw
Invoke-RestMethod -Uri "http://localhost:7071/api/process_csv" -Method Post -Body $csv -ContentType "text/csv"
```

---

## Function 2: Validate CSV Schema

### What it does
Checks if your CSV has the expected columns and identifies missing or extra columns.

### Example Copilot Prompt
"Before processing Ray's customer CSV, verify it has these required columns: customer_id, name, email. It should also have phone and address but those are optional."

### Usage
```powershell
$payload = @{
    csv_content = "customer_id,name,email\n1,Alice,alice@example.com"
    expected_columns = @("customer_id", "name", "email", "phone", "address")
    required_columns = @("customer_id", "name", "email")
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:7071/api/validate_csv_schema" -Method Post -Body $payload -ContentType "application/json"
```

---

## Function 3: Transform CSV

### What it does
Adds calculated columns or filters rows based on conditions.

### Example Copilot Prompts

**Add calculated column:**
> "Ray needs to add a 'total_with_tax' column that's the amount multiplied by 1.07"

**Filter rows:**
> "Keep only orders where the amount is greater than 500"

**Combine operations:**
> "Add a discount column (amount * 0.10), then keep only rows where the final price (amount - discount) is over 100"

### Usage
```powershell
$payload = @{
    csv_content = "id,amount\n1,100\n2,600\n3,300"
    operations = @(
        @{
            type = "add_column"
            name = "tax"
            formula = "amount * 0.07"
        },
        @{
            type = "filter"
            column = "amount"
            operator = ">"
            value = 200
        }
    )
} | ConvertTo-Json -Depth 5

Invoke-RestMethod -Uri "http://localhost:7071/api/transform_csv" -Method Post -Body $payload -ContentType "application/json"
```

---

## Function 4: CSV to JSON

### What it does
Converts CSV to JSON format for API integration or Power BI.

### Example Copilot Prompt
"Convert Ray's customer CSV to JSON so he can POST it to the CRM API"

### Usage
```powershell
# Array format (default)
$csv = Get-Content "customers.csv" -Raw
Invoke-RestMethod -Uri "http://localhost:7071/api/csv_to_json" -Method Post -Body $csv -ContentType "text/csv"

# Object format (keyed by first column)
Invoke-RestMethod -Uri "http://localhost:7071/api/csv_to_json?format=object" -Method Post -Body $csv -ContentType "text/csv"
```

---

## Function 5: Merge CSVs

### What it does
Combines two CSVs on a common key column (like Excel VLOOKUP or SQL JOIN).

### Example Copilot Prompts

**Inner join:**
> "Ray has a customer CSV (customer_id, name) and an orders CSV (customer_id, amount). Merge them to show customer names with their order amounts."

**Left join:**
> "Merge customer and orders CSVs, but keep all customers even if they have no orders"

### Usage
```powershell
$payload = @{
    csv1 = "id,name\n1,Alice\n2,Bob"
    csv2 = "id,amount\n1,100\n2,200"
    key_column = "id"
    join_type = "inner"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:7071/api/merge_csv" -Method Post -Body $payload -ContentType "application/json"
```

---

## Common Workflows for Ray

### Workflow 1: Clean and Analyze Sales Data
1. **Validate** the CSV has required columns (product_id, quantity, price)
2. **Transform** to add total_amount column (quantity * price)
3. **Filter** to keep only orders over $100
4. **Process** to get summary statistics

### Workflow 2: Prepare Data for API
1. **Merge** customer and transaction CSVs
2. **Transform** to add calculated fields
3. **Convert** to JSON format
4. POST to external API

### Workflow 3: Monthly Report Generation
1. **Generate** sample data for testing
2. **Transform** to add month/quarter columns
3. **Process** to get totals and averages
4. **Convert** to JSON for Power BI

---

## Example: Complete Data Pipeline

```powershell
# Step 1: Validate input
$validatePayload = @{
    csv_content = Get-Content "sales.csv" -Raw
    required_columns = @("order_id", "amount", "date")
} | ConvertTo-Json

$validation = Invoke-RestMethod -Uri "http://localhost:7071/api/validate_csv_schema" `
    -Method Post -Body $validatePayload -ContentType "application/json"

if ($validation.valid) {
    # Step 2: Transform - add tax column
    $transformPayload = @{
        csv_content = Get-Content "sales.csv" -Raw
        operations = @(
            @{ type = "add_column"; name = "tax"; formula = "amount * 0.07" }
        )
    } | ConvertTo-Json -Depth 5
    
    $transformed = Invoke-RestMethod -Uri "http://localhost:7071/api/transform_csv" `
        -Method Post -Body $transformPayload -ContentType "application/json"
    
    # Step 3: Get summary
    $summary = Invoke-RestMethod -Uri "http://localhost:7071/api/process_csv" `
        -Method Post -Body $transformed.transformed_csv -ContentType "text/csv"
    
    Write-Host "Total Revenue: $($summary.numeric.amount.sum)"
    Write-Host "Total Tax: $($summary.numeric.tax.sum)"
}
```

---

## Tips for Using Copilot

When asking Copilot to help with these functions:

1. **Be specific about columns**: "My CSV has columns: id, name, amount"
2. **Describe the goal**: "I want to calculate tax at 7% and filter amounts over 100"
3. **Mention the output format**: "Return as JSON" or "Keep as CSV"
4. **Include sample data**: "Here's a sample row: 1,Alice,100"

### Good Prompt Examples

✅ "Add a 'commission' column that's 5% of the sale_amount, then keep only rows where commission > 50"

✅ "Merge employee.csv (emp_id, name) with payroll.csv (emp_id, salary) using emp_id as the key"

✅ "Check if my uploaded CSV has all required columns: customer_id, order_date, and total_amount"

✅ "Convert my product CSV to JSON array format so I can send it to the inventory API"

### Prompts to Avoid

❌ "Process my data" (too vague)
❌ "Fix my CSV" (what needs fixing?)
❌ "Make it better" (what does better mean?)

---

## Getting Help

- **API Reference**: See `docs/function_reference.md` for detailed parameters
- **Test UI**: Use `http://localhost:7071/api/test_page` to experiment
- **REST Client**: Open `tests.http` in VS Code with REST Client extension
- **Logs**: Check the terminal running `func start` for error messages
