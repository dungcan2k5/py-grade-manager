from datetime import datetime
from hashlib import pbkdf2_hmac
from secrets import token_bytes, compare_digest


class Demo:
    """Dữ liệu tạm trong phiên chạy. Mã SV, mã môn và mã ca là khóa cố định."""

    def __init__(self):
        names = "Nguyễn Văn An|Lê Thị Bình|Trần Quang Cường|Phạm Minh Dũng|Hoàng Thị Đào|Bùi Tiến Đạt|Đặng Thu Hà|Nguyễn Huy Hoàng|Vũ Minh Khánh|Ngô Phương Linh".split("|")
        names += [a + " " + b for a in ["Lê Minh", "Phạm Anh", "Nguyễn Thanh", "Võ Hoài", "Đỗ Ngọc"]
                  for b in "Hải Hân Nam Tú Anh Thư Phúc".split()]
        self.students = {f"A{47170+i}": [n, f"CNTT0{1+i//15}"] for i,n in enumerate(names)}
        self.subjects = {"IT302": ["Lập trình Python"], "IT205": ["Cơ sở dữ liệu"]}
        self.sessions = {"C01": ["IT302","Ca 1","P.A201","22/12/2026 08:00"],
                         "C02": ["IT205","Ca 2","P.B102","23/12/2026 13:30"]}
        self.users = {}
        self.register("admin", "Trần Minh Đức", "admin123")
        self.locked = set()
        self.grades = {}
        for i, student in enumerate(self.students):
            scores = [8.5,9,7.2,8,5.5,9.5,6.8,8.2,7,8.8]
            self.grades["C01", student] = (scores[i] if i < 10 else (32+i*17%69)/10, "admin")
            if i < 16:
                self.grades["C02", student] = ((40+i*13%61)/10, "admin")

        self.students["A47215"] = ["Mai Thu Trang", "CNTT03"]

        self.save_grades()

    def save_grades(self):
        self.saved = self.grades.copy()

    def has_changes(self):
        return self.saved != self.grades

    def discard_changes(self):
        self.grades = self.saved.copy()

    def register(self, key, name, password):
        if key in self.users or not key.replace("_","").isalnum() or " " in key:
            raise ValueError("Tên đăng nhập đã tồn tại hoặc không hợp lệ.")
        if len(password) < 6:
            raise ValueError("Mật khẩu cần ít nhất 6 ký tự.")
        salt = token_bytes(16)
        self.users[key] = [name, salt, self.digest(password, salt)]

    @staticmethod
    def digest(password, salt):
        return pbkdf2_hmac("sha256", password.encode(), salt, 600000)

    def login(self, key, password):
        if key not in self.users or not compare_digest(self.digest(password, self.users[key][1]), self.users[key][2]):
            raise ValueError("Sai tên đăng nhập hoặc mật khẩu.")

    def subject(self, code):
        return f"[{code}] {self.subjects[code][0]}"

    def session(self, key):
        code, shift, room, date = self.sessions[key]
        return f"{shift} - {room} - {date}"

    def check_reference(self, table, key, deleting=False):
        if table is self.students:
            refs = [c for c,s in self.grades if s == key]
        elif table is self.subjects:
            refs = [c for c,v in self.sessions.items() if v[0] == key]
        else:
            refs = [c for c,s in self.grades if c == key]
        if set(refs) & self.locked or (deleting and refs):
            raise ValueError("Dữ liệu đang được sử dụng hoặc thuộc bảng điểm đã khóa.")

    def save_item(self, table, old, key, values):
        if old is None and key in table:
            raise ValueError("Mã này đã tồn tại.")
        if old:
            self.check_reference(table, old)
        if table is self.sessions:
            try:
                date = datetime.strptime(values[-1], "%d/%m/%Y %H:%M")
            except ValueError:
                raise ValueError("Nhập ngày giờ hợp lệ theo mẫu 22/12/2026 08:00.")
            values[-1] = date.strftime("%d/%m/%Y %H:%M")
            if any(k != old and v[2:] == values[2:] for k,v in table.items()):
                raise ValueError("Phòng đã có ca thi vào thời điểm này.")
            if old and values[0] != table[old][0]:
                self.check_reference(table, old, True)
        table[key] = values

    def grade(self, session, student, raw, user, editing=False):
        if session in self.locked:
            raise ValueError("Bảng điểm đã khóa.")
        if not editing and (session,student) in self.grades:
            raise ValueError("Sinh viên đã có điểm trong ca thi này.")
        try:
            score = float(raw.replace(",","."))
            if not 0 <= score <= 10 or round(score,2) != score or "_" in raw:
                raise ValueError
        except ValueError:
            raise ValueError("Điểm phải từ 0 đến 10, tối đa 2 chữ số thập phân.")
        self.grades[session,student] = score,user
