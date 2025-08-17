from pydantic import BaseModel
from typing import Optional

# Thuộc tính chung của User
class UserBase(BaseModel):
    email: str
    full_name: Optional[str] = None
    is_active: Optional[bool] = True
    is_superuser: bool = False

# Schema để tạo User mới (nhận password)
class UserCreate(UserBase):
    password: str

# Schema để cập nhật User
class UserUpdate(UserBase):
    password: Optional[str] = None

# Schema để trả về trong API (không bao gồm password)
class User(UserBase):
    id: int
    class Config:
        orm_mode = True

# Schema cho Token
class Token(BaseModel):
    access_token: str
    token_type: str

# Schema cho dữ liệu bên trong Token
class TokenData(BaseModel):
    sub: Optional[int] = None