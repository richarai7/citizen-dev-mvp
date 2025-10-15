import logging
import azure.functions as func


def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('HelloHttp triggered')
    name = req.params.get('name')
    if not name:
        try:
            json_body = req.get_json()
            name = json_body.get('name')
        except ValueError:
            pass
    
    if not name:
        name = 'Ray'
    
    return func.HttpResponse(f"Hello, {name}! This is the prototype HTTP trigger.")
