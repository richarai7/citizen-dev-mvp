import azure.functions as func


def main(req: func.HttpRequest) -> func.HttpResponse:
    html = """<!DOCTYPE html>
<html>
<head>
    <title>Test Azure Functions</title>
    <style>
        body { font-family: Arial, sans-serif; padding: 20px; max-width: 800px; margin: 0 auto; }
        button { padding: 10px 20px; margin: 10px 5px; font-size: 16px; cursor: pointer; 
                 background: #0078d4; color: white; border: none; border-radius: 4px; }
        button:hover { background: #106ebe; }
        .result { background: #f0f0f0; padding: 15px; margin: 10px 0; border-radius: 5px; 
                  white-space: pre-wrap; font-family: monospace; }
        .success { background: #d4edda; color: #155724; }
        .error { background: #f8d7da; color: #721c24; }
        h2 { color: #333; margin-top: 30px; }
        .status { background: #17a2b8; color: white; padding: 10px; border-radius: 5px; margin: 20px 0; }
    </style>
</head>
<body>
    <h1>🚀 Azure Functions Test Page</h1>
    <div class="status">✅ You're running this from the function app itself!</div>
    
    <h2>Test 1: Hello Endpoint</h2>
    <button onclick="testHello()">Test Hello (default)</button>
    <button onclick="testHelloWithName()">Test Hello (with name)</button>
    <div id="result1" class="result">Click a button to test...</div>
    
    <h2>Test 2: Generate Sample CSV</h2>
    <button onclick="testGenerateSample()">Generate Sample CSV</button>
    <div id="result2" class="result">Click a button to test...</div>
    
    <h2>Test 3: Process CSV (POST)</h2>
    <button onclick="testProcessCsv()">Process Sample CSV</button>
    <div id="result3" class="result">Click a button to test...</div>
    
    <h2>Test 4: Validate CSV Schema</h2>
    <button onclick="testValidateSchema()">Validate CSV Schema</button>
    <div id="result4" class="result">Click a button to test...</div>
    
    <h2>Test 5: Transform CSV</h2>
    <button onclick="testTransformCsv()">Transform CSV (Add Tax Column)</button>
    <div id="result5" class="result">Click a button to test...</div>
    
    <h2>Test 6: CSV to JSON</h2>
    <button onclick="testCsvToJson()">Convert CSV to JSON</button>
    <div id="result6" class="result">Click a button to test...</div>
    
    <h2>Test 7: Merge CSVs</h2>
    <button onclick="testMergeCsv()">Merge Two CSVs</button>
    <div id="result7" class="result">Click a button to test...</div>

    <script>
        async function testHello() {
            const result = document.getElementById('result1');
            result.textContent = '⏳ Testing...';
            try {
                const response = await fetch('/api/hello');
                const text = await response.text();
                result.className = 'result success';
                result.textContent = `✅ Success! Status: ${response.status}\\n\\n${text}`;
            } catch (error) {
                result.className = 'result error';
                result.textContent = `❌ Error: ${error.message}`;
            }
        }

        async function testHelloWithName() {
            const result = document.getElementById('result1');
            result.textContent = '⏳ Testing...';
            try {
                const response = await fetch('/api/hello?name=Alice');
                const text = await response.text();
                result.className = 'result success';
                result.textContent = `✅ Success! Status: ${response.status}\\n\\n${text}`;
            } catch (error) {
                result.className = 'result error';
                result.textContent = `❌ Error: ${error.message}`;
            }
        }

        async function testGenerateSample() {
            const result = document.getElementById('result2');
            result.textContent = '⏳ Generating...';
            try {
                const response = await fetch('/api/generate_sample');
                const text = await response.text();
                result.className = 'result success';
                result.textContent = `✅ Success! Status: ${response.status}\\n\\n${text}`;
            } catch (error) {
                result.className = 'result error';
                result.textContent = `❌ Error: ${error.message}`;
            }
        }

        async function testProcessCsv() {
            const result = document.getElementById('result3');
            result.textContent = '⏳ Processing CSV...';
            
            const csvData = `id,name,amount
1,Alice,100
2,Bob,200
3,Carol,150
4,Dave,300
5,Eve,250`;
            
            try {
                const response = await fetch('/api/process_csv', {
                    method: 'POST',
                    headers: { 'Content-Type': 'text/csv' },
                    body: csvData
                });
                const json = await response.json();
                result.className = 'result success';
                result.textContent = `✅ Success! Status: ${response.status}\\n\\n${JSON.stringify(json, null, 2)}`;
            } catch (error) {
                result.className = 'result error';
                result.textContent = `❌ Error: ${error.message}`;
            }
        }
        
        async function testValidateSchema() {
            const result = document.getElementById('result4');
            result.textContent = '⏳ Validating...';
            
            const payload = {
                csv_content: "id,name,amount\\n1,Alice,100\\n2,Bob,200",
                expected_columns: ["id", "name", "amount", "category"],
                required_columns: ["id", "name"]
            };
            
            try {
                const response = await fetch('/api/validate_csv_schema', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const json = await response.json();
                result.className = json.valid ? 'result success' : 'result error';
                result.textContent = `${json.valid ? '✅' : '⚠️'} Status: ${response.status}\\n\\n${JSON.stringify(json, null, 2)}`;
            } catch (error) {
                result.className = 'result error';
                result.textContent = `❌ Error: ${error.message}`;
            }
        }
        
        async function testTransformCsv() {
            const result = document.getElementById('result5');
            result.textContent = '⏳ Transforming...';
            
            const payload = {
                csv_content: "id,name,amount\\n1,Alice,100\\n2,Bob,200\\n3,Carol,300",
                operations: [
                    { type: "add_column", name: "tax", formula: "amount * 0.07" },
                    { type: "filter", column: "amount", operator: ">", value: 150 }
                ]
            };
            
            try {
                const response = await fetch('/api/transform_csv', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const json = await response.json();
                result.className = 'result success';
                result.textContent = `✅ Status: ${response.status}\\n\\n${JSON.stringify(json, null, 2)}`;
            } catch (error) {
                result.className = 'result error';
                result.textContent = `❌ Error: ${error.message}`;
            }
        }
        
        async function testCsvToJson() {
            const result = document.getElementById('result6');
            result.textContent = '⏳ Converting...';
            
            const csvData = `id,name,amount
1,Alice,100
2,Bob,200
3,Carol,150`;
            
            try {
                const response = await fetch('/api/csv_to_json', {
                    method: 'POST',
                    headers: { 'Content-Type': 'text/csv' },
                    body: csvData
                });
                const json = await response.json();
                result.className = 'result success';
                result.textContent = `✅ Status: ${response.status}\\n\\n${JSON.stringify(json, null, 2)}`;
            } catch (error) {
                result.className = 'result error';
                result.textContent = `❌ Error: ${error.message}`;
            }
        }
        
        async function testMergeCsv() {
            const result = document.getElementById('result7');
            result.textContent = '⏳ Merging...';
            
            const payload = {
                csv1: "id,name\\n1,Alice\\n2,Bob\\n3,Carol",
                csv2: "id,amount,status\\n1,100,active\\n2,200,active\\n4,300,pending",
                key_column: "id",
                join_type: "inner"
            };
            
            try {
                const response = await fetch('/api/merge_csv', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const json = await response.json();
                result.className = 'result success';
                result.textContent = `✅ Status: ${response.status}\\n\\n${JSON.stringify(json, null, 2)}`;
            } catch (error) {
                result.className = 'result error';
                result.textContent = `❌ Error: ${error.message}`;
            }
        }
    </script>
</body>
</html>"""
    return func.HttpResponse(html, mimetype='text/html')
