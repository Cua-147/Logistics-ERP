from pydantic import BaseModel

class Kpi(BaseModel):
    title: str
    value: str
    change: str
    changeType: str
    
    class Config:
        from_attributes = True