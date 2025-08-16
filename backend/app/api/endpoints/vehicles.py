from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import List, Optional
from schemas import vehicle as vehicle_schema
from crud import crud_vehicle
from db.session import get_db

router = APIRouter()

# Cập nhật response model để trả về cả dữ liệu và tổng số
class VehiclesResponse(BaseModel):
    total: int
    data: List[vehicle_schema.Vehicle]

# API Endpoint để tạo mới phương tiện
@router.post("/", response_model=vehicle_schema.Vehicle)
def create_vehicle(vehicle: vehicle_schema.VehicleCreate, db: Session = Depends(get_db)):
    return crud_vehicle.create_vehicle(db=db, vehicle=vehicle)

# API Endpoint để lấy danh sách phương tiện
@router.get("/", response_model=VehiclesResponse)
def read_vehicles(
    db: Session = Depends(get_db),
    page: int = 1,
    size: int = 10,
    search: Optional[str] = None
):
    """
    Retrieve vehicles with pagination.
    """
    vehicles, total = crud_vehicle.get_vehicles_paginated(db, page=page, size=size, search=search)
    return {"total": total, "data": vehicles}

# API Endpoint để cập nhật
@router.put("/{vehicle_id}", response_model=vehicle_schema.Vehicle)
def update_vehicle(vehicle_id: int, vehicle: vehicle_schema.VehicleUpdate, db: Session = Depends(get_db)):
    db_vehicle = crud_vehicle.update_vehicle(db, vehicle_id=vehicle_id, vehicle=vehicle)
    if db_vehicle is None:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return db_vehicle

# API Endpoint để xóa
@router.delete("/{vehicle_id}", response_model=vehicle_schema.Vehicle)
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    db_vehicle = crud_vehicle.delete_vehicle(db, vehicle_id=vehicle_id)
    if db_vehicle is None:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return db_vehicle