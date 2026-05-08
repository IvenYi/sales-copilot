from fastapi import APIRouter, HTTPException
from .customers import router as customers_router
from .chats import router as chats_router
from .chat_import import router as chat_import_router
from .cases import router as cases_router
from .leads import router as leads_router
from .search import router as search_router
from .settings import router as settings_router

api_router = APIRouter()

# 注册所有路由
api_router.include_router(customers_router)
api_router.include_router(chats_router)
api_router.include_router(chat_import_router)
api_router.include_router(cases_router)
api_router.include_router(leads_router)
api_router.include_router(search_router)
api_router.include_router(settings_router)
