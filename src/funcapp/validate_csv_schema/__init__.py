import logging
import json
import azure.functions as func
from datetime import datetime


def main(req: func.HttpRequest) -> func.HttpResponse:
    """
    Validates CSV structure against expected schema.
    POST body should be JSON:
    {
        "csv_content": "id,name,amount\\n1,Alice,100",
        "expected_columns": ["id", "name", "amount"],
        "required_columns": ["id", "name"]
    }
    """
    logging.info('ValidateCsvSchema triggered')
    
    try:
        req_body = req.get_json()
        csv_content = req_body.get('csv_content', '')
        expected_columns = req_body.get('expected_columns', [])
        required_columns = req_body.get('required_columns', [])
        
        if not csv_content:
            return func.HttpResponse(
                json.dumps({"valid": False, "error": "csv_content is required"}),
                mimetype='application/json',
                status_code=400
            )
        
        # Parse first line (headers)
        lines = csv_content.strip().split('\n')
        if len(lines) == 0:
            return func.HttpResponse(
                json.dumps({"valid": False, "error": "Empty CSV"}),
                mimetype='application/json',
                status_code=400
            )
        
        actual_columns = [col.strip() for col in lines[0].split(',')]
        
        # Validation
        missing_required = [col for col in required_columns if col not in actual_columns]
        extra_columns = [col for col in actual_columns if col not in expected_columns] if expected_columns else []
        missing_expected = [col for col in expected_columns if col not in actual_columns] if expected_columns else []
        
        is_valid = len(missing_required) == 0
        
        result = {
            "valid": is_valid,
            "actual_columns": actual_columns,
            "expected_columns": expected_columns,
            "required_columns": required_columns,
            "missing_required": missing_required,
            "missing_expected": missing_expected,
            "extra_columns": extra_columns,
            "row_count": len(lines) - 1,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        return func.HttpResponse(
            json.dumps(result),
            mimetype='application/json',
            status_code=200 if is_valid else 400
        )
        
    except ValueError as e:
        logging.exception('Invalid JSON in request')
        return func.HttpResponse(
            json.dumps({"valid": False, "error": "Invalid JSON"}),
            mimetype='application/json',
            status_code=400
        )
    except Exception as e:
        logging.exception('Error validating CSV schema')
        return func.HttpResponse(
            json.dumps({"valid": False, "error": str(e)}),
            mimetype='application/json',
            status_code=500
        )
