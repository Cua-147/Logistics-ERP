from fastapi import APIRouter
from api.endpoints import shipments, orders, vehicles, kpis, login, users

api_router = APIRouter()
api_router.include_router(login.router, tags=["login"])
api_router.include_router(shipments.router, prefix="/shipments", tags=["Shipments"])
api_router.include_router(orders.router, prefix="/orders", tags=["Orders"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(vehicles.router, prefix="/vehicles", tags=["Vehicles"])
api_router.include_router(kpis.router, prefix="/kpis", tags=["KPIs"]) 