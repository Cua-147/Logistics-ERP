from pydantic import BaseModel, ConfigDict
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

# Schema cho việc cập nhật (tất cả các trường đều không bắt buộc)
class VehicleUpdate(BaseModel):
    license_plate: Optional[str] = None
    vehicle_type: Optional[str] = None
    status: Optional[str] = None
    driver_name: Optional[str] = None

# Schema chính
class Vehicle(VehicleBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
