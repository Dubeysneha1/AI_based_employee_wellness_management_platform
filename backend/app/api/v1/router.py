from fastapi import APIRouter
from .endpoints import health, goals, assistant

api_router = APIRouter()

api_router.include_router(health.router, prefix="/health", tags=["Health"])
api_router.include_router(goals.router, prefix="/goals", tags=["Wellness Goals"])
api_router.include_router(assistant.router, prefix="/assistant", tags=["AI Assistant"])