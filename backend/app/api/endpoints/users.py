from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from api.endpoints import deps
from crud import crud_user
from schemas import user as user_schema

router = APIRouter()

@router.post("/", response_model=user_schema.User)

# Endpoint để tạo người dùng mới
def create_user(
    *,
    db: Session = Depends(deps.get_db),
    user_in: user_schema.UserCreate,
):
    """
    Tạo một người dùng mới.
    """
    # Kiểm tra xem người dùng với email này đã tồn tại chưa
    user = crud_user.get_user_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="Email này đã được sử dụng bởi một tài khoản khác.",
        )

    # Nếu chưa tồn tại, tạo người dùng mới
    user = crud_user.create_user(db=db, user=user_in)
    return user

# Endpoint để lấy thông tin người dùng hiện tại
@router.get("/me", response_model=user_schema.User)
def read_users_me(
    current_user: user_schema.User = Depends(deps.get_current_active_user),
):
    """
    Lấy thông tin của người dùng hiện tại.
    """
    return current_user