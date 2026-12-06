# from fastapi import FastAPI, Form
# from sqlalchemy.exc import SQLAlchemyError
# from starlette.middleware.sessions import SessionMiddleware
# from starlette.requests import Request
# from starlette.responses import RedirectResponse
# from starlette.staticfiles import StaticFiles
# from starlette.templating import Jinja2Templates
# from src.config.db import AsyncSessionLocal
# from src.exception.global_exception import resource_not_found_exception_handler, sqlalchemy_exception_handler
# from src.exception.resource_not_found import ResourceNotFound
# from src.middleware.auth import Auth
# from src.model.admin import Admin
# from src.service.user_service import AdminService
# from src.utils.password import hash_password
# from src.router.search_router import router as search_router
#
# app = FastAPI()
# app.mount("/static",StaticFiles(directory="src/static"),name="static")
#
# app.add_exception_handler(ResourceNotFound,resource_not_found_exception_handler)
# app.add_exception_handler(SQLAlchemyError,sqlalchemy_exception_handler)
#
# app.add_middleware(Auth)
# app.add_middleware(SessionMiddleware,secret_key="My Secret Key")
# app.include_router(search_router)
#
# print(f"Execution Order : {app.user_middleware}")
#
# templates = Jinja2Templates(directory="src/templates")
#
# @app.get("/signup")
# async def signup_page(request:Request):
#    return templates.TemplateResponse(request,"signup.html",{
#       "request": request
#    })
#
# @app.post("/signup")
# async def signup(request:Request,email:str=Form(...),
#                  password:str=Form(...)):
#     async with AsyncSessionLocal.begin() as session:
#        admin = Admin(email=email,password=hash_password(password))
#        admin_service = AdminService(session)
#        admin = await admin_service.save(admin)
#        print("Admin created successfully....")
#        return RedirectResponse("/signin",status_code=303)
#
# @app.get("/signin")
# async def signin_page(request:Request):
#    return templates.TemplateResponse(request,"signin.html",{"request":request})
#
# @app.post("/signin")
# async def signin(request:Request,email:str=Form(...),password:str=Form(...)):
#    async with AsyncSessionLocal() as session:
#       admin = Admin(email=email,password=password)
#       admin_service = AdminService(session)
#       status = await admin_service.authenticate(admin)
#       if status:
#          request.session["is_logged_in"] = True
#          request.session["current_user_email"] = email
#          return RedirectResponse("/",status_code=303)
#       else:
#          return RedirectResponse("/signin",status_code=303)
#
# @app.get("/signout")
# async def signout(request:Request):
#    request.session["is_logged_in"] = None
#    request.session["current_user_email"] = None
#    request.session.clear()
#    return RedirectResponse("/",status_code=303)
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from src.router.auth_router import router as auth_router
from src.router.home_router import router as home_router
from src.router.profile_router import router as profile_router
from src.router.search_router import router as search_router
from src.router.product_router import router as product_router
# from src.config.settings import SERP_API_KEY
# print(SERP_API_KEY)

app = FastAPI()

app.mount("/static", StaticFiles(directory="src/static"), name="static")

app.include_router(product_router)
app.include_router(home_router)
app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(search_router)