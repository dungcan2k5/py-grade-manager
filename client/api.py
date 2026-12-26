import math
import unicodedata

import requests

from config import get_api_base_url, get_api_timeout

ROLE_ADMIN = "admin"
ROLE_LECTURER = "Giảng viên"

STATUS_BANNED = "Cấm thi"
STATUS_ELIGIBLE = ""
STATUS_ELIGIBLE_LABEL = "Đủ điều kiện"

SCORE_BINS = [
    ("0 - <4.0", "Kém", 0.0, 4.0, "#EF4444"),
    ("4.0 - <5.0", "Yếu", 4.0, 5.0, "#F97316"),
    ("5.0 - <6.5", "Trung bình", 5.0, 6.5, "#EAB308"),
    ("6.5 - <8.0", "Khá", 6.5, 8.0, "#3B82F6"),
    ("8.0 - <9.0", "Giỏi", 8.0, 9.0, "#10B981"),
    ("9.0 - 10", "Xuất sắc", 9.0, 10.01, "#059669"),
]


class ApiError(Exception):
    """Lỗi giao tiếp với FastAPI backend."""


def normalize_text(text: str) -> str:
    """Chuẩn hóa chuỗi tiếng Việt để tìm kiếm/sắp xếp không phân biệt dấu và hoa thường."""
    if not text:
        return ""
    text = text.replace("đ", "d").replace("Đ", "D")
    decomposed = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    return stripped.casefold().strip()


def matches_query(query: str, *fields: str) -> bool:
    q_raw = query.strip().casefold()
    if not q_raw:
        return True
    joined_raw = " ".join(str(f) for f in fields).casefold()
    if q_raw in joined_raw:
        return True
    return normalize_text(query) in normalize_text(joined_raw)


def parse_mark(raw: str, banned: bool = False) -> float:
    """Kiểm tra điểm hợp lệ theo schema MariaDB DECIMAL(3, 1): 0.0 -> 10.0, tối đa 1 chữ số thập phân."""
    text = raw.strip()
    if not text:
        if banned:
            return 0.0
        raise ValueError("Vui lòng nhập điểm thi (từ 0 đến 10).")
    if "_" in text:
        raise ValueError("Điểm phải từ 0 đến 10, tối đa 1 chữ số thập phân (VD: 8.5).")
    try:
        score = float(text.replace(",", "."))
    except ValueError:
        raise ValueError("Điểm phải là số từ 0 đến 10 (VD: 8.5).")
    if not math.isfinite(score) or not (0.0 <= score <= 10.0) or round(score, 1) != score:
        raise ValueError("Điểm phải từ 0 đến 10, tối đa 1 chữ số thập phân (VD: 8.5).")
    return round(score, 1)


class ApiClient:
    """Client kết nối trực tiếp tới FastAPI + MariaDB qua REST API."""

    def __init__(self, base_url: str | None = None, timeout: float | None = None):
        self.base_url = (base_url or get_api_base_url()).rstrip("/")
        self.timeout = timeout or get_api_timeout()
        self.session = requests.Session()
        self.current_user: dict | None = None

    def _extract_error(self, resp: requests.Response) -> str:
        try:
            data = resp.json()
        except ValueError:
            snippet = (resp.text or "").strip()[:140]
            return f"Lỗi máy chủ (HTTP {resp.status_code})" + (f": {snippet}" if snippet else ".")

        detail = data.get("detail")
        if isinstance(detail, str) and detail.strip():
            return detail.strip()
        if isinstance(detail, list) and detail:
            parts = []
            for err in detail[:3]:
                if not isinstance(err, dict):
                    continue
                loc = ".".join(str(p) for p in err.get("loc", []))
                raw_msg = str(err.get("msg", "")).replace("Value error, ", "").strip()
                if raw_msg.lower() == "field required":
                    raw_msg = "thiếu trường bắt buộc"
                parts.append(f"{loc}: {raw_msg}" if loc else raw_msg)
            if parts:
                msg = "; ".join(parts)
                if resp.status_code == 422 and any("query." in p for p in parts):
                    return (
                        f"API trên máy chủ không khớp phiên bản ({msg}). "
                        "Hãy kiểm tra xem backend mới đã chạy trên VPS chưa."
                    )
                return f"Dữ liệu không hợp lệ ({msg})."
        return f"Yêu cầu thất bại (HTTP {resp.status_code})."

    def _request(self, method: str, path: str, *, json=None, params=None):
        url = f"{self.base_url}{path}"
        try:
            resp = self.session.request(
                method,
                url,
                json=json,
                params=params,
                headers={"Accept": "application/json"},
                timeout=self.timeout,
            )
        except requests.Timeout as exc:
            raise ApiError(
                f"Kết nối tới máy chủ API ({self.base_url}) quá thời gian chờ."
            ) from exc
        except requests.RequestException as exc:
            raise ApiError(
                f"Không thể kết nối tới máy chủ API ({self.base_url}). "
                "Vui lòng kiểm tra mạng hoặc cấu hình API_BASE_URL trong tệp .env."
            ) from exc

        if resp.status_code >= 400:
            raise ApiError(self._extract_error(resp))

        if not resp.content:
            return None
        return resp.json()

    # --- Auth & Role check ---
    @property
    def username(self) -> str:
        return self.current_user["username"] if self.current_user else ""

    @property
    def full_name(self) -> str:
        return self.current_user["full_name"] if self.current_user else ""

    @property
    def role(self) -> str:
        return self.current_user["role"] if self.current_user else ""

    def is_admin(self) -> bool:
        return bool(self.current_user and self.role.strip().lower() == ROLE_ADMIN)

    def _require_admin(self, action: str) -> None:
        if not self.is_admin():
            raise PermissionError(f"Chỉ tài khoản Admin mới có quyền {action}.")

    def login(self, username: str, password: str) -> dict:
        data = self._request(
            "POST",
            "/api/auth/login",
            json={"username": username.strip(), "password": password},
        )
        self.current_user = {
            "username": data["username"],
            "full_name": data["full_name"],
            "role": data["role"],
        }
        return self.current_user

    def logout(self) -> None:
        self.current_user = None

    def register_lecturer(self, username: str, full_name: str, password: str) -> dict:
        username = username.strip()
        full_name = full_name.strip()
        if len(username) < 3 or not username.replace("_", "").isalnum() or " " in username:
            raise ValueError("Tên đăng nhập tối thiểu 3 ký tự, chỉ gồm chữ, số và dấu gạch dưới (_).")
        if not full_name:
            raise ValueError("Vui lòng nhập họ và tên.")
        if len(password) < 6:
            raise ValueError("Mật khẩu cần ít nhất 6 ký tự.")
        return self._request(
            "POST",
            "/api/auth/register",
            json={"username": username, "full_name": full_name, "password": password},
        )

    def list_accounts(self) -> list[dict]:
        return self._request("GET", "/api/accounts") or []

    def create_account(self, username: str, full_name: str, password: str, role: str) -> dict:
        self._require_admin("tạo tài khoản trong quản trị")
        username = username.strip()
        full_name = full_name.strip()
        if len(username) < 3 or not username.replace("_", "").isalnum() or " " in username:
            raise ValueError("Tên đăng nhập tối thiểu 3 ký tự, chỉ gồm chữ, số và dấu gạch dưới (_).")
        if not full_name:
            raise ValueError("Vui lòng nhập họ và tên.")
        if len(password) < 6:
            raise ValueError("Mật khẩu cần ít nhất 6 ký tự.")
        return self._request(
            "POST",
            "/api/accounts",
            json={
                "username": username,
                "full_name": full_name,
                "password": password,
                "role": role,
            },
        )

    def delete_account(self, username: str) -> None:
        self._require_admin("xóa tài khoản")
        if username == self.username:
            raise ValueError("Không thể tự xóa tài khoản đang đăng nhập.")
        self._request("DELETE", f"/api/accounts/{username}")

    # --- Students ---
    def list_students(self) -> list[dict]:
        return self._request("GET", "/api/students") or []

    def create_student(self, student_id: str, full_name: str) -> dict:
        self._require_admin("thêm sinh viên")
        code = student_id.strip().upper()
        full_name = full_name.strip()
        if not code or len(code) > 8:
            raise ValueError("Mã sinh viên phải từ 1 đến 8 ký tự.")
        if not full_name:
            raise ValueError("Họ và tên không được để trống.")
        return self._request(
            "POST",
            "/api/students",
            json={"student_id": code, "full_name": full_name},
        )

    def update_student(self, student_id: str, full_name: str) -> dict:
        self._require_admin("sửa sinh viên")
        full_name = full_name.strip()
        if not full_name:
            raise ValueError("Họ và tên không được để trống.")
        return self._request(
            "PUT",
            f"/api/students/{student_id}",
            json={"full_name": full_name},
        )

    def delete_student(self, student_id: str) -> None:
        self._require_admin("xóa sinh viên")
        self._request("DELETE", f"/api/students/{student_id}")

    # --- Subjects ---
    def list_subjects(self, only_assigned: bool = False) -> list[dict]:
        params = {}
        if only_assigned and not self.is_admin() and self.username:
            params["username"] = self.username
        return self._request("GET", "/api/subjects", params=params) or []

    # --- Lecturer Subject Assignments ---
    def get_assigned_subjects(self, username: str) -> list[int]:
        rows = self._request("GET", "/api/assignments", params={"username": username}) or []
        return [int(r["subject_id"]) for r in rows]

    def set_assigned_subjects(self, username: str, subject_ids: list[int]) -> list[int]:
        self._require_admin("phân công môn học cho giảng viên")
        res = self._request(
            "PUT",
            f"/api/assignments/{username}",
            json={"subject_ids": [int(sid) for sid in subject_ids]},
        )
        return [int(sid) for sid in res.get("subject_ids", [])]

    def create_subject(self, subject_name: str) -> dict:
        self._require_admin("thêm môn học")
        name = subject_name.strip()
        if not name:
            raise ValueError("Tên môn học không được để trống.")
        return self._request("POST", "/api/subjects", json={"subject_name": name})

    def update_subject(self, subject_id: int, subject_name: str) -> dict:
        self._require_admin("sửa môn học")
        name = subject_name.strip()
        if not name:
            raise ValueError("Tên môn học không được để trống.")
        return self._request(
            "PUT",
            f"/api/subjects/{subject_id}",
            json={"subject_name": name},
        )

    def delete_subject(self, subject_id: int) -> None:
        self._require_admin("xóa môn học")
        self._request("DELETE", f"/api/subjects/{subject_id}")

    # --- Marks ---
    def list_marks(self, subject_id: int | str | None = None, only_assigned: bool = False) -> list[dict]:
        params = {}
        if subject_id is not None and subject_id != "ALL":
            params["subject_id"] = int(subject_id)
        if only_assigned and not self.is_admin() and self.username:
            params["username"] = self.username
        rows = self._request("GET", "/api/marks", params=params) or []
        result = []
        for r in rows:
            is_banned = (r.get("status") or "").strip() == STATUS_BANNED
            result.append({
                "id": int(r["id"]),
                "student_id": str(r["student_id"]),
                "full_name": str(r["full_name"]),
                "subject_id": int(r["subject_id"]),
                "subject_name": str(r["subject_name"]),
                "mark": float(r["mark"]),
                "last_updated_by": str(r.get("last_updated_by") or ""),
                "status": STATUS_BANNED if is_banned else STATUS_ELIGIBLE_LABEL,
                "is_banned": is_banned,
            })
        return result

    def create_mark(
        self,
        student_id: str,
        subject_id: int,
        raw_mark: str,
        banned: bool = False,
    ) -> dict:
        score = parse_mark(raw_mark, banned=banned)
        return self._request(
            "POST",
            "/api/marks",
            json={
                "student_id": student_id,
                "subject_id": int(subject_id),
                "mark": score,
                "status": STATUS_BANNED if banned else STATUS_ELIGIBLE,
                "last_updated_by": self.username or None,
            },
        )

    def update_mark(self, mark_id: int, raw_mark: str, banned: bool = False) -> dict:
        score = parse_mark(raw_mark, banned=banned)
        return self._request(
            "PUT",
            f"/api/marks/{mark_id}",
            json={
                "mark": score,
                "status": STATUS_BANNED if banned else STATUS_ELIGIBLE,
                "last_updated_by": self.username or None,
            },
        )

    def delete_mark(self, mark_id: int) -> None:
        self._require_admin("xóa điểm thi")
        self._request("DELETE", f"/api/marks/{mark_id}")

    # --- Statistics ---
    @staticmethod
    def compute_statistics(
        marks_rows: list[dict],
        total_system_students: int,
        subject_id: int | str = "ALL",
        subject_label: str = "Tất cả môn học",
    ) -> dict:
        unique_students = {r["student_id"] for r in marks_rows}
        total_records = len(marks_rows)
        total_students = len(unique_students)
        banned_count = sum(1 for r in marks_rows if r["is_banned"])
        passed_count = sum(1 for r in marks_rows if (not r["is_banned"]) and r["mark"] >= 5.0)

        scores = [r["mark"] for r in marks_rows]
        avg_mark = sum(scores) / total_records if total_records else None
        max_mark = max(scores) if total_records else None
        min_mark = min(scores) if total_records else None

        bins = []
        for label, grade_name, low, high, color in SCORE_BINS:
            count = sum(1 for s in scores if low <= s < high)
            pct = (count / total_records * 100.0) if total_records else 0.0
            bins.append({
                "range": label,
                "label": grade_name,
                "count": count,
                "percent": pct,
                "color": color,
            })

        return {
            "subject_id": subject_id,
            "subject_label": subject_label,
            "total_system_students": total_system_students,
            "total_students": total_students,
            "total_records": total_records,
            "avg_mark": avg_mark,
            "max_mark": max_mark,
            "min_mark": min_mark,
            "passed_count": passed_count,
            "passed_percent": (passed_count / total_records * 100.0) if total_records else 0.0,
            "banned_count": banned_count,
            "banned_percent": (banned_count / total_records * 100.0) if total_records else 0.0,
            "bins": bins,
            "rows": marks_rows,
        }
