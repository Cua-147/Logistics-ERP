from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.api import api_router
from db.session import engine, SessionLocal
from models import shipment, order, vehicle, kpi

def init_db():
    # Tạo tất cả các bảng
    shipment.Base.metadata.create_all(bind=engine)
    order.Base.metadata.create_all(bind=engine)
    vehicle.Base.metadata.create_all(bind=engine)
    kpi.Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    # Seed data cho Shipments
    if db.query(shipment.Shipment).count() == 0:
        print("Database rỗng, đang thêm dữ liệu mẫu cho Shipments...")
        shipments_db_seed = [
            shipment.Shipment(shipment_id="VN-84321", origin="Kho TP.HCM", destination="Kho Hà Nội", status="Đang vận chuyển", carrier="Viettel Post", estDelivery="18/08/2025"),
            shipment.Shipment(shipment_id="VN-84320", origin="Cảng Hải Phòng", destination="Kho Đà Nẵng", status="Đã giao hàng", carrier="GHTK", estDelivery="15/08/2025"),
            shipment.Shipment(shipment_id="VN-84319", origin="Kho Bình Dương", destination="Kho Cần Thơ", status="Đang vận chuyển", carrier="J&T Express", estDelivery="19/08/2025"),
            shipment.Shipment(shipment_id="VN-84318", origin="Sân bay Nội Bài", destination="Kho TP.HCM", status="Chờ lấy hàng", carrier="DHL Express", estDelivery="17/08/2025"),
            shipment.Shipment(shipment_id="VN-84317", origin="Kho Đà Nẵng", destination="Kho Hà Nội", status="Đã giao hàng", carrier="VNPost", estDelivery="14/08/2025"),
            shipment.Shipment(shipment_id="VN-84322", origin="Kho Bắc Ninh", destination="Kho Long An", status="Đã hủy", carrier="Ninja Van", estDelivery="20/08/2025"),
        ]
        db.add_all(shipments_db_seed)
        db.commit()
        print("Thêm dữ liệu mẫu Shipments thành công.")

    # Seed data cho Orders
    if db.query(order.Order).count() == 0:
        print("Database rỗng, đang thêm dữ liệu mẫu cho Orders...")
        orders_db_seed = [
            order.Order(order_id="DH-001", customer_name="Công ty A", origin="KCN Sóng Thần", destination="KCN Tân Tạo", status="Đã xác nhận"),
            order.Order(order_id="DH-002", customer_name="Công ty B", origin="Cảng Cát Lái", destination="Kho Long An", status="Mới"),
            order.Order(order_id="DH-003", customer_name="Công ty C", origin="Kho Hà Nội", destination="Cảng Hải Phòng", status="Mới"),
        ]
        db.add_all(orders_db_seed)
        db.commit()
        print("Thêm dữ liệu mẫu Orders thành công.")

    # Seed data cho Vehicles
    if db.query(vehicle.Vehicle).count() == 0:
        print("Database rỗng, đang thêm dữ liệu mẫu cho Vehicles...")
        vehicles_db_seed = [
            vehicle.Vehicle(license_plate="51C-123.45", vehicle_type="Xe tải 1.5 tấn", status="Sẵn sàng", driver_name="Nguyễn Văn A"),
            vehicle.Vehicle(license_plate="29H-543.21", vehicle_type="Container 40ft", status="Đang chạy", driver_name="Trần Văn B"),
            vehicle.Vehicle(license_plate="51F-987.65", vehicle_type="Xe tải lạnh", status="Bảo trì", driver_name="Lê Thị C"),
            vehicle.Vehicle(license_plate="60A-456.78", vehicle_type="Xe tải 1 tấn", status="Sẵn sàng", driver_name="Phạm Văn D"),
        ]
        db.add_all(vehicles_db_seed)
        db.commit()
        print("Thêm dữ liệu mẫu Vehicles thành công.")

    # Seed data cho KPIs
    if db.query(kpi.Kpi).count() == 0:
        print("Database rỗng, đang thêm dữ liệu mẫu cho KPIs...")
        kpi_db_seed = [
            kpi.Kpi(title="Tổng Đơn Hàng", value="1,256", change="+12.5%", changeType="increase"),
            kpi.Kpi(title="Đang Vận Chuyển", value="342", change="-2.1%", changeType="decrease"),
            kpi.Kpi(title="Phương Tiện Sẵn Sàng", value="89", change="+2", changeType="increase"),
            kpi.Kpi(title="Doanh Thu Tháng", value="1.2 Tỷ", change="+5.8%", changeType="increase"),
        ]
        db.add_all(kpi_db_seed)
        db.commit()
        print("Thêm dữ liệu mẫu KPIs thành công.")

    db.close()

app = FastAPI(title="Logistics Management API")

origins = ["http://localhost:3000", "http://localhost:5173"]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(api_router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Chào mừng đến với API Quản lý Logistics"}
