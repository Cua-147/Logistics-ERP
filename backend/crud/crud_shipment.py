from sqlalchemy.orm import Session
from models import shipment as shipment_model
from schemas import shipment as shipment_schema

def get_shipment(db: Session, shipment_id: int):
    return db.query(shipment_model.Shipment).filter(shipment_model.Shipment.id == shipment_id).first()

def get_shipments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(shipment_model.Shipment).offset(skip).limit(limit).all()

def create_shipment(db: Session, shipment: shipment_schema.ShipmentCreate):
    db_shipment = shipment_model.Shipment(**shipment.dict())
    db.add(db_shipment)
    db.commit()
    db.refresh(db_shipment)
    return db_shipment
