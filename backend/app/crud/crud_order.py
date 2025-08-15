from sqlalchemy.orm import Session
from models import order as order_model
from schemas import order as order_schema

def get_order(db: Session, order_id: int):
    return db.query(order_model.Order).filter(order_model.Order.id == order_id).first()

def get_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(order_model.Order).offset(skip).limit(limit).all()

def create_order(db: Session, order: order_schema.OrderCreate):
    db_order = order_model.Order(**order.dict())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order
