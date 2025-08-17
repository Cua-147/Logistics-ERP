from sqlalchemy.orm import Session
from sqlalchemy.orm import Session
from sqlalchemy import or_
from models import order as order_model
from schemas import order as order_schema

# Hàm lấy thông tin đơn hàng theo ID
def get_order(db: Session, order_id: int):
    # Giả sử model Order có cột id là khóa chính
    return db.query(order_model.Order).filter(order_model.Order.id == order_id).first()

# Hàm lấy danh sách đơn hàng có phân trang và tìm kiếm
def get_orders_paginated(db: Session, page: int = 1, size: int = 10, search: str = None):
    query = db.query(order_model.Order)
    
    # Logic tìm kiếm (trên các cột order_id và customer_name)
    if search:
        search_term = f"%{search}%"
        query = query.filter(
            or_(
                order_model.Order.order_id.ilike(search_term),
                order_model.Order.customer_name.ilike(search_term)
            )
        )

    total = query.count()
    
    skip = (page - 1) * size
    data = query.order_by(order_model.Order.id).offset(skip).limit(size).all()
    
    return data, total

# Hàm tạo mới đơn hàng
def create_order(db: Session, order: order_schema.OrderCreate):
    db_order = order_model.Order(**order.dict())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

# Hàm cập nhật đơn hàng
def update_order(db: Session, order_id: int, order: order_schema.OrderUpdate):
    db_order = get_order(db, order_id)
    if not db_order:
        return None
    
    update_data = order.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_order, key, value)
        
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

# Hàm xóa đơn hàng
def delete_order(db: Session, order_id: int):
    db_order = get_order(db, order_id)
    if not db_order:
        return None
    db.delete(db_order)
    db.commit()
    return db_order