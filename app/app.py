from fastapi import FastAPI
from typing import Annotated
from app.routing import todo
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
import os
from app.config.app_config import getAppConfig
from app.routing import auth



app = FastAPI()

# iclude all the router here
app.include_router(todo.router)
app.include_router(auth.router)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    errors = {}
    for error in exc.errors():
        print(f"The error is: {error}")
        errors[error["loc"][-1]] = error["msg"]

    return JSONResponse(
        {"message": "Validation Error", "errors": errors}, status_code=422
    )




@app.get("/")
def main():
    config = getAppConfig()
    return {
        "app_name" : config.app_name,
        "app_env" : config.app_env,
        "database_url" : config.database_url
    }