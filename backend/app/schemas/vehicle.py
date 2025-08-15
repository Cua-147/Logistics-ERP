from pydantic import BaseModel
from typing import Optional

# Schema cơ bản
class VehicleBase(BaseModel):
    license_plate: str
    vehicle_type: str
    status: str
    driver_name: Optional[str] = None

# Schema cho việc tạo mới
class VehicleCreate(VehicleBase):
    pass

# Schema chính
class Vehicle(VehicleBase):
    id: int
    class Config:
        from_attributes = True
