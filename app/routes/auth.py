"""Authencation and Authorication
    Using PyJwt + Refresh Token Rotation when access token expried
"""

from fastapi import Request, APIRouter, HTTPException
from schemas.auth import RegisterRequest

router = APIRouter(tags=["Authencation"], prefix="auth")

router.post("register")
async def register(request: RegisterRequest):
    if not register:
        raise HTTPException(status_code=400, detail="Registration failed")
    