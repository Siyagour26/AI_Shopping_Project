from fastapi import APIRouter, Depends, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.ext.asyncio import AsyncSession
from src.config.db import get_session
from src.schema.user_schema import AdminCreate
from src.schema.auth_schema import LoginRequest
from src.service.auth_service import AuthService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/signup")
async def signup(email: str = Form(...),
                 password: str = Form(...),
                 session: AsyncSession = Depends(get_session)):
    service = AuthService(session)
    data = AdminCreate(email=email,password=password)
    await service.register(data)
    return RedirectResponse(url="/signin",status_code=303)


@router.post("/signin")
async def signin(email: str = Form(...),
                 password: str = Form(...),
                 session: AsyncSession = Depends(get_session)):
    service = AuthService(session)
    token = await service.login(LoginRequest(email=email,password=password))
    response = RedirectResponse(url="/dashboard",status_code=303)
    response.set_cookie(key="access_token",value=token["access_token"],httponly=True,samesite="lax")
    return response

@router.get("/logout")
async def logout():

    response = RedirectResponse(url="/signin",status_code=303)
    response.delete_cookie("access_token")
    return response