from pydantic import BaseModel
from typing import Optional

# Schema cơ bản
class ShipmentBase(BaseModel):
    shipment_id: str
    origin: str
    destination: str
    status: str
    carrier: Optional[str] = None
    estDelivery: Optional[str] = None

# Schema cho việc tạo mới
class ShipmentCreate(ShipmentBase):
    pass

# Schema chính
class Shipment(ShipmentBase):
    id: int
    class Config:
        from_attributes = True
