from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="src/templates")

@router.get("/")
async def home(request: Request):
    return templates.TemplateResponse(request=request,name="home.html")


@router.get("/signin")
async def signin(request: Request):
    return templates.TemplateResponse(request=request,name="signin.html")


@router.get("/signup")
async def signup(request: Request):
    return templates.TemplateResponse(request=request,name="signup.html")

@router.get("/dashboard")
async def dashboard(request: Request):
    return templates.TemplateResponse(request=request,name="dashboard.html")

@router.get("/result")
async def result(request: Request,query: str):
    return templates.TemplateResponse(request=request,name="result.html",context={"query": query})