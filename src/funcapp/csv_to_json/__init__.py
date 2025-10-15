import logging
import json
import azure.functions as func
from datetime import datetime


def main(req: func.HttpRequest) -> func.HttpResponse:
    """
    Converts CSV to JSON array of objects.
    POST body: CSV content
    Query param: ?format=array (default) or ?format=object
    """
    logging.info('CsvToJson triggered')
    
    try:
        csv_content = req.get_body().decode('utf-8')
        output_format = req.params.get('format', 'array')
        
        if not csv_content.strip():
            return func.HttpResponse(
                json.dumps({"error": "Empty CSV content"}),
                mimetype='application/json',
                status_code=400
            )
        
        lines = csv_content.strip().split('\n')
        headers = [h.strip() for h in lines[0].split(',')]
        
        result = []
        for line in lines[1:]:
            if line.strip():
                values = [v.strip() for v in line.split(',')]
                row = {}
                for i, header in enumerate(headers):
                    if i < len(values):
                        # Try to convert to number
                        val = values[i]
                        try:
                            row[header] = float(val) if '.' in val else int(val)
                        except ValueError:
                            row[header] = val
                    else:
                        row[header] = None
                result.append(row)
        
        if output_format == 'object':
            # Convert to object keyed by first column
            if headers and result:
                first_col = headers[0]
                result = {str(row[first_col]): row for row in result}
        
        return func.HttpResponse(
            json.dumps({
                "data": result,
                "row_count": len(result) if isinstance(result, list) else len(result.keys()),
                "columns": headers,
                "format": output_format,
                "timestamp": datetime.utcnow().isoformat()
            }, indent=2),
            mimetype='application/json'
        )
        
    except Exception as e:
        logging.exception('Error converting CSV to JSON')
        return func.HttpResponse(
            json.dumps({"error": str(e)}),
            mimetype='application/json',
            status_code=500
        )
