from fastapi import APIRouter, Depends, Form, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession

from src.config.db import get_session
from src.middleware.auth import get_current_user
from src.service.search_service import SearchService

router = APIRouter(prefix="/search",tags=["Search"])

templates = Jinja2Templates(directory="src/templates")


@router.post("/")
async def search(request: Request,query: str = Form(...),current_user=Depends(get_current_user),session: AsyncSession = Depends(get_session)):

    service = SearchService(session)

    products = await service.search_product(user_id=current_user.id,query=query)

    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={
            "query": query,
            "products": products
        }
    )