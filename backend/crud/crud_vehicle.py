from sqlalchemy.orm import Session
from models import vehicle as vehicle_model
from schemas import vehicle as vehicle_schema

def get_vehicle(db: Session, vehicle_id: int):
    return db.query(vehicle_model.Vehicle).filter(vehicle_model.Vehicle.id == vehicle_id).first()

def get_vehicles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(vehicle_model.Vehicle).offset(skip).limit(limit).all()

def create_vehicle(db: Session, vehicle: vehicle_schema.VehicleCreate):
    db_vehicle = vehicle_model.Vehicle(**vehicle.dict())
    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)
    return db_vehicle
