from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from db.session import Base

class Shipment(Base):
    __tablename__ = "shipments"

    id = Column(Integer, primary_key=True, index=True)
    shipment_id = Column(String, unique=True, index=True, nullable=False)
    origin = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    status = Column(String, default="Chờ lấy hàng")
    carrier = Column(String) # Đơn vị vận chuyển
    estDelivery = Column(String) # Ngày giao dự kiến
    created_at = Column(DateTime(timezone=True), server_default=func.now())
