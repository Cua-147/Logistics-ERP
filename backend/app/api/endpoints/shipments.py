from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import List, Optional
from schemas import shipment as shipment_schema
from crud import crud_shipment
from db.session import get_db

router = APIRouter()

# Model cho response có phân trang
class ShipmentsResponse(BaseModel):
    total: int
    data: List[shipment_schema.Shipment]

# Endpoint tạo mới
@router.post("/", response_model=shipment_schema.Shipment)
def create_shipment(shipment: shipment_schema.ShipmentCreate, db: Session = Depends(get_db)):
    # Có thể thêm logic kiểm tra trùng lặp shipment_id ở đây nếu cần
    return crud_shipment.create_shipment(db=db, shipment=shipment)

# Endpoint lấy danh sách (đã cập nhật)
@router.get("/", response_model=ShipmentsResponse)
def read_shipments(
    db: Session = Depends(get_db),
    page: int = 1,
    size: int = 10,
    search: Optional[str] = None
):
    shipments, total = crud_shipment.get_shipments_paginated(db, page=page, size=size, search=search)
    return {"total": total, "data": shipments}

# Endpoint cập nhật
@router.put("/{shipment_id}", response_model=shipment_schema.Shipment)
def update_shipment(shipment_id: int, shipment: shipment_schema.ShipmentUpdate, db: Session = Depends(get_db)):
    db_shipment = crud_shipment.update_shipment(db, shipment_id=shipment_id, shipment=shipment)
    if db_shipment is None:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return db_shipment

# Endpoint xóa
@router.delete("/{shipment_id}", response_model=shipment_schema.Shipment)
def delete_shipment(shipment_id: int, db: Session = Depends(get_db)):
    db_shipment = crud_shipment.delete_shipment(db, shipment_id=shipment_id)
    if db_shipment is None:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return db_shipment
