from sqlalchemy.orm import Session
from models import vehicle as vehicle_model
from schemas import vehicle as vehicle_schema

# Hàm lấy thông tin phương tiện theo ID
def get_vehicle(db: Session, vehicle_id: int):
    return db.query(vehicle_model.Vehicle).filter(vehicle_model.Vehicle.id == vehicle_id).first()

# Hàm lấy danh sách phương tiện
def get_vehicles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(vehicle_model.Vehicle).offset(skip).limit(limit).all()

# Hàm tạo mới phương tiện
def create_vehicle(db: Session, vehicle: vehicle_schema.VehicleCreate):
    db_vehicle = vehicle_model.Vehicle(**vehicle.dict())
    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)
    return db_vehicle

# Hàm cập nhật phương tiện
def update_vehicle(db: Session, vehicle_id: int, vehicle: vehicle_schema.VehicleUpdate):
    db_vehicle = get_vehicle(db, vehicle_id)
    if not db_vehicle:
        return None
    
    update_data = vehicle.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_vehicle, key, value)
        
    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)
    return db_vehicle

# Hàm xóa phương tiện
def delete_vehicle(db: Session, vehicle_id: int):
    db_vehicle = get_vehicle(db, vehicle_id)
    if not db_vehicle:
        return None
    db.delete(db_vehicle)
    db.commit()
    return db_vehicle
