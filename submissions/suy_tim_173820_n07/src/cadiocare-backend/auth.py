from datetime import datetime, timedelta, timezone
from typing import Any, Callable, Optional
import bcrypt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from sqlalchemy import func, or_
from sqlalchemy.orm import Session

# Cấu hình bảo mật JWT Token
SECRET_KEY = "cadiocare_secret_key_secure_2026"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 480
bearer_scheme = HTTPBearer(auto_error=False)


def get_password_hash(password: str) -> str:
    """Mã hóa mật khẩu an toàn trực tiếp bằng thư viện bcrypt chuẩn."""
    if len(password.encode("utf-8")) > 72:
        password = password[:72]
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Kiểm tra khớp mật khẩu (hỗ trợ cả hash bcrypt và chuỗi thường dự phòng)."""
    if not hashed_password:
        return False
    try:
        if len(plain_password.encode("utf-8")) > 72:
            plain_password = plain_password[:72]
        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )
    except Exception:
        return plain_password == hashed_password


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> dict:
    """Giải mã và kiểm tra tính hợp lệ của JWT Bearer token."""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if not payload.get("sub") or not payload.get("role"):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token không hợp lệ hoặc thiếu thông tin vai trò.",
            )
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ hoặc đã hết hạn.",
        )


def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer_scheme),
) -> dict:
    """Dependency xác thực JWT ở phía máy chủ cho các endpoint được bảo vệ."""
    if not credentials or credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Yêu cầu xác thực Bearer Token.",
        )
    return decode_access_token(credentials.credentials)


def require_roles(*allowed_roles: str) -> Callable:
    """Dependency kiểm tra phân quyền RBAC phía máy chủ theo vai trò trong JWT."""
    allowed = {r.upper() for r in allowed_roles}

    def _role_checker(current_user: dict = Depends(get_current_user)) -> dict:
        user_role = str(current_user.get("role", "")).upper()
        if user_role not in allowed:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Vai trò '{user_role}' không có quyền truy cập chức năng này (yêu cầu: {', '.join(sorted(allowed))}).",
            )
        return current_user

    return _role_checker


def find_user_by_identifier(db: Session, user_model: Any, identifier: str) -> Optional[Any]:
    """Tìm người dùng theo username, email hoặc patient_code (nếu model có cột này)."""
    clean_id = (identifier or "").strip()
    if not clean_id:
        return None
    lower_id = clean_id.lower()

    filters = [
        func.lower(user_model.username) == lower_id,
        func.lower(user_model.email) == lower_id,
    ]
    if hasattr(user_model, "patient_code"):
        filters.append(func.lower(user_model.patient_code) == lower_id)

    return db.query(user_model).filter(or_(*filters)).first()


def authenticate_user_login(
    db: Session,
    user_model: Any,
    identifier: str,
    password: str,
) -> dict:
    """
    Xác thực đăng nhập từ database chung:
    - Trả về dict lỗi (status_code, detail) nếu sai thông tin, chờ duyệt hoặc bị khóa.
    - Trả về dict thông tin đăng nhập + access_token nếu hợp lệ.
    """
    user = find_user_by_identifier(db, user_model, identifier)
    if not user:
        return {
            "ok": False,
            "status_code": 401,
            "detail": "Tên đăng nhập hoặc mật khẩu không chính xác.",
        }

    status_val = str(getattr(user, "status", "") or "").strip()
    if status_val == "Chờ duyệt":
        return {
            "ok": False,
            "status_code": 403,
            "detail": "Tài khoản đang chờ Quản trị viên cấp quyền & kích hoạt.",
        }

    if status_val in ("Bị khóa", "Tạm ngưng") or getattr(user, "is_active", True) is False:
        return {
            "ok": False,
            "status_code": 403,
            "detail": "Tài khoản này đang bị khóa bởi Quản trị viên hệ thống.",
        }

    if not verify_password(password, user.hashed_password):
        return {
            "ok": False,
            "status_code": 401,
            "detail": "Tên đăng nhập hoặc mật khẩu không chính xác.",
        }

    role_upper = str(user.role or "DOCTOR").upper()
    full_name = getattr(user, "full_name", None) or user.username
    department_or_code = getattr(user, "department_or_code", None) or getattr(
        user, "department", None
    )
    patient_code = getattr(user, "patient_code", None)

    token = create_access_token(
        data={
            "sub": user.username,
            "user_id": user.id,
            "role": role_upper,
        }
    )

    return {
        "ok": True,
        "access_token": token,
        "token_type": "bearer",
        "username": user.username,
        "full_name": full_name,
        "email": user.email,
        "role": role_upper,
        "department": department_or_code,
        "departmentOrCode": department_or_code,
        "patient_code": patient_code,
    }