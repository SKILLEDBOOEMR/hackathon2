from fastapi import APIRouter

from app.api.routes import health, items

api_router = APIRouter()

# Register every route module here.
api_router.include_router(health.router)
api_router.include_router(items.router)
