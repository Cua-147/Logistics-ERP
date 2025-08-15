from sqlalchemy import Column, Integer, String
from db.session import Base

class Vehicle(Base):
    __tablename__ = "vehicles"
    id = Column(Integer, primary_key=True, index=True)
    license_plate = Column(String, unique=True, index=True, nullable=False)
    vehicle_type = Column(String, nullable=False) # e.g., "Xe tải 1 tấn", "Container 20ft"
    status = Column(String, default="Sẵn sàng") # e.g., "Sẵn sàng", "Đang chạy", "Bảo trì"
    driver_name = Column(String)
