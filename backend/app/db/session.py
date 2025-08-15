import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Lấy chuỗi kết nối từ biến môi trường, nếu không có thì dùng giá trị mặc định
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://ad_logistics:1111@localhost:5432/logistics_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency để cung cấp session cho mỗi request API
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
