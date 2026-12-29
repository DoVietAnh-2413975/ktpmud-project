# BÁO CÁO KIỂM THỬ TỰ ĐỘNG & ĐỘ PHỦ MÃ (AUTOMATED TEST & COVERAGE REPORT)

* **Dự án:** CardioCare – Hệ thống quản lý bệnh nhân suy tim (Nhóm N07 – Lớp 173820)
* **Thời điểm chạy gần nhất:** 29/12/2026 (22:34 GMT+7)
* **Môi trường chạy:** Windows 11, Python 3.14.0, `pytest 9.2.0`, `pytest-cov 7.1.0`, FastAPI `TestClient` + SQLite cục bộ riêng cho kiểm thử
* **Tệp kiểm thử tự động:** `src/cadiocare-backend/test_core_rbac.py` (12 kịch bản logic lõi + RBAC) và `src/cadiocare-backend/test_kpis.py` (3 kịch bản KPI hiệu năng/an toàn)

---

## 1. Lệnh chạy kiểm thử tự động bằng một lệnh duy nhất

Tại thư mục `src/cadiocare-backend`:

```bash
pytest -v --cov=auth --cov=main --cov=models --cov-report=term-missing test_core_rbac.py test_kpis.py
```

---

## 2. Minh chứng kết quả chạy thật gần nhất (15/15 PASSED)

```text
============================= test session starts =============================
platform win32 -- Python 3.14.0, pytest-9.2.0, pluggy-1.7.0
rootdir: D:\Hust\KTPMUD\ktpmud-project\submissions\suy_tim_173820_n07\src\cadiocare-backend
plugins: anyio-4.16.0, cov-7.1.0
collecting ... collected 15 items

test_core_rbac.py::test_password_hash_and_verify_bcrypt PASSED           [  6%]
test_core_rbac.py::test_jwt_create_and_decode_valid_expired_invalid PASSED [ 13%]
test_core_rbac.py::test_health_check_endpoints PASSED                    [ 20%]
test_core_rbac.py::test_register_and_login_flow PASSED                   [ 26%]
test_core_rbac.py::test_login_blocked_for_locked_and_pending_accounts PASSED [ 33%]
test_core_rbac.py::test_vitals_normal_high_bp_and_validation_error PASSED [ 40%]
test_core_rbac.py::test_alert_acknowledge_and_etl_normalize PASSED       [ 46%]
test_core_rbac.py::test_patient_appointment_template_sync_apis PASSED    [ 53%]
test_core_rbac.py::test_rbac_unauthenticated_rejected_401 PASSED         [ 60%]
test_core_rbac.py::test_rbac_patient_forbidden_403 PASSED                [ 66%]
test_core_rbac.py::test_rbac_doctor_forbidden_on_admin_allowed_on_clinical PASSED [ 73%]
test_core_rbac.py::test_rbac_admin_allowed_200 PASSED                    [ 80%]
test_kpis.py::test_vitals_api_response_time_kpi PASSED                   [ 86%]
test_kpis.py::test_account_auto_lock_after_5_failed_attempts PASSED      [ 93%]
test_kpis.py::test_etl_pipeline_snake_case_integrity PASSED              [100%]

=============================== tests coverage ================================
Name        Stmts   Miss  Cover   Missing
-----------------------------------------
auth.py        81      5    94%   37-38, 57, 101, 127
main.py       419    118    72%   48-50, 124, 196-197, 200-201, 288, 290, 317, 346, 357-373, 390, 392, 394, 422-452, 468, 479, 496-517, 558-559, 579, 586-587, 589, 608-625, 682, 686, 711, 746-757, 788, 803, 810, 827-838
models.py      57      0   100%
-----------------------------------------
TOTAL         557    123    78%
======================= 15 passed, 14 warnings in 4.44s =======================
```

---

## 3. Tóm tắt độ phủ mã phần lõi & Giải thích phần chưa phủ

| Module lõi | Tổng lệnh (Stmts) | Chưa phủ (Miss) | Độ phủ (Cover) | Đánh giá |
| :--- | :---: | :---: | :---: | :--- |
| `models.py` | 57 | 0 | **100%** | Phủ hoàn toàn 4 bảng ORM (`users`, `patients`, `appointments`, `medical_templates`). |
| `auth.py` | 81 | 5 | **94%** | Phủ gần như toàn bộ băm `bcrypt`, tạo/giải mã JWT, đăng nhập và phân quyền `require_roles`. |
| `main.py` | 419 | 118 | **72%** | Phủ toàn bộ luồng nghiệp vụ chính, định dạng lỗi thống nhất, sinh hiệu/cảnh báo, ETL và RBAC. |
| **Tổng phần lõi** | **557** | **123** | **78%** | Đạt độ phủ tốt cho logic lõi Backend. |

**Giải thích 22% phần chưa phủ (123 dòng):**
1. **Nhánh cập nhật/xóa phụ trợ và nhánh ngoại lệ hiếm gặp trong `main.py` (118 dòng):** Gồm một số nhánh `PATCH`/`DELETE` cập nhật từng trường riêng lẻ (đổi trạng thái lịch hẹn, xóa mẫu bệnh án, nhánh `ALTER TABLE` tự động khi chạy trên PostgreSQL cũ) và các nhánh fallback tương thích chuỗi mật khẩu cũ.
2. **Nhánh dự phòng trong `auth.py` (5 dòng):** Nhánh `except` fallback khi gặp chuỗi mật khẩu không phải hash bcrypt và nhánh input rỗng.
3. **Ngoài phạm vi unit test Backend:** Frontend React (`src/cadiocare-frontend`) được kiểm thử thủ công qua 15 test case có ảnh chụp thật (`Test_report_v1.md`) và chưa chạy `jest` do môi trường máy nộp bài không cài Node.js; phân hệ `ai_cdss.py` là khung định hướng (Out of Scope v1.0).
