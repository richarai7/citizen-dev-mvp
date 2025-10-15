import logging
import azure.functions as func
from ..helpers.csv_utils import summarize_csv_bytes
import json


def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('ProcessCsvHttp triggered')
    try:
        content_type = req.headers.get('Content-Type', '')
        body = req.get_body()
        summary = summarize_csv_bytes(body)
        return func.HttpResponse(json.dumps(summary), mimetype='application/json')
    except Exception as e:
        logging.exception('Error processing CSV')
        return func.HttpResponse(str(e), status_code=500)
