from sqlalchemy import Column, Integer, String
from db.session import Base

class Kpi(Base):
    __tablename__ = "kpis"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    value = Column(String)
    change = Column(String)
    changeType = Column(String)