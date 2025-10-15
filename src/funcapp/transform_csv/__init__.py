import logging
import json
import azure.functions as func
from datetime import datetime


def main(req: func.HttpRequest) -> func.HttpResponse:
    """
    Transforms CSV data by applying simple operations.
    POST body JSON:
    {
        "csv_content": "id,amount\\n1,100\\n2,200",
        "operations": [
            {"type": "add_column", "name": "tax", "formula": "amount * 0.07"},
            {"type": "filter", "column": "amount", "operator": ">", "value": 150}
        ]
    }
    """
    logging.info('TransformCsv triggered')
    
    try:
        req_body = req.get_json()
        csv_content = req_body.get('csv_content', '')
        operations = req_body.get('operations', [])
        
        if not csv_content:
            return func.HttpResponse(
                json.dumps({"error": "csv_content is required"}),
                mimetype='application/json',
                status_code=400
            )
        
        lines = csv_content.strip().split('\n')
        if len(lines) == 0:
            return func.HttpResponse(
                json.dumps({"error": "Empty CSV"}),
                mimetype='application/json',
                status_code=400
            )
        
        headers = [h.strip() for h in lines[0].split(',')]
        rows = []
        
        # Parse rows
        for line in lines[1:]:
            if line.strip():
                values = [v.strip() for v in line.split(',')]
                row = dict(zip(headers, values))
                # Convert numeric strings to numbers
                for key in row:
                    try:
                        row[key] = float(row[key]) if '.' in row[key] else int(row[key])
                    except (ValueError, AttributeError):
                        pass  # Keep as string
                rows.append(row)
        
        # Apply operations
        for op in operations:
            op_type = op.get('type')
            
            if op_type == 'add_column':
                col_name = op.get('name')
                formula = op.get('formula')
                for row in rows:
                    try:
                        # Simple eval (prototype only - not production safe!)
                        result = eval(formula, {"__builtins__": {}}, row)
                        row[col_name] = round(result, 2) if isinstance(result, float) else result
                    except:
                        row[col_name] = None
                if col_name not in headers:
                    headers.append(col_name)
            
            elif op_type == 'filter':
                column = op.get('column')
                operator = op.get('operator')
                value = op.get('value')
                
                filtered_rows = []
                for row in rows:
                    row_val = row.get(column)
                    if row_val is None:
                        continue
                    
                    keep = False
                    if operator == '>':
                        keep = row_val > value
                    elif operator == '<':
                        keep = row_val < value
                    elif operator == '>=':
                        keep = row_val >= value
                    elif operator == '<=':
                        keep = row_val <= value
                    elif operator == '==':
                        keep = row_val == value
                    elif operator == '!=':
                        keep = row_val != value
                    
                    if keep:
                        filtered_rows.append(row)
                
                rows = filtered_rows
        
        # Convert back to CSV
        result_csv = ','.join(headers) + '\n'
        for row in rows:
            result_csv += ','.join(str(row.get(h, '')) for h in headers) + '\n'
        
        return func.HttpResponse(
            json.dumps({
                "transformed_csv": result_csv.strip(),
                "row_count": len(rows),
                "columns": headers,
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
        logging.exception('Error transforming CSV')
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            mimetype='application/json',
            status_code=500
        )
