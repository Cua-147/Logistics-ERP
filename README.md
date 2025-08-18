Các bước cài đặt:
Bước 1: Clone source code về máy
      -Mở terminal (hoặc Command Prompt/Git Bash trên Windows) và chạy lệnh sau để tải source code về máy: 
                    git clone https://github.com/Cua-147/Logistics-ERP.git
Bước 2: Di chuyển vào thư mục dự án gõ lệnh:
                    cd Logistics-ERP
Bước 3: 
  -Cách 1: Cài đặt backend (nếu dùng Docker) chạy lần lượt:
                    docker-compose build --no-cache
                    docker-compose up
  -Cách 2: Chạy backend local:
                    cd backend
                    pip install -r requirements.txt
                    python app/main.py
Bước 4: 
  -Cách 1: Cài đặt frontend (nếu dùng Docker) chạy lần lượt:
                    docker build -t logistics-frontend .
                    docker run -p 80:80 logistics-frontend
  -Cách 2: Chạy frontend local:
                    cd frontend
                    npm install
                    npm start
Ở bước 3 và 4, khuyến khích làm cách 2 mặc dù tải các thư viện sẽ chiếm dụng bộ nhớ nhưng nếu chạy bằng docker phải cấu hình lại một số file kết nối, có thể dẫn đến lỗi code.
Bước 5: Truy cập ứng dụng
            Frontend: http://localhost:3000 (nếu chạy local) hoặc http://localhost (nếu chạy bằng Docker/nginx)
            Backend: http://localhost:8000
