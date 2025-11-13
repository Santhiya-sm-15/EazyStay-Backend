from fastapi import APIRouter, Depends, Request, WebSocket
from fastapi.templating import Jinja2Templates
from app.auth.jwt_handler import require_scope
from app.crud.dashboard_crud import getDashboard

dashboard_router = APIRouter(prefix="/dashboard", tags=["Dashboard"])
templates = Jinja2Templates(directory="app/templates")

# Dashboard
@dashboard_router.get("/")
async def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

# WebSocket endpoint for real-time updates
@dashboard_router.websocket("/ws/dashboard")
async def dashboard_ws(websocket: WebSocket):
    return await getDashboard(websocket)