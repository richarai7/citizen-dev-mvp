"""
Test script for process_csv endpoint
Run this after starting func with: python test_process_csv.py
"""
import urllib.request
import json

# Test data - simple CSV
csv_data = """id,name,amount
1,Alice,100
2,Bob,200
3,Carol,150
4,Dave,300
5,Eve,250"""

# Create request
url = "http://localhost:7071/api/process_csv"
headers = {
    'Content-Type': 'text/csv'
}

# Convert string to bytes
data = csv_data.encode('utf-8')

# Make request
try:
    req = urllib.request.Request(url, data=data, headers=headers, method='POST')
    with urllib.request.urlopen(req) as response:
        result = response.read().decode('utf-8')
        print("✅ Success!")
        print("\nResponse:")
        print(json.dumps(json.loads(result), indent=2))
        
except urllib.error.HTTPError as e:
    print(f"❌ HTTP Error {e.code}: {e.reason}")
    print(e.read().decode('utf-8'))
except urllib.error.URLError as e:
    print(f"❌ Connection Error: {e.reason}")
    print("\nMake sure func start is running in another terminal!")
except Exception as e:
    print(f"❌ Error: {e}")
