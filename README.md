# Quản lý điểm thi

Dự án gồm 2 phần tách biệt ở thư mục gốc:
- `client/` — Ứng dụng desktop PySide6
- `backend/` — API FastAPI + MariaDB (SQL thuần với `pymysql`)

## Chạy Client (PySide6)

Chạy trong PowerShell từ thư mục `client/`:

```powershell
cd client
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Đăng nhập bằng `admin` / `admin123` hoặc tạo tài khoản thử nghiệm. Mọi tài khoản có cùng quyền.

- Ca Python có 45 điểm mẫu. Chọn Nhập điểm để thêm điểm cho A47215.
- Điểm từ 0 đến 10, tối đa hai chữ số thập phân. Dùng dấu phẩy hoặc dấu chấm.
- Dấu * báo có thay đổi điểm chưa lưu. Lưu thay đổi hoặc khóa bảng điểm sẽ lưu điểm của tất cả các ca trong phiên. Đăng xuất bỏ thay đổi điểm chưa lưu. Danh mục và tài khoản được cập nhật ngay.
- Xuất PDF hoặc Excel áp dụng cho các dòng được chọn trên nhiều trang. Nếu chưa chọn dòng nào, ứng dụng xuất toàn bộ kết quả lọc. Thống kê tính theo ca, lấy mốc đạt 5 điểm.
- Dữ liệu hiện tại nằm trong bộ nhớ, trở về mẫu ban đầu khi đóng ứng dụng (đang tích hợp dần với FastAPI và MariaDB trong `backend/`).

![Giao diện quản lý điểm thi](client/preview.png)

## Chạy Backend (FastAPI + MariaDB)

1. Tạo file `.env` ở thư mục gốc từ [.env.example](.env.example).
2. Khởi chạy MariaDB bằng Docker và chạy FastAPI local:

```powershell
docker compose up -d db
cd backend
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\fastapi dev main.py
```

Hoặc chạy trọn bộ cả MariaDB + Backend khi deploy:

```powershell
docker compose up -d --build
```

## Cấu trúc mã nguồn

```text
.
├── .env.example              # Mẫu biến môi trường (MariaDB, APP_ENV...)
├── docker-compose.yml        # Chạy chung MariaDB + FastAPI backend
├── backend/                  # --- SERVER (FastAPI + MariaDB SQL thuần) ---
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py
│   ├── core/
│   │   ├── config.py         # Đọc biến từ .env
│   │   └── database.py       # Connection pool MariaDB (pymysql + DBUtils)
│   ├── routers/
│   │   └── auth.py
│   └── sql/
│       └── init.sql          # Script SQL khởi tạo bảng
└── client/                   # --- DESKTOP (PySide6) ---
    ├── main.py               # Khởi tạo ứng dụng và truyền dữ liệu mẫu vào cửa sổ chính
    ├── build_ui.py           # Biên dịch file .ui sang ui/generated/
    ├── data.py               # Giữ dữ liệu trong bộ nhớ và kiểm tra đầu vào
    ├── reports.py            # Ghi tệp PDF và Excel
    ├── requirements.txt
    ├── preview.png
    └── ui/
        ├── window.py         # Quản lý menu, chuyển trang và đăng xuất
        ├── auth.py           # Hiển thị biểu mẫu đăng nhập và đăng ký
        ├── grades.py         # Xử lý bảng điểm, thống kê và xuất báo cáo
        ├── catalog.py        # Quản lý ca thi, sinh viên, môn thi và tài khoản
        ├── table.py          # Lớp TablePage dùng chung cho tìm kiếm, bảng và phân trang
        ├── widgets.py        # Nút, nhãn, hộp xác nhận và biểu mẫu dùng chung
        ├── forms/            # File .ui gốc thiết kế bằng Qt Designer
        └── generated/        # File .py biên dịch tự động bởi build_ui.py
```

## Chỉnh giao diện bằng Qt Designer

Từ thư mục `client/`, mở trang điểm bằng lệnh sau:

```powershell
cd client
pyside6-designer ui/forms/grades.ui
```

Ứng dụng chạy từ các module Python trong `client/ui/generated/`. Sau khi sửa và lưu file `.ui`, chạy hai lệnh sau từ thư mục `client/`:

```powershell
.\.venv\Scripts\python.exe build_ui.py
.\.venv\Scripts\python.exe main.py
```

Chỉ cần chạy `main.py` nếu chưa sửa giao diện. `build_ui.py` biên dịch lại các form và tạo bảng tra cứu `FORMS`. Ví dụ, `ui/forms/login.ui` tạo ra `ui/generated/ui_login.py`. Đặt mã sự kiện đăng nhập trong `ui/auth.py` và `ui/widgets.py` vì lần biên dịch sau sẽ ghi đè mã trong `ui/generated/`.

| Nội dung | Trang | Hộp thoại |
|---|---|---|
| Khung chính và menu | window.ui | login.ui |
| Điểm thi | grades.ui | grade.ui |
| Ca và phòng thi | sessions.ui | session.ui |
| Sinh viên | students.ui | student.ui |
| Môn thi | subjects.ui | subject.ui |
| Thống kê | statistics.ui | |
| Tài khoản | accounts.ui | register.ui |

Khi mở `window.ui`, vùng bên phải để trống vì Python sẽ đưa trang được chọn vào `pageContainer`. Python điền dữ liệu bảng, danh sách ca thi và số liệu biểu đồ khi chạy. Mỗi dòng dùng mẫu nút trong `row_actions.ui` và ô chọn trong `row_check.ui`. Cửa sổ hướng dẫn nằm trong `help.ui`.

Bạn có thể đổi bố cục, kích thước và nhãn. Giữ nguyên `objectName`, thứ tự menu, cột bảng và các trường nhập nếu chưa cập nhật mã Python tương ứng. Các ô `input0`, `input1`... được đọc theo số thứ tự. Hộp thoại thêm và sửa dùng cùng file, khi sửa trường mã sẽ được ẩn.

### Xử lý sự kiện

Bố cục nằm trong `client/ui/forms/*.ui`. Các file Python trong `client/ui/` đọc giao diện bằng `load_ui()` rồi nối tín hiệu bằng `.connect()`.

- `window.py` xử lý menu, hướng dẫn và đăng xuất.
- `auth.py` và `widgets.py` xử lý đăng nhập, đăng ký và gửi biểu mẫu.
- `table.py` xử lý tìm kiếm, chuyển trang, nút sửa và xóa theo mã bản ghi.
- `grades.py` xử lý nhập, lưu, khóa điểm, chọn dòng, thống kê và xuất báo cáo.
- `catalog.py` xử lý thao tác trên các danh mục và danh sách tài khoản.

Ví dụ, nút `saveButton` được đặt trong `grades.ui`. Trong `grades.py`, `self.save = self.ui.saveButton` lấy nút đó và `self.save.clicked.connect(self.commit)` gọi hàm lưu khi người dùng bấm nút.
