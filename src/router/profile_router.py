from fastapi import APIRouter, Depends
from starlette.requests import Request
from starlette.templating import Jinja2Templates

from src.middleware.auth import get_current_user
from src.model import Admin

router = APIRouter(prefix="/profile",tags=["Profile"])

templates = Jinja2Templates(directory="src/templates")

@router.get("/")
async def profile(
    request: Request,
    user: Admin = Depends(get_current_user)
):
    return templates.TemplateResponse(
        request=request,
        name="profile.html",
        context={
            "user": user
        }
    )