# PowerShell Test Commands (No curl required)

# Test 1: Hello endpoint (no parameters - should return "Hello, Ray!")
Invoke-RestMethod -Uri "http://localhost:7071/api/hello"

# Test 2: Hello with name parameter
Invoke-RestMethod -Uri "http://localhost:7071/api/hello?name=Alice"

# Test 3: Hello with JSON body
$body = @{ name = "Bob" } | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:7071/api/hello" -Method Post -Body $body -ContentType "application/json"

# Test 4: Generate sample CSV
Invoke-RestMethod -Uri "http://localhost:7071/api/generate_sample"

# Test 5: Process CSV from file
$csv = Get-Content "..\..\docs\sample.csv" -Raw
Invoke-RestMethod -Uri "http://localhost:7071/api/process_csv" -Method Post -Body $csv -ContentType "text/csv"

# Test 6: Generate and process CSV in one command
$sampleCsv = Invoke-RestMethod -Uri "http://localhost:7071/api/generate_sample"
Invoke-RestMethod -Uri "http://localhost:7071/api/process_csv" -Method Post -Body $sampleCsv -ContentType "text/csv"

# Alternative using Invoke-WebRequest (more detailed response)
$response = Invoke-WebRequest -Uri "http://localhost:7071/api/hello"
Write-Host "Status Code: $($response.StatusCode)"
Write-Host "Content: $($response.Content)"
