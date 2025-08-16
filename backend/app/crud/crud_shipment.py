from sqlalchemy.orm import Session
from models import shipment as shipment_model
from schemas import shipment as shipment_schema

# Hàm lấy chi tiết
def get_shipment(db: Session, shipment_id: int):
    return db.query(shipment_model.Shipment).filter(shipment_model.Shipment.id == shipment_id).first()

# Hàm lấy danh sách
def get_shipments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(shipment_model.Shipment).offset(skip).limit(limit).all()

# Hàm tạo mới
def create_shipment(db: Session, shipment: shipment_schema.ShipmentCreate):
    db_shipment = shipment_model.Shipment(**shipment.model_dump())
    db.add(db_shipment)
    db.commit()
    db.refresh(db_shipment)
    return db_shipment

# Hàm cập nhật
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

# Hàm xóa
def delete_shipment(db: Session, shipment_id: int):
    db_shipment = get_shipment(db, shipment_id)
    if not db_shipment:
        return None
    db.delete(db_shipment)
    db.commit()
    return db_shipment