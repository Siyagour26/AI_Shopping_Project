from fastapi import Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession

from src.config.db import get_session
from src.repo.user_repo import UserRepo
from src.utils.jwt import verify_token


async def get_current_user(request: Request,session: AsyncSession = Depends(get_session)):
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(
            status_code=401,
            detail="Login Required"
        )

    payload = verify_token(token)
    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )

    user = await UserRepo(session).get_by_email(payload["email"])

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User Not Found"
        )

    return user