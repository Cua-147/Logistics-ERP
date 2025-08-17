from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import List, Optional
from schemas import order as order_schema
from crud import crud_order
from db.session import get_db

router = APIRouter()

# Model cho response có phân trang
class OrdersResponse(BaseModel):
    total: int
    data: List[order_schema.Order]

# Endpoint tạo mới
@router.post("/", response_model=order_schema.Order)
def create_order(order: order_schema.OrderCreate, db: Session = Depends(get_db)):
    return crud_order.create_order(db=db, order=order)

# Endpoint lấy danh sách (đã cập nhật)
@router.get("/", response_model=OrdersResponse)
def read_orders(
    db: Session = Depends(get_db),
    page: int = 1,
    size: int = 10,
    search: Optional[str] = None
):
    orders, total = crud_order.get_orders_paginated(db, page=page, size=size, search=search)
    return {"total": total, "data": orders}

# Endpoint cập nhật
@router.put("/{order_id}", response_model=order_schema.Order)
def update_order(order_id: int, order: order_schema.OrderUpdate, db: Session = Depends(get_db)):
    db_order = crud_order.update_order(db, order_id=order_id, order=order)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order

# Endpoint xóa
@router.delete("/{order_id}", response_model=order_schema.Order)
def delete_order(order_id: int, db: Session = Depends(get_db)):
    db_order = crud_order.delete_order(db, order_id=order_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order