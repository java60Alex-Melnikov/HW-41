
from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from pydantic import ValidationError


async def requestValidationHandler(req: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=400,
        content={
            "detail": jsonable_encoder(exc.errors()),
        }
    )

async def errorFromServer(req: Request, exc: ValidationError) :
    return JSONResponse(
        status_code=500,
        content={
            "detail": jsonable_encoder(exc.errors())
        }
    )  
def registerExceptionHandlers(app) :
    app.add_exception_handler(RequestValidationError, requestValidationHandler)
    app.add_exception_handler(ValidationError, errorFromServer)   
