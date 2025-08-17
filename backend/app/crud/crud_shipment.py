from sqlalchemy.orm import Session
from sqlalchemy import or_
from models import shipment as shipment_model
from schemas import shipment as shipment_schema

# Hàm lấy thông tin vận đơn theo ID
def get_shipment(db: Session, shipment_id: int):
    return db.query(shipment_model.Shipment).filter(shipment_model.Shipment.id == shipment_id).first()

# Hàm lấy danh sách vận đơn có phân trang và tìm kiếm
def get_shipments_paginated(db: Session, page: int = 1, size: int = 10, search: str = None):
    query = db.query(shipment_model.Shipment)
    
    # Logic tìm kiếm
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                shipment_model.Shipment.shipment_id.ilike(search_term),
                shipment_model.Shipment.origin.ilike(search_term),
                shipment_model.Shipment.destination.ilike(search_term),
                shipment_model.Shipment.carrier.ilike(search_term)
            )
        )

    total = query.count()
    
    skip = (page - 1) * size
    data = query.order_by(shipment_model.Shipment.id.desc()).offset(skip).limit(size).all()
    
    return data, total

# Hàm tạo mới vận đơn
def create_shipment(db: Session, shipment: shipment_schema.ShipmentCreate):
    db_shipment = shipment_model.Shipment(**shipment.dict())
    db.add(db_shipment)
    db.commit()
    db.refresh(db_shipment)
    return db_shipment

# Hàm cập nhật vận đơn
def update_shipment(db: Session, shipment_id: int, shipment: shipment_schema.ShipmentUpdate):
    db_shipment = get_shipment(db, shipment_id)
    if not db_shipment:
        return None
    
    update_data = shipment.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_shipment, key, value)
        
    db.add(db_shipment)
    db.commit()
    db.refresh(db_shipment)
    return db_shipment

# Hàm xóa vận đơn
def delete_shipment(db: Session, shipment_id: int):
    db_shipment = get_shipment(db, shipment_id)
    if not db_shipment:
        return None
    db.delete(db_shipment)
    db.commit()
    return db_shipment
