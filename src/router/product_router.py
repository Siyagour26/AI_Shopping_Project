from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter(prefix="/product",tags=["Product"])

templates = Jinja2Templates(directory="src/templates")


@router.get("/{product_id}")
async def product_detail(
    request: Request,
    product_id: int
):

    product = {
        "id": product_id,
        "name": "HP Victus",
        "website": "Amazon",
        "price": 76000,
        "rating": 4.5,
        "description": "Gaming Laptop with Intel i5, RTX 3050, 16GB RAM, 512GB SSD."
    }

    return templates.TemplateResponse(
        request=request,
        name="product.html",
        context={
            "product": product
        }
    )