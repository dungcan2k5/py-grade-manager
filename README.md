# EMS - Quản lý điểm thi

Dự án gồm 2 hệ thống tách biệt hoàn toàn (mỗi bên có `.env`, `.env.example` và `requirements.txt` riêng):
- `backend/` — API FastAPI + MariaDB (SQL thuần với `pymysql`, xác thực mật khẩu `bcrypt`)
- `client/` — Ứng dụng desktop PySide6 kết nối trực tiếp tới Backend qua REST API

## Chạy Backend (FastAPI + MariaDB)

1. Tạo file `backend/.env` từ [backend/.env.example](backend/.env.example).
2. Khởi chạy MariaDB bằng Docker và chạy FastAPI local:

```powershell
docker compose --env-file backend/.env up -d db
cd backend
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\fastapi dev main.py
```

Hoặc chạy trọn bộ MariaDB + Backend:

```powershell
docker compose --env-file backend/.env up -d --build
```

## Chạy Client (PySide6)

1. Tạo file `client/.env` từ [client/.env.example](client/.env.example):

```env
API_BASE_URL=http://127.0.0.1:8000
API_TIMEOUT=12
```

2. Chạy trong PowerShell từ thư mục `client/`:

```powershell
cd client
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

- Màn hình đăng nhập hỗ trợ **Đăng ký tài khoản Giảng viên mới** (lưu trực tiếp vào bảng `accounts` với quyền `Giảng viên`).
- **Phân quyền**:
  - `admin`: Toàn quyền CRUD điểm thi (gồm xóa điểm), tạo/sửa/xóa Sinh viên, Môn học và quản lý Tài khoản.
  - `Giảng viên`: Thêm/sửa điểm thi, tìm kiếm, sắp xếp, xem danh sách SV/Môn học và xem/xuất báo cáo thống kê.
- Sinh viên bị tick **Cấm thi** sẽ được bôi đỏ toàn bộ dòng trên bảng điểm cũng như trong tệp PDF/Excel xuất ra.
- Khi đóng gói `.exe` bằng PyInstaller trên GitHub Actions, truyền file `client/.env` (chứa `API_BASE_URL`) bằng `--add-data ".env;."` hoặc đặt `.env` cạnh file `.exe`; [client/config.py](client/config.py) tự động nạp theo thứ tự ưu tiên: biến môi trường hệ thống → `.env` cạnh `.exe` → `.env` đóng gói trong `.exe`.

![Giao diện quản lý điểm thi](client/preview.png)

## Cấu trúc mã nguồn

```text
.
├── docker-compose.yml        # Chạy chung MariaDB + FastAPI backend (--env-file backend/.env)
├── backend/                  # --- SERVER (FastAPI + MariaDB SQL thuần) ---
│   ├── .env.example          # Mẫu biến môi trường cho Backend & MariaDB
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py
│   ├── database.py           # Đọc backend/.env và cung cấp get_db() (pymysql)
│   ├── routers/
│   │   ├── auth.py           # Đăng nhập, đăng ký Giảng viên, quản lý tài khoản
│   │   ├── students.py       # CRUD sinh viên
│   │   ├── subjects.py       # CRUD môn học
│   │   └── marks.py          # CRUD điểm thi
│   └── sql/
│       └── init.sql          # Script SQL khởi tạo bảng
└── client/                   # --- DESKTOP (PySide6) ---
    ├── .env.example          # Mẫu biến môi trường (API_BASE_URL) cho Client / đóng gói .exe
    ├── requirements.txt
    ├── main.py               # Khởi tạo ứng dụng với ApiClient
    ├── config.py             # Đọc client/.env (hỗ trợ cả chạy source và PyInstaller .exe)
    ├── api.py                # Giao tiếp REST API với FastAPI backend
    ├── build_ui.py           # Biên dịch file .ui sang ui/generated/
    ├── reports.py            # Xuất bảng điểm & báo cáo thống kê (PDF, Excel)
    ├── preview.png
    └── ui/
        ├── styles.py         # Giao diện QSS theo phong cách EMS
        ├── icons.py          # Biểu tượng SVG sắc nét
        ├── window.py         # Khung chính, sidebar, header, breadcrumb và đăng xuất
        ├── auth.py           # Đăng nhập & đăng ký tài khoản Giảng viên
        ├── grades.py         # Bảng điểm, tìm kiếm 4 trường, sắp xếp từng cột, bôi đỏ Cấm thi
        ├── catalog.py        # Quản lý sinh viên, môn học và tài khoản theo phân quyền
        ├── statistics.py     # Thống kê KPI & biểu đồ cột matplotlib phân phối điểm theo môn
        ├── table.py          # Lớp TablePage dùng chung (phân trang, sắp xếp từng cột, delegate)
        ├── widgets.py        # Hộp thoại biểu mẫu, xác nhận, pill badge
        ├── forms/            # File .ui gốc thiết kế bằng Qt Designer
        └── generated/        # File .py biên dịch tự động bởi build_ui.py
```

## Chỉnh giao diện bằng Qt Designer

Sau khi sửa file `.ui` trong `client/ui/forms/`, biên dịch lại rồi chạy ứng dụng:

```powershell
cd client
.\.venv\Scripts\python.exe build_ui.py
.\.venv\Scripts\python.exe main.py
```
