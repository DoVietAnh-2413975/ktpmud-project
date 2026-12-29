# 03B. ARCHITECTURE DECISION RECORDS (ADR) — CARDIOCARE

Tài liệu này ghi nhận **4 quyết định kiến trúc trọng yếu (ADR-01 đến ADR-04)** của hệ thống quản lý bệnh nhân suy tim **CardioCare** (Nhóm N07 — Lớp 173820), bổ sung trực tiếp cho các sơ đồ kiến trúc C4 (C1–C4) tại `03_C4_UML.md` và Chương 3 báo cáo chính.

---

## ADR-01: Chọn kiến trúc tách lớp React/TypeScript (Frontend) + FastAPI (Backend)
* **Trạng thái:** Đã phê duyệt & triển khai (CardioCare v1.0)
* **Bối cảnh:** Hệ thống cần phục vụ đồng thời 3 vai trò (Bệnh nhân, Bác sĩ, Quản trị viên) trên trình duyệt web, hỗ trợ biểu đồ sinh hiệu thời gian thực, kiểm định dữ liệu đầu vào chặt chẽ và sẵn sàng mở rộng tích hợp các mô hình học máy AI viết bằng Python ở giai đoạn sau.
* **Các phương án đã cân nhắc:**
  1. **Monolithic Server-Side Rendering (Django Templates / Flask Jinja2):** Triển khai nhanh nhưng giao diện dashboard tương tác kém mượt, khó tách nhóm làm song song FE/BE.
  2. **React + TypeScript (Frontend) kết hợp Node.js/Express (Backend):** Đồng nhất ngôn ngữ JavaScript nhưng bất lợi khi tích hợp hệ sinh thái Python/ML cho phân hệ AI-CDSS.
  3. **React + TypeScript + Tailwind CSS (Frontend) kết hợp Python FastAPI (Backend):** Tách biệt giao diện và API, tự động sinh OpenAPI, kiểm định dữ liệu bằng Pydantic và tương thích trực tiếp với hệ sinh thái AI Python.
* **Quyết định:** Chọn **Phương án 3** (React/TypeScript + FastAPI).
* **Hệ quả:**
  * *Tích cực:* Dễ chia việc song song giữa các thành viên; tự động có tài liệu OpenAPI (`/docs`, `/openapi.json`); sẵn sàng kết nối module `ai_cdss.py` bằng Python.
  * *Đánh đổi:* Phải quản lý cấu hình CORS, đồng bộ schema giữa FE và BE, và triển khai 2 dịch vụ riêng (Vercel + Render/Local).

---

## ADR-02: Kết hợp PostgreSQL 17 (tập trung) với `LocalStorage` (cục bộ) ở phiên bản thử nghiệm v1.0
* **Trạng thái:** Đã triển khai ở v1.0 (đang từng bước chuyển sang đồng bộ PostgreSQL toàn phần)
* **Bối cảnh:** Trong thời hạn đồ án môn học, nhóm cần vừa bảo đảm xác thực tài khoản và đồng bộ dữ liệu chính trên CSDL quan hệ (PostgreSQL 17), vừa cho phép demo/khảo sát nhanh luồng tương tác giao diện khi backend gặp độ trễ khởi động lạnh (*cold start*).
* **Các phương án đã cân nhắc:**
  1. **Thuần `LocalStorage` (không Backend DB):** Rất nhanh để dựng prototype nhưng không đáp ứng yêu cầu quản lý tài khoản đa vai trò, bảo mật mật khẩu và lưu trữ tập trung.
  2. **Thuần PostgreSQL 17 cho toàn bộ mọi thực thể ngay từ đầu:** Chặt chẽ nhưng thời gian phát triển dài hơn và dễ gián đoạn demo khi dịch vụ cloud miễn phí ngủ đông.
  3. **Mô hình lai (Hybrid):** Lưu `users`, `patients`, `appointments`, `medical_templates` qua PostgreSQL 17 (SQLAlchemy ORM) và dùng `cadiocareStorage.ts` (`LocalStorage`) làm lớp đệm/mô phỏng cho sinh hiệu ngoại trú và cảnh báo nhanh.
* **Quyết định:** Chọn **Phương án 3** cho bản v1.0 và bổ sung các API đồng bộ `/api/patients`, `/api/appointments`, `/api/medical-templates` sau đợt khảo sát người dùng.
* **Hệ quả:**
  * *Tích cực:* Hoàn thành đầy đủ 3 luồng vai trò đúng tiến độ, dễ demo ổn định.
  * *Đánh đổi:* 5/15 bệnh nhân khảo sát gặp hiện tượng mất dữ liệu nhập cục bộ khi đổi thiết bị/trình duyệt; nhóm đã ghi nhận rõ ở Mục *Giới hạn & lỗi đã biết* và bổ sung API đồng bộ DB tập trung.

---

## ADR-03: Xác thực bằng `bcrypt` + `JWT (HS256)` và kiểm soát phân quyền RBAC ở phía máy chủ
* **Trạng thái:** Đã phê duyệt & nâng cấp kiểm tra RBAC phía máy chủ
* **Bối cảnh:** Hệ thống quản lý thông tin sức khỏe cần phân tách rõ quyền thao tác giữa `ADMIN`, `DOCTOR` và `PATIENT`, không lưu mật khẩu dạng bản rõ và chặn truy cập trái phép khi người dùng gọi thẳng API.
* **Các phương án đã cân nhắc:**
  1. **Session Cookie lưu phía máy chủ:** Khó mở rộng khi Frontend (Vercel) và Backend (Render) nằm trên hai tên miền khác nhau (cross-origin).
  2. **OAuth2 / OIDC bên thứ ba (Google/Keycloak):** Tốn chi phí hạ tầng và phức tạp hơn phạm vi đồ án với người bệnh cao tuổi.
  3. **JWT Bearer Token (HS256) kết hợp băm mật khẩu `bcrypt` và dependency kiểm tra vai trò `require_roles(...)` trên FastAPI.**
* **Quyết định:** Chọn **Phương án 3**.
* **Hệ quả:**
  * *Tích cực:* Phi trạng thái (*stateless*), hoạt động mượt giữa Vercel và Backend API; mật khẩu băm `bcrypt` an toàn; Backend chủ động trả `401 Unauthorized` (thiếu/sai token) và `403 Forbidden` (sai vai trò).
  * *Đánh đổi:* Cần bảo vệ chặt `SECRET_KEY` qua biến môi trường khi triển khai sản xuất và bổ sung cơ chế thu hồi token (refresh/blacklist) ở giai đoạn sau.

---

## ADR-04: Tách rời cơ chế cảnh báo luật tĩnh (*Rule-based*) khỏi phân hệ lõi AI-CDSS ở bản v1.0
* **Trạng thái:** Đã phê duyệt (Out of Scope cho AI-CDSS thực tế ở v1.0)
* **Bối cảnh:** Kiến trúc mục tiêu của CardioCare bao gồm chuỗi 4 mô hình AI-CDSS (*Diagnosis, Lab/Test, Treatment, MedSafety*), tuy nhiên nhóm chưa có tập dữ liệu lâm sàng thật được hội đồng y đức phê duyệt để huấn luyện và kiểm định an toàn.
* **Các phương án đã cân nhắc:**
  1. **Huấn luyện mô hình AI trên tập dữ liệu giả lập tự sinh rồi đưa vào cảnh báo chính:** Nguy cơ tạo kết quả thiếu tin cậy về mặt y khoa (*overfitting* trên dữ liệu giả).
  2. **Tạm bỏ hoàn toàn chức năng cảnh báo:** Mất đi giá trị cốt lõi hỗ trợ theo dõi bệnh nhân suy tim tại nhà.
  3. **Dùng bộ luật ngưỡng tham chiếu tĩnh (*Rule-based*, ví dụ huyết áp tâm thu $\ge 160$ mmHg sinh `YELLOW_BP_HIGH`) kết hợp chuẩn hóa 211 biến ETL làm cầu nối sẵn sàng cho tầng AI-CDSS.**
* **Quyết định:** Chọn **Phương án 3**.
* **Hệ quả:**
  * *Tích cực:* Cảnh báo minh bạch, kiểm chứng được 100% qua test tự động (`POST /vitals`), tuân thủ nghiêm nguyên tắc an toàn lâm sàng và *Zero PII/PHI*.
  * *Đánh đổi:* Chưa có khả năng suy luận dự báo đa biến bằng học máy ở bản v1.0; sẽ thay thế/bổ trợ tầng này khi có dữ liệu lâm sàng hợp chuẩn.
