from fastapi import APIRouter
from api.endpoints import shipments, orders, vehicles, kpis

api_router = APIRouter()

# Gắn router của shipments vào router chính với prefix /shipments
api_router.include_router(shipments.router, prefix="/shipments", tags=["Shipments"])
api_router.include_router(orders.router, prefix="/orders", tags=["Orders"]) 
api_router.include_router(vehicles.router, prefix="/vehicles", tags=["Vehicles"])
api_router.include_router(kpis.router, prefix="/kpis", tags=["KPIs"]) 