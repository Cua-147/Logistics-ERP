from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from schemas import shipment as shipment_schema
from crud import crud_shipment
from db.session import get_db

router = APIRouter()

# API Endpoint để tạo mới
@router.post("/", response_model=shipment_schema.Shipment)
def create_shipment(shipment: shipment_schema.ShipmentCreate, db: Session = Depends(get_db)):
    return crud_shipment.create_shipment(db=db, shipment=shipment)

# API Endpoint để lấy danh sách
@router.get("/", response_model=List[shipment_schema.Shipment])
def read_shipments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    shipments = crud_shipment.get_shipments(db, skip=skip, limit=limit)
    return shipments

# API Endpoint để lấy chi tiết
@router.get("/{shipment_id}", response_model=shipment_schema.Shipment)
def read_shipment(shipment_id: int, db: Session = Depends(get_db)):
    db_shipment = crud_shipment.get_shipment(db, shipment_id=shipment_id)
    if db_shipment is None:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return db_shipment

# API Endpoint để cập nhật
@router.put("/{shipment_id}", response_model=shipment_schema.Shipment)
def update_shipment(shipment_id: int, shipment: shipment_schema.ShipmentUpdate, db: Session = Depends(get_db)):
    db_shipment = crud_shipment.update_shipment(db, shipment_id=shipment_id, shipment=shipment)
    if db_shipment is None:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return db_shipment

# API Endpoint để xóa
@router.delete("/{shipment_id}", response_model=shipment_schema.Shipment)
def delete_shipment(shipment_id: int, db: Session = Depends(get_db)):
    db_shipment = crud_shipment.delete_shipment(db, shipment_id=shipment_id)
    if db_shipment is None:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return db_shipment
