from sqlalchemy.orm import Session
from sqlalchemy import or_
from models import vehicle as vehicle_model
from schemas import vehicle as vehicle_schema

# Hàm lấy thông tin phương tiện theo ID
def get_vehicle(db: Session, vehicle_id: int):
    return db.query(vehicle_model.Vehicle).filter(vehicle_model.Vehicle.id == vehicle_id).first()

# Hàm lấy danh sách phương tiện (phiên bản cũ, có thể giữ lại hoặc xóa)
def get_vehicles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(vehicle_model.Vehicle).offset(skip).limit(limit).all()

# === HÀM MỚI ĐỂ LẤY DỮ LIỆU CÓ PHÂN TRANG VÀ TÌM KIẾM ===
def get_vehicles_paginated(db: Session, page: int = 1, size: int = 10, search: str = None):
    query = db.query(vehicle_model.Vehicle)
    
    # Logic tìm kiếm
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                vehicle_model.Vehicle.license_plate.ilike(search_term),
                vehicle_model.Vehicle.vehicle_type.ilike(search_term)
            )
        )

    # Lấy tổng số lượng bản ghi khớp với tìm kiếm (nếu có)
    total = query.count()
    
    # Logic phân trang
    skip = (page - 1) * size
    data = query.order_by(vehicle_model.Vehicle.id).offset(skip).limit(size).all()
    
    return data, total

# Hàm tạo mới phương tiện
def create_vehicle(db: Session, vehicle: vehicle_schema.VehicleCreate):
    # Kiểm tra trùng biển số
    existing = db.query(vehicle_model.Vehicle).filter(vehicle_model.Vehicle.license_plate == vehicle.license_plate).first()
    if existing:
        raise Exception(f"Phương tiện với biển số '{vehicle.license_plate}' đã tồn tại.")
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
