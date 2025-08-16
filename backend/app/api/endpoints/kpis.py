from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from models import kpi as kpi_model
from schemas import kpi as kpi_schema
from db.session import get_db

router = APIRouter()

@router.get("/", response_model=List[kpi_schema.Kpi])
def read_kpis(db: Session = Depends(get_db)):
    """
    Lấy danh sách các chỉ số KPI.
    """
    kpis = db.query(kpi_model.Kpi).all()
    return kpis