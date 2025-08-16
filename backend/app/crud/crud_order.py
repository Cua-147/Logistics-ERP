from sqlalchemy.orm import Session
from models import order as order_model
from schemas import order as order_schema

# Hàm lấy đơn hàng theo ID
def get_order(db: Session, order_id: int):
    return db.query(order_model.Order).filter(order_model.Order.id == order_id).first()

# Hàm lấy danh sách đơn hàng
def get_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(order_model.Order).offset(skip).limit(limit).all()

# Hàm tạo đơn hàng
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