from pydantic import BaseModel
from typing import Optional

# Schema cơ bản, dùng cho response
class OrderBase(BaseModel):
    order_id: str
    customer_name: str
    origin: str
    destination: str
    status: str

# Schema tạo mới
class OrderCreate(OrderBase):
    pass

# Schema cập nhật
class OrderUpdate(BaseModel):
    customer_name: Optional[str] = None
    origin: Optional[str] = None
    destination: Optional[str] = None
    status: Optional[str] = None

# Schema chính, bao gồm cả id từ DB
class Order(OrderBase):
    id: int
    class Config:
        from_attributes = True
