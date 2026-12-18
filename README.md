# Đề 04 · de03 · Nguyễn Trí Nhân DH52301362

Ứng dụng Python liệt kê dữ liệu từ bảng user(id, name).

## Chạy trên máy với PowerShell
- Python 3.12 và SQLite: chạy `python check.py`, sau đó `python app.py`. Mở http://localhost:8000.
- Docker Compose với MySQL 8.0: tạo .env từ .env.example, thay hai mật khẩu bằng hai chuỗi riêng.
  Chạy `docker compose up -d --build` rồi mở http://localhost:8044.
  Volume de03_userdata lưu dữ liệu khi chạy `docker compose down` và bật lại.
- Image độc lập dùng SQLite: `docker pull decadezs/de03:v1` rồi `docker run --rm -p 8043:8000 decadezs/de03:v1`. Mở http://localhost:8043.

## Triển khai
Tạo Render Web Service từ main với Dockerfile và tắt Auto-Deploy.
Lưu Deploy Hook vào GitHub Actions repository secret DEPLOY_HOOK.
GitHub Actions kiểm tra PR và main. Khi push hoặc merge vào main, kiểm tra thành công sẽ gọi Render.
Render dùng SQLite cục bộ và tự tạo dữ liệu mẫu khi cơ sở dữ liệu trống. Dữ liệu có thể mất sau khi triển khai lại.
