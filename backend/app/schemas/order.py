from pydantic import BaseModel
from typing import Optional

# Schema cơ bản, dùng cho response
class OrderBase(BaseModel):
    order_id: str
    customer_name: str
    origin: str
    destination: str
    status: str

# Schema cho việc tạo mới
class OrderCreate(OrderBase):
    pass

# Schema chính, bao gồm cả id từ DB
class Order(OrderBase):
    id: int
    class Config:
        from_attributes = True
