from pydantic import BaseModel,ConfigDict
from typing import Optional

# Schema cơ bản
class ShipmentBase(BaseModel):
    shipment_id: str
    origin: str
    destination: str
    status: str
    carrier: Optional[str] = None
    estDelivery: Optional[str] = None

# Schema cập nhật
class ShipmentUpdate(BaseModel):
    origin: Optional[str] = None
    destination: Optional[str] = None
    status: Optional[str] = None
    carrier: Optional[str] = None
    estDelivery: Optional[str] = None

# Schema tạo mới
class ShipmentCreate(ShipmentBase):
    pass

# Schema chính
class Shipment(ShipmentBase):
    id: int
    class Config:
         model_config = ConfigDict(from_attributes=True)