# CHUẨN TÀI LIỆU TIÊN TIẾN ĐÍNH KÈM — HỒ SƠ & MỤC LỤC MINH CHỨNG (NHÓM N07)

* **Đề tài:** Hệ thống Quản lý Bệnh nhân Suy tim tại Bệnh viện Hữu Nghị (**CardioCare v1.0**)
* **Nhóm thực hiện:** Nhóm N07 — Lớp 173820 (Học phần ET3260 – Kỹ thuật phần mềm ứng dụng)
* **Thành viên:** Trần Minh Quân (202413615) · Vũ Ngọc Quang (202413584) · Đỗ Việt Anh (202413019)
* **Sản phẩm demo:** https://cadiocare-75pg.vercel.app/
* **Pull Request nộp bài:** [PR #98 (`submit/suy_tim-173820_n07-v3`)](https://github.com/fossbk-spec/ktpmud-project/pull/98)
* **Ngày tổng hợp:** 29/12/2026

> Tài liệu này tổng hợp đầy đủ nội dung 9 hạng mục nâng cao đồng bộ với bản PDF minh chứng, kèm toàn bộ **liên kết tương đối** trỏ trực tiếp tới tệp mã nguồn, tài liệu kỹ thuật và ảnh chụp màn hình trên PR #98.

---

## MỤC 1. KIẾN TRÚC C4 VÀ CÁC QUYẾT ĐỊNH KIẾN TRÚC (ADR)

### 1.1. Kiến trúc hệ thống theo mô hình C4 (Mức C1 đến C4)
Hệ thống CardioCare được mô hình hóa theo 4 mức C4 (System Context – Container – Component – Code):

* **Tài liệu mô tả đầy đủ C4 & UML:** [`03_C4_UML.md`](Technical_document/03_C4_UML.md)
* **Hình ảnh sơ đồ C4 đính kèm:**
  * Mức C1 (System Context): [`C1.png`](Technical_document/images/C1.png)
  * Mức C2 (Container): [`C2.png`](Technical_document/images/C2.png)
  * Mức C3 (Component): [`C3.png`](Technical_document/images/C3.png)
  * Mức C4 (Code): [`C4.png`](Technical_document/images/C4.png)

| C3 – Sơ đồ thành phần (Component) | C4 – Sơ đồ mã nguồn (Code) |
| :---: | :---: |
| ![C3 Component](Technical_document/images/C3.png) | ![C4 Code](Technical_document/images/C4.png) |

### 1.2. Bốn bản ghi quyết định kiến trúc (ADR-01 đến ADR-04)
* **Tài liệu ADR chi tiết:** [`03b_ADR.md`](Technical_document/03b_ADR.md)

| Mã ADR | Quyết định kiến trúc | Phương án đã cân nhắc | Hệ quả chính |
| :--- | :--- | :--- | :--- |
| **ADR-01** | Tách lớp React/TypeScript (FE) + Python FastAPI (BE) | Monolithic SSR; React + Node.js/Express | Dễ làm song song, tự động sinh OpenAPI, sẵn sàng nối AI Python; cần quản lý CORS & 2 dịch vụ. |
| **ADR-02** | Lưu trữ lai PostgreSQL 17 + `LocalStorage` ở v1.0 | Thuần `LocalStorage`; Thuần PostgreSQL toàn phần | Hoàn thành đủ 3 vai trò đúng hạn; phát sinh mất dữ liệu cục bộ khi đổi máy → đã bổ sung API đồng bộ DB. |
| **ADR-03** | Xác thực `bcrypt` + JWT (HS256) & RBAC phía máy chủ | Session Cookie; OAuth2/Keycloak bên thứ ba | Phi trạng thái, tương thích đa tên miền, chặn `401`/`403` phía BE; cần bảo vệ khóa qua biến môi trường khi chạy thật. |
| **ADR-04** | Tách cảnh báo luật tĩnh (*Rule-based*) khỏi AI-CDSS ở v1.0 | Huấn luyện AI trên dữ liệu giả; Bỏ cảnh báo | Minh bạch, kiểm chứng 100%, tuân thủ Zero PII/PHI; AI-CDSS để ở giai đoạn v2 (*Out of Scope*). |

---

## MỤC 2. BẢNG TRUY VẾT ĐẦY ĐỦ (YÊU CẦU → THIẾT KẾ/API → KIỂM THỬ → TRẠNG THÁI)

* **Tài liệu gốc minh chứng:**
  * Product Backlog (`PB-01..10`, ưu tiên) & 10 Tiêu chí chấp nhận (`AC-01..10`): [`01_project-charter_back-log_acceptance.md`](Technical_document/01_project-charter_back-log_acceptance.md)
  * Đặc tả SRS & Ma trận truy vết đầy đủ (Mục 7): [`02_SRS_RTM.md`](Technical_document/02_SRS_RTM.md)
  * Kiểm thử thủ công 15/15 Pass: [`Test_report_v1.md`](Test_report_v1.md) | Kiểm thử tự động 15/15 Pass: [`test_core_rbac.py`](../src/cadiocare-backend/test_core_rbac.py)

| Mã YC / Backlog | Ưu tiên | Tiêu chí chấp nhận (AC) | Màn hình / API | Minh chứng kiểm thử | Trạng thái thật |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **FR-01 / PB-01** Đăng nhập | High | **AC-01:** Tài khoản hợp lệ trả JWT `200`, đúng vai trò | `Login.tsx`; `POST /api/auth/login` | `TC_LOGIN_01`; `test_register_and_login_flow` | **Đã xong** |
| **FR-02 / PB-02** Kiểm tra đăng nhập & quên MK | High | **AC-01, AC-02:** Sai MK `401`; khóa/chờ duyệt `403` | `Login.tsx`, `Register.tsx`; `/api/auth/*` | `TC_LOGIN_02–04`; `test_login_blocked_*` | **Đã xong** |
| **FR-03 / PB-01** Quản lý phiên JWT | High | **AC-01:** Hết hạn/giả mạo token trả `401` | [`auth.py`](../src/cadiocare-backend/auth.py) | `test_jwt_create_and_decode_*` | **Đã xong** |
| **FR-04 / PB-10** Phân quyền RBAC | High | **AC-08:** Sai vai trò trả `403`, đúng vai trò `200` | `require_roles` ([`auth.py`](../src/cadiocare-backend/auth.py)) | `TC_ADMIN_01`; 4 test `test_rbac_*` | **Đã xong** (API chính) |
| **FR-05 / PB-04** DS tài khoản (Admin) | High | **AC-03:** Xem & lọc tài khoản từ CSDL | `GET /api/admin/users` | `TC_ADMIN_01`; `test_rbac_admin_allowed_200` | **Đã xong** |
| **FR-06 / PB-05** Đổi MK, duyệt, khóa/mở | High | **AC-04:** Cập nhật MK/trạng thái có hiệu lực ngay | `POST /api/admin/users/approve` | `TC_ADMIN_02–04`; `test_rbac_admin_allowed_200` | **Đã xong** |
| **FR-07 / PB-06** Nhập sinh hiệu (BN) | High | **AC-05:** Hợp lệ `201`; HA $\ge 160$ sinh `YELLOW_BP_HIGH` | `POST /vitals` | `TC_VITAL_01`; `test_vitals_*` | **Đã xong** |
| **FR-08 / PB-06** Kiểm tra đầu vào sinh hiệu | High | **AC-05:** Bỏ trống/sai ngưỡng trả `422` chuẩn | Pydantic `VitalSignCreate` | `TC_VITAL_02`; `test_vitals_*` | **Đã xong** |
| **FR-09 / PB-07** Lưu & đồng bộ dữ liệu | High | **AC-05:** Đồng bộ hồ sơ, lịch hẹn, mẫu BA qua DB | `/api/patients`, `/appointments`, `/medical-templates` | `TC_VITAL_03`; `test_patient_appointment_template_sync_apis` | **Làm một phần** (sinh hiệu còn lưu cục bộ) |
| **FR-10 / PB-08** Theo dõi & xử lý cảnh báo | High | **AC-06:** Xác nhận cảnh báo → `ACKNOWLEDGED` | `PUT /alerts/{id}/acknowledge` | `TC_TRACK_01–03`; `test_alert_acknowledge_*` | **Đã xong** (luật tĩnh) |
| **FR-11 / PB-09** Chuẩn hóa dữ liệu ETL | Medium | **AC-07:** Chuẩn hóa 211 biến `snake_case` | `POST /etl/normalize` | `TC_DOCTOR_01`; `test_etl_pipeline_*` | **Làm một phần** (mô phỏng ETL) |
| **FR-12** AI-CDSS (4 mô hình) | Low (v2) | Huấn luyện & kiểm định trên dữ liệu lâm sàng thật | Kiến trúc mục tiêu | Chưa kiểm thử | **Chưa xong** (Out of scope v1.0) |
| **FR-13** Tích hợp HIS/LIS/PACS (HL7/FHIR) | Low (v2) | Đồng bộ hai chiều hạ tầng bệnh viện thật | Kiến trúc mục tiêu | Chưa kiểm thử | **Chưa xong** (Out of scope v1.0) |

---

## MỤC 3. SƠ ĐỒ ERD VÀ ĐẶC TẢ API (OPENAPI 3.1 & ĐỊNH DẠNG LỖI THỐNG NHẤT)

* **Sơ đồ ERD & Từ điển dữ liệu (khớp 4 bảng ORM `users`, `patients`, `appointments`, `medical_templates`):**
  * Tài liệu ERD & Schema: [`04_ERD.md`](Technical_document/04_ERD.md)
  * Mã nguồn ORM khớp trực tiếp CSDL: [`models.py`](../src/cadiocare-backend/models.py) · [`database.py`](../src/cadiocare-backend/database.py)
* **Đặc tả API & Định dạng lỗi thống nhất:**
  * Đặc tả API & Định dạng lỗi JSON chuẩn (`status` + `error.{code, message, path}`): [`05_API.md`](Technical_document/05_API.md) (Mục 5.6–5.7)
  * Tệp đặc tả chuẩn **OpenAPI 3.1.0 (17 paths)** xuất trực tiếp từ FastAPI: [`openapi.json`](Technical_document/openapi.json)
  * Mã nguồn API & bộ xử lý lỗi tập trung: [`main.py`](../src/cadiocare-backend/main.py)

---

## MỤC 4. KIỂM THỬ TỰ ĐỘNG VÀ BÁO CÁO ĐỘ PHỦ MÃ (COVERAGE)

* **Lệnh chạy bằng một lệnh duy nhất (tại `src/cadiocare-backend`):**
  ```bash
  pytest -v --cov=auth --cov=main --cov=models --cov-report=term-missing test_core_rbac.py test_kpis.py
  ```
* **Tệp kiểm thử & báo cáo đầy đủ:**
  * Mã nguồn kiểm thử tự động: [`test_core_rbac.py`](../src/cadiocare-backend/test_core_rbac.py) · [`test_kpis.py`](../src/cadiocare-backend/test_kpis.py)
  * Báo cáo kết quả chạy thật & giải thích 22% phần chưa phủ: [`COVERAGE_REPORT.md`](COVERAGE_REPORT.md)
* **Tóm tắt kết quả chạy thật (29/12/2026):** **15/15 PASSED** trong ~4,49s; độ phủ phần lõi **78%** (`models.py`: **100%**, `auth.py`: **94%**, `main.py`: **72%**).

![Kết quả chạy thật pytest và Coverage phần lõi](screenshots/pytest-coverage-terminal.png)

---

## MỤC 5. BẢO MẬT OWASP VÀ PHÂN QUYỀN RBAC PHÍA MÁY CHỦ

* **Tài liệu & mã nguồn minh chứng:**
  * Bảng kiểm OWASP Top 10 rút gọn (7 mục), Ma trận phân quyền `Vai trò × Chức năng` & kết quả kiểm chứng RBAC: [`SECURITY_REPORT.md`](SECURITY_REPORT.md) (Mục 8–10)
  * Triển khai kiểm tra JWT & `require_roles` phía máy chủ: [`auth.py`](../src/cadiocare-backend/auth.py) · [`main.py`](../src/cadiocare-backend/main.py)
  * 4 kịch bản kiểm thử tự động RBAC (`401` / `403` / `200`): [`test_core_rbac.py`](../src/cadiocare-backend/test_core_rbac.py)

![Kết quả chạy thật kiểm tra RBAC phía máy chủ 401/403/200](screenshots/rbac-server-terminal.png)

---

## MỤC 6. CI/CD VÀ VẬN HÀNH (KHAI BÁO TRẠNG THÁI THỰC TẾ)

* **Trạng thái:** **Chưa triển khai (Không tích trong Checklist Mục 9).**
* **Giải thích:** Nhóm phát triển mã nguồn cục bộ tập trung trên một thiết bị nên không thiết lập quy trình CI/CD chạy kiểm thử tự động khi push/PR cũng như giám sát vận hành liên tục.
* **Ghi nhận hiện có:** Backend có sẵn endpoint kiểm tra trạng thái hoạt động `GET /` và `GET /health` trong [`main.py`](../src/cadiocare-backend/main.py), đã kiểm chứng trả về `HTTP 200 OK` tại `test_health_check_endpoints` ([`test_core_rbac.py`](../src/cadiocare-backend/test_core_rbac.py)).

---

## MỤC 7. KHẢO SÁT NGƯỜI DÙNG THẬT VÀ THAY ĐỔI SẢN PHẨM

* **Tài liệu minh chứng chi tiết:** [`07_Bao-cao-danh-gia.md`](Technical_document/07_Bao-cao-danh-gia.md) (Mục 7.2) và Chương 5 báo cáo chính.
* **Thiết kế & Kết quả:** Thực hiện từ `14/11/2026` đến `18/12/2026` qua Google Forms ẩn danh ([Form bác sĩ](https://me-l.co/06mclbge) · [Form bệnh nhân](https://me-l.co/x1ctqo0q)), cỡ mẫu thật **$N = 26$** ($n = 15$ bệnh nhân, $n = 11$ bác sĩ); tỷ lệ hài lòng chung đạt **88,5%** (bác sĩ **100%**), 81,8% bác sĩ giảm thời gian khám/ghi chép; hạn chế chính là 33,3% bệnh nhân gặp mất dữ liệu cục bộ khi đổi máy và ~20% còn lo ngại bảo mật.
* **2 thay đổi sản phẩm thực tế từ khảo sát:**
  1. Bổ sung 3 bảng CSDL và API đồng bộ tập trung `/api/patients`, `/api/appointments`, `/api/medical-templates` ([`models.py`](../src/cadiocare-backend/models.py), [`main.py`](../src/cadiocare-backend/main.py)).
  2. Bổ sung kiểm tra phân quyền RBAC phía máy chủ trả `401`/`403` ([`auth.py`](../src/cadiocare-backend/auth.py), [`main.py`](../src/cadiocare-backend/main.py)).

---

## MỤC 8. ĐỐI CHIẾU KHAI BÁO AI VÀ ĐÁNH GIÁ CHẤT LƯỢNG ĐẦU RA AI

* **Tài liệu minh chứng:**
  * Khai báo sử dụng AI: [`AI_USAGE.md`](../AI_USAGE.md) (commit `47ecf24`)
  * Bảng đối chiếu lịch sử commit PR #98 (`a8dcefd..47ecf24`) và thống kê đánh giá đầu ra AI kèm 4 ví dụ lỗi nhóm đã tự sửa (8/12 đạt sau chỉnh nhẹ = 66,7%; 4/12 phát hiện lỗi kỹ thuật buộc tự sửa = 33,3%): [`AI_EVALUATION_REPORT.md`](AI_EVALUATION_REPORT.md) (Mục 8)

---

## MỤC 9. CHECKLIST TỔNG HỢP CÁC HẠNG MỤC NÂNG CAO

| STT | Hạng mục nâng cao | Vị trí tệp minh chứng trên PR #98 | Thực hiện |
| :-: | :--- | :--- | :---: |
| **1** | **Kiến trúc C4 & ADR** | [`03_C4_UML.md`](Technical_document/03_C4_UML.md) · [`03b_ADR.md`](Technical_document/03b_ADR.md) · [`C1–C4`](Technical_document/images/C3.png) | **`[x] Có`** |
| **2** | **Bảng truy vết đầy đủ** | [`01_project-charter_back-log_acceptance.md`](Technical_document/01_project-charter_back-log_acceptance.md) · [`02_SRS_RTM.md`](Technical_document/02_SRS_RTM.md) | **`[x] Có`** |
| **3** | **ERD & Đặc tả API** | [`04_ERD.md`](Technical_document/04_ERD.md) · [`05_API.md`](Technical_document/05_API.md) · [`openapi.json`](Technical_document/openapi.json) · [`models.py`](../src/cadiocare-backend/models.py) | **`[x] Có`** |
| **4** | **Kiểm thử tự động & Coverage** | [`test_core_rbac.py`](../src/cadiocare-backend/test_core_rbac.py) · [`test_kpis.py`](../src/cadiocare-backend/test_kpis.py) · [`COVERAGE_REPORT.md`](COVERAGE_REPORT.md) · [`pytest-coverage-terminal.png`](screenshots/pytest-coverage-terminal.png) | **`[x] Có`** |
| **5** | **Bảo mật OWASP & Phân quyền** | [`SECURITY_REPORT.md`](SECURITY_REPORT.md) · [`auth.py`](../src/cadiocare-backend/auth.py) · [`main.py`](../src/cadiocare-backend/main.py) · [`rbac-server-terminal.png`](screenshots/rbac-server-terminal.png) | **`[x] Có`** |
| **6** | **CI/CD & Vận hành** | *Ghi chú nhỏ: Nhóm phát triển mã nguồn cục bộ trên 1 thiết bị nên chưa thiết lập CI/CD hay lịch sử push/commit tự động (có sẵn `GET /health` tại [`main.py`](../src/cadiocare-backend/main.py)).* | `[ ] Có` |
| **7** | **Khảo sát người dùng thật** | [`07_Bao-cao-danh-gia.md`](Technical_document/07_Bao-cao-danh-gia.md) · [Form BS](https://me-l.co/06mclbge) · [Form BN](https://me-l.co/x1ctqo0q) | **`[x] Có`** |
| **8** | **Đối chiếu & Đánh giá AI** | [`AI_USAGE.md`](../AI_USAGE.md) · [`AI_EVALUATION_REPORT.md`](AI_EVALUATION_REPORT.md) | **`[x] Có`** |
| **9** | **Mục lục minh chứng (Checklist)** | [`chuan-tai-lieu-tien-tien-dinh-kem.md`](chuan-tai-lieu-tien-tien-dinh-kem.md) · [`MUC_LUC_MINH_CHUNG.md`](MUC_LUC_MINH_CHUNG.md) | **`[x] Có`** |
