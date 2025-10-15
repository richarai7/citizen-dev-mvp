import io
import azure.functions as func


def main(req: func.HttpRequest) -> func.HttpResponse:
    # Return a small generated CSV for manual testing
    csv = "id,name,amount\n"
    for i in range(1, 6):
        csv += f"{i},Name{i},{i*10}\n"
    return func.HttpResponse(csv, mimetype='text/csv')
