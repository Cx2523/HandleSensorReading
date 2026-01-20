import azure.functions as func
import logging

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

@app.route(route="HandleSensorReading")
@app.queue_output(arg_name="weightReceivedMsg", queue_name="sensor-readings", connection="AzureWebJobsStorage")
def HandleSensorReading(req: func.HttpRequest, weightReceivedMsg: func.Out [func.QueueMessage]) -> func.HttpResponse:
    logging.info('HTTP trigger HandleSensorReading processing a request...')

    try:
        req_body = req.get_json()
        weight = req_body.get('weight')
    except ValueError:
        return func.HttpResponse(
            "The weight value could not be parsed from the request body.",
            status_code=400
        )
    
    if weight is not None and weight >= 0:
        weightReceivedMsg.set(str(weight))
    else:
        return func.HttpResponse(
            "Please pass a valid weight value in the request body.",
            status_code=400
        )


    return func.HttpResponse(
            "Weight reading successfully received. Weight: {}".format(weight),
            status_code=200
    )