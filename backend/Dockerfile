# Sử dụng image Python chính thức
FROM python:3.9-slim

# Thiết lập thư mục làm việc bên trong container
WORKDIR /app

# Sao chép file requirements và cài đặt thư viện
COPY ./requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /app/requirements.txt

# Sao chép toàn bộ code trong thư mục app của bạn vào container
COPY ./app /app

# Mở cổng 8000 để FastAPI có thể nhận request
EXPOSE 8000

# Lệnh để chạy ứng dụng khi container khởi động
# Chạy uvicorn từ file main.py, biến app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
