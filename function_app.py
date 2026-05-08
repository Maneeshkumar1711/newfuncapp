import azure.functions as func
import datetime
import logging

from config import settings

app = func.FunctionApp()


# HTTP Trigger
@app.route(
    route="HttpExample",
    auth_level=func.AuthLevel.FUNCTION
)
def http_example(req: func.HttpRequest) -> func.HttpResponse:
    name = req.params.get("name") or settings.APP_NAME

    return func.HttpResponse(
        f"Hello, {name}! HTTP trigger executed successfully.",
        status_code=200
    )


# Timer Trigger (every 5 mins)
@app.timer_trigger(
    schedule=settings.TIMER_SCHEDULE,
    arg_name="mytimer",
    run_on_startup=False,
    use_monitor=True
)
def timer_example(mytimer: func.TimerRequest) -> None:
    if mytimer.past_due:
        logging.warning("Timer execution is past due!")

    logging.info(
        f"Timer trigger executed at "
        f"{datetime.datetime.utcnow().isoformat()}"
    )

    logging.info(f"APP_NAME: {settings.APP_NAME}")