import os
from datetime import timedelta
from pathlib import Path
import pytest
from fastapi.testclient import TestClient

# Sử dụng SQLite cục bộ riêng cho bộ kiểm thử tự động (không phụ thuộc PostgreSQL)
TEST_DB_FILE = Path(__file__).resolve().parent / "test_cadiocare_automated.db"
if TEST_DB_FILE.exists():
    TEST_DB_FILE.unlink()
os.environ["DATABASE_URL"] = f"sqlite:///{TEST_DB_FILE.as_posix()}"

import auth  # noqa: E402
import main  # noqa: E402
from database import SessionLocal  # noqa: E402
from models import User  # noqa: E402


@pytest.fixture(scope="module")
def client():
    main.init_database()
    with TestClient(main.app) as c:
        yield c
    main.engine.dispose()
    if TEST_DB_FILE.exists():
        TEST_DB_FILE.unlink()


def _create_user_and_token(username: str, email: str, password: str, role: str, status_val: str = "Hoạt động"):
    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.username == username).first()
        if not existing:
            u = User(
                username=username,
                full_name=f"Test {role}",
                email=email,
                hashed_password=auth.get_password_hash(password),
                role=role,
                status=status_val,
                is_active=(status_val == "Hoạt động"),
            )
            db.add(u)
            db.commit()
            db.refresh(u)
            uid = u.id
        else:
            uid = existing.id
    finally:
        db.close()
    token = auth.create_access_token({"sub": username, "user_id": uid, "role": role})
    return token


# ============================================================================
# 1. UNIT TEST LOGIC LÕI XÁC THỰC (auth.py)
# ============================================================================
def test_password_hash_and_verify_bcrypt():
    raw = "CardioCare@2026"
    hashed = auth.get_password_hash(raw)
    assert hashed != raw
    assert auth.verify_password(raw, hashed) is True
    assert auth.verify_password("WrongPass!", hashed) is False
    assert auth.verify_password(raw, "") is False

    # Kiểm tra cắt mật khẩu > 72 bytes không gây lỗi bcrypt
    long_pw = "A" * 90
    long_hash = auth.get_password_hash(long_pw)
    assert auth.verify_password(long_pw, long_hash) is True


def test_jwt_create_and_decode_valid_expired_invalid():
    token = auth.create_access_token({"sub": "doc01", "user_id": 1, "role": "DOCTOR"})
    payload = auth.decode_access_token(token)
    assert payload["sub"] == "doc01"
    assert payload["role"] == "DOCTOR"

    # Token giả mạo -> 401
    with pytest.raises(main.HTTPException) as exc_invalid:
        auth.decode_access_token("invalid.jwt.token")
    assert exc_invalid.value.status_code == 401

    # Token hết hạn -> 401
    expired_token = auth.create_access_token(
        {"sub": "doc01", "user_id": 1, "role": "DOCTOR"},
        expires_delta=timedelta(seconds=-5),
    )
    with pytest.raises(main.HTTPException) as exc_exp:
        auth.decode_access_token(expired_token)
    assert exc_exp.value.status_code == 401


# ============================================================================
# 2. KIỂM THỬ HEALTH CHECK & LUỒNG ĐĂNG KÝ / ĐĂNG NHẬP
# ============================================================================
def test_health_check_endpoints(client):
    r1 = client.get("/health")
    assert r1.status_code == 200
    assert r1.json()["status"] == "ok"

    r2 = client.get("/")
    assert r2.status_code == 200
    assert r2.json()["service"] == "CADIOCARE Backend API"


def test_register_and_login_flow(client):
    reg_payload = {
        "username": "patient_auto_01",
        "email": "patient_auto_01@example.com",
        "password": "Password123!",
        "role": "PATIENT",
    }
    res_reg = client.post("/api/auth/register", json=reg_payload)
    assert res_reg.status_code == 201
    assert res_reg.json()["username"] == "patient_auto_01"

    # Trùng username -> 400 với định dạng lỗi thống nhất
    res_dup = client.post("/api/auth/register", json=reg_payload)
    assert res_dup.status_code == 400
    assert res_dup.json()["status"] == "error"
    assert res_dup.json()["error"]["code"] == 400

    # Đăng nhập đúng -> 200 + access_token
    res_login = client.post(
        "/api/auth/login",
        json={"username": "patient_auto_01", "password": "Password123!"},
    )
    assert res_login.status_code == 200
    data = res_login.json()
    assert data["token_type"] == "bearer"
    assert data["role"] == "PATIENT"
    assert len(data["access_token"]) > 20

    # Sai mật khẩu -> 401
    res_bad = client.post(
        "/api/auth/login",
        json={"username": "patient_auto_01", "password": "WrongPassword"},
    )
    assert res_bad.status_code == 401
    assert res_bad.json()["status"] == "error"


def test_login_blocked_for_locked_and_pending_accounts(client):
    _create_user_and_token("locked_user", "locked@example.com", "123456", "PATIENT", status_val="Bị khóa")
    _create_user_and_token("pending_user", "pending@example.com", "123456", "DOCTOR", status_val="Chờ duyệt")

    r_locked = client.post("/api/auth/login", json={"username": "locked_user", "password": "123456"})
    assert r_locked.status_code == 403

    r_pending = client.post("/api/auth/login", json={"username": "pending_user", "password": "123456"})
    assert r_pending.status_code == 403


# ============================================================================
# 3. KIỂM THỬ NGHIỆP VỤ LÕI (SINH HIỆU, CẢNH BÁO, ETL, ĐỒNG BỘ HỒ SƠ)
# ============================================================================
def test_vitals_normal_high_bp_and_validation_error(client):
    patient_token = _create_user_and_token("pat_vital", "pat_vital@example.com", "123456", "PATIENT")
    headers = {"Authorization": f"Bearer {patient_token}"}

    # Huyết áp bình thường -> không phát sinh cảnh báo
    res_normal = client.post(
        "/vitals",
        headers=headers,
        json={
            "patient_id": "BN-2026-101",
            "weight_kg": 62.0,
            "systolic_bp": 125,
            "diastolic_bp": 80,
            "heart_rate": 74,
            "edema_level": 1,
        },
    )
    assert res_normal.status_code == 201
    assert res_normal.json()["alerts_triggered"] == []

    # Huyết áp >= 160 -> phát sinh cảnh báo YELLOW_BP_HIGH
    res_high = client.post(
        "/vitals",
        headers=headers,
        json={
            "patient_id": "BN-2026-101",
            "weight_kg": 64.5,
            "systolic_bp": 168,
            "diastolic_bp": 95,
            "heart_rate": 92,
            "edema_level": 2,
        },
    )
    assert res_high.status_code == 201
    alerts = res_high.json()["alerts_triggered"]
    assert len(alerts) == 1
    assert alerts[0]["type"] == "YELLOW_BP_HIGH"

    # Đầu vào sai ngưỡng (cân nặng âm) -> 422 với định dạng lỗi thống nhất
    res_invalid = client.post(
        "/vitals",
        headers=headers,
        json={
            "patient_id": "BN-2026-101",
            "weight_kg": 5.0,
            "systolic_bp": 120,
            "diastolic_bp": 80,
            "heart_rate": 70,
        },
    )
    assert res_invalid.status_code == 422
    assert res_invalid.json()["status"] == "error"
    assert res_invalid.json()["error"]["code"] == 422


def test_alert_acknowledge_and_etl_normalize(client):
    doc_token = _create_user_and_token("doc_core", "doc_core@example.com", "123456", "DOCTOR")
    headers = {"Authorization": f"Bearer {doc_token}"}

    # Xác nhận cảnh báo ALT-901 có sẵn
    res_ack = client.put("/alerts/ALT-901/acknowledge?doctor_id=DOC-2026-001", headers=headers)
    assert res_ack.status_code == 200
    assert res_ack.json()["data"]["status"] == "ACKNOWLEDGED"

    # Mã cảnh báo không tồn tại -> 404
    res_404 = client.put("/alerts/ALT-KHONG-TON-TAI/acknowledge", headers=headers)
    assert res_404.status_code == 404
    assert res_404.json()["status"] == "error"

    # Chuẩn hóa ETL 211 biến snake_case
    res_etl = client.post(
        "/etl/normalize",
        headers=headers,
        json={
            "patient_id": "BN-2026-101",
            "encounter_id": "ENC-2026-01",
            "source_system": "HIS_MOCK",
            "raw_data": {"age": 68, "nyha": 3, "lvef": 32.5, "sys_bp": 145},
        },
    )
    assert res_etl.status_code == 200
    norm = res_etl.json()["normalized_payload"]
    assert norm["total_standardized_variables_mapped"] == 211
    assert norm["etl_status"] == "SUCCESS_NORMALIZED"


def test_patient_appointment_template_sync_apis(client):
    res_p = client.post(
        "/api/patients",
        json={
            "patientCode": "BN-SYNC-001",
            "fullName": "Nguyễn Văn A (Giả lập)",
            "age": 67,
            "gender": "Nam",
            "hfType": "HFrEF",
            "lvefValue": 34,
            "nyha": "III",
        },
    )
    assert res_p.status_code in (200, 201)
    assert client.get("/api/patients").status_code == 200

    res_a = client.post(
        "/api/appointments",
        json={
            "patientCode": "BN-SYNC-001",
            "patientName": "Nguyễn Văn A (Giả lập)",
            "doctorUsername": "doc_core",
            "appointmentDate": "2026-12-30",
            "timeSlot": "09:00 - 09:30",
            "reason": "Tái khám định kỳ",
        },
    )
    assert res_a.status_code in (200, 201)
    assert client.get("/api/appointments").status_code == 200

    res_t = client.post(
        "/api/medical-templates",
        json={
            "templateKey": "tpl_hf_v1",
            "code": "BA-ST-01",
            "name": "Bệnh án suy tim chuẩn",
            "version": "v1.0",
        },
    )
    assert res_t.status_code in (200, 201)
    assert client.get("/api/medical-templates").status_code == 200


# ============================================================================
# 4. KIỂM THỬ BẢO MẬT PHÂN QUYỀN RBAC PHÍA MÁY CHỦ (HẠNG MỤC 5)
# ============================================================================
def test_rbac_unauthenticated_rejected_401(client):
    assert client.get("/api/admin/users").status_code == 401
    assert client.put("/alerts/ALT-901/acknowledge").status_code == 401
    assert client.post("/etl/normalize", json={"patient_id": "BN-1", "encounter_id": "E1"}).status_code == 401
    assert client.post(
        "/vitals",
        json={"patient_id": "BN-1", "weight_kg": 60, "systolic_bp": 120, "diastolic_bp": 80, "heart_rate": 70},
    ).status_code == 401


def test_rbac_patient_forbidden_403(client):
    pat_token = _create_user_and_token("rbac_pat", "rbac_pat@example.com", "123456", "PATIENT")
    headers = {"Authorization": f"Bearer {pat_token}"}

    r_admin = client.get("/api/admin/users", headers=headers)
    assert r_admin.status_code == 403
    assert r_admin.json()["error"]["code"] == 403

    r_approve = client.post("/api/admin/users/approve", headers=headers, json={"username": "x", "role": "DOCTOR"})
    assert r_approve.status_code == 403

    r_alert = client.put("/alerts/ALT-901/acknowledge", headers=headers)
    assert r_alert.status_code == 403

    r_etl = client.post("/etl/normalize", headers=headers, json={"patient_id": "BN-1", "encounter_id": "E1"})
    assert r_etl.status_code == 403


def test_rbac_doctor_forbidden_on_admin_allowed_on_clinical(client):
    doc_token = _create_user_and_token("rbac_doc", "rbac_doc@example.com", "123456", "DOCTOR")
    headers = {"Authorization": f"Bearer {doc_token}"}

    # Bác sĩ không được gọi API quản trị tài khoản của Admin -> 403
    assert client.get("/api/admin/users", headers=headers).status_code == 403
    # Bác sĩ được phép xử lý cảnh báo -> 200
    assert client.put("/alerts/ALT-901/acknowledge", headers=headers).status_code == 200


def test_rbac_admin_allowed_200(client):
    admin_token = _create_user_and_token("rbac_admin", "rbac_admin@example.com", "123456", "ADMIN")
    headers = {"Authorization": f"Bearer {admin_token}"}

    r_list = client.get("/api/admin/users", headers=headers)
    assert r_list.status_code == 200
    assert r_list.json()["status"] == "success"

    r_approve = client.post(
        "/api/admin/users/approve",
        headers=headers,
        json={"username": "approved_doc_01", "email": "approved_doc@example.com", "role": "DOCTOR"},
    )
    assert r_approve.status_code == 200
