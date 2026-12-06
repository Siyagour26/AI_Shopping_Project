from sqlalchemy.exc import SQLAlchemyError
from starlette.requests import Request
from starlette.templating import Jinja2Templates
from fastapi.responses import JSONResponse

from src.exception.resource_not_found import ResourceNotFound

templates = Jinja2Templates(directory="src/templates")
def resource_not_found_exception_handler(request:Request,exc:ResourceNotFound):
    return templates.TemplateResponse(request,"error.html",{
        "request":request,
        "exc":exc.message
    })

def sqlalchemy_exception_handler(request: Request, exc: SQLAlchemyError):
    print("SQLAlchemy Error:", exc)
    return JSONResponse(
        status_code=500,
        content={
            "error": str(exc)
        }
    )

def global_exception(request: Request, exc: Exception):
    print("Global Error:", exc)
    return JSONResponse(
        status_code=500,
        content={
            "error": str(exc)
        }
    )