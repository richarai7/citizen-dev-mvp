import logging
import json
import azure.functions as func
from datetime import datetime


def main(req: func.HttpRequest) -> func.HttpResponse:
    """
    Merges two CSVs on a common key column.
    POST body JSON:
    {
        "csv1": "id,name\\n1,Alice\\n2,Bob",
        "csv2": "id,amount\\n1,100\\n2,200",
        "key_column": "id",
        "join_type": "inner"  // or "left", "right"
    }
    """
    logging.info('MergeCsv triggered')
    
    try:
        req_body = req.get_json()
        csv1 = req_body.get('csv1', '')
        csv2 = req_body.get('csv2', '')
        key_column = req_body.get('key_column', '')
        join_type = req_body.get('join_type', 'inner')
        
        if not csv1 or not csv2 or not key_column:
            return func.HttpResponse(
                json.dumps({"error": "csv1, csv2, and key_column are required"}),
                mimetype='application/json',
                status_code=400
            )
        
        # Parse CSV1
        lines1 = csv1.strip().split('\n')
        headers1 = [h.strip() for h in lines1[0].split(',')]
        data1 = {}
        
        if key_column not in headers1:
            return func.HttpResponse(
                json.dumps({"error": f"key_column '{key_column}' not found in csv1"}),
                mimetype='application/json',
                status_code=400
            )
        
        for line in lines1[1:]:
            if line.strip():
                values = [v.strip() for v in line.split(',')]
                row = dict(zip(headers1, values))
                data1[row[key_column]] = row
        
        # Parse CSV2
        lines2 = csv2.strip().split('\n')
        headers2 = [h.strip() for h in lines2[0].split(',')]
        data2 = {}
        
        if key_column not in headers2:
            return func.HttpResponse(
                json.dumps({"error": f"key_column '{key_column}' not found in csv2"}),
                mimetype='application/json',
                status_code=400
            )
        
        for line in lines2[1:]:
            if line.strip():
                values = [v.strip() for v in line.split(',')]
                row = dict(zip(headers2, values))
                data2[row[key_column]] = row
        
        # Merge
        merged_headers = list(headers1)
        for h in headers2:
            if h not in merged_headers:
                merged_headers.append(h)
        
        merged_rows = []
        
        if join_type == 'inner':
            keys = set(data1.keys()) & set(data2.keys())
        elif join_type == 'left':
            keys = set(data1.keys())
        elif join_type == 'right':
            keys = set(data2.keys())
        else:
            keys = set(data1.keys()) | set(data2.keys())  # outer
        
        for key in keys:
            row = {}
            if key in data1:
                row.update(data1[key])
            if key in data2:
                row.update(data2[key])
            merged_rows.append(row)
        
        # Convert to CSV
        result_csv = ','.join(merged_headers) + '\n'
        for row in merged_rows:
            result_csv += ','.join(str(row.get(h, '')) for h in merged_headers) + '\n'
        
        return func.HttpResponse(
            json.dumps({
                "merged_csv": result_csv.strip(),
                "row_count": len(merged_rows),
                "columns": merged_headers,
                "join_type": join_type,
                "timestamp": datetime.utcnow().isoformat()
            }),
            mimetype='application/json'
        )
        
    except ValueError as e:
        logging.exception('Invalid JSON in request')
        return func.HttpResponse(
            json.dumps({"error": "Invalid JSON"}),
            mimetype='application/json',
            status_code=400
        )
    except Exception as e:
        logging.exception('Error merging CSVs')
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            mimetype='application/json',
            status_code=500
        )
