from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from schemas import order as order_schema
from crud import crud_order
from db.session import get_db

router = APIRouter()

@router.post("/", response_model=order_schema.Order)
def create_order(order: order_schema.OrderCreate, db: Session = Depends(get_db)):
    return crud_order.create_order(db=db, order=order)

@router.get("/", response_model=List[order_schema.Order])
def read_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    orders = crud_order.get_orders(db, skip=skip, limit=limit)
    return orders

@router.get("/{order_id}", response_model=order_schema.Order)
def read_order(order_id: int, db: Session = Depends(get_db)):
    db_order = crud_order.get_order(db, order_id=order_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order
