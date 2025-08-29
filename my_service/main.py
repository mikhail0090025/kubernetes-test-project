from fastapi import FastAPI, Response, Request
from fastapi.responses import RedirectResponse, FileResponse, StreamingResponse

import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

app = FastAPI()

@app.get("/")
def root():
    return Response("This is a root of service.", 200)

@app.get("/health")
def healthcheck():
    return Response("Healthcheck is ok", 200)