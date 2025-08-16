from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from schemas import vehicle as vehicle_schema
from crud import crud_vehicle
from db.session import get_db

router = APIRouter()

# API Endpoint để tạo mới phương tiện
@router.post("/", response_model=vehicle_schema.Vehicle)
def create_vehicle(vehicle: vehicle_schema.VehicleCreate, db: Session = Depends(get_db)):
    return crud_vehicle.create_vehicle(db=db, vehicle=vehicle)

# API Endpoint để lấy danh sách phương tiện
@router.get("/", response_model=List[vehicle_schema.Vehicle])
def read_vehicles(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    vehicles = crud_vehicle.get_vehicles(db, skip=skip, limit=limit)
    return vehicles

# API Endpoint để lấy thông tin chi tiết phương tiện
@router.get("/{vehicle_id}", response_model=vehicle_schema.Vehicle)
def read_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    db_vehicle = crud_vehicle.get_vehicle(db, vehicle_id=vehicle_id)
    if db_vehicle is None:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return db_vehicle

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