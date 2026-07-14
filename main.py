# main.py
import uvicorn
from fastapi import FastAPI
from database import engine, Base

# BẮT BUỘC: Import gói models để SQLAlchemy nạp cấu trúc các bảng vào bộ nhớ
import app.models 

# Lệnh tự động quét bộ nhớ và tạo toàn bộ 5 bảng dưới MySQL (nếu chưa tồn tại)
print("=== Đang tiến hành đồng bộ và tạo các bảng trong MySQL... ===")
Base.metadata.create_all(bind=engine)
print("=== Tạo bảng thành công! ===")

# Khởi tạo FastAPI ứng dụng
app = FastAPI(title="Hệ thống Quản lý Sinh viên - Hoàn chỉnh")

@app.get("/")
def root_endpoint():
    return {
        "status": "success",
        "message": "Kết nối Database và khởi chạy ứng dụng thành công ổn định!"
    }

# Lệnh kích hoạt server local
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)