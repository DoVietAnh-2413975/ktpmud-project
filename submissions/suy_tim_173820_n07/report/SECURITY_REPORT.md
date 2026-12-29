# BÁO CÁO ĐÁNH GIÁ BẢO MẬT (SECURITY REPORT)
## HỆ THỐNG QUẢN LÝ BỆNH NHÂN SUY TIM – CARDIOCARE

**Nhóm thực hiện:** N07  
**Mã lớp:** 173820  
**Phiên bản hệ thống:** CardioCare v1.0  
**Phạm vi tài liệu:** Đánh giá bảo mật ở mức dự án học phần  
**Tài liệu liên quan:** Test Report v1

---

## 1. GIỚI THIỆU

### 1.1. Mục đích

Báo cáo này ghi nhận việc xem xét các vấn đề bảo mật cơ bản của hệ thống CardioCare. Mục tiêu là nhận diện những cơ chế bảo vệ đã được xây dựng, đánh giá một số điểm cần chú ý trong mã nguồn và đề xuất hướng cải thiện phù hợp với phạm vi của dự án học phần.

CardioCare là hệ thống web hỗ trợ quản lý thông tin bệnh nhân suy tim, theo dõi chỉ số sinh hiệu và quản lý hoạt động của các nhóm người dùng. Do hệ thống có xử lý thông tin tài khoản và dữ liệu sức khỏe mô phỏng, việc xem xét xác thực, phân quyền và lưu trữ dữ liệu là cần thiết.

### 1.2. Phạm vi đánh giá

Báo cáo tập trung vào các nội dung:

- Xác thực tài khoản và quản lý phiên đăng nhập.
- Phân quyền theo vai trò admin, bác sĩ và bệnh nhân.
- Cách xử lý mật khẩu và token.
- Kiểm soát dữ liệu đầu vào ở một số API.
- Cách lưu trữ dữ liệu ở phía trình duyệt.
- Một số cấu hình và thực hành bảo vệ thông tin trong quá trình phát triển.

Báo cáo chưa phải kết quả kiểm định bảo mật chuyên nghiệp, chưa bao gồm kiểm thử xâm nhập toàn diện, đánh giá chịu tải hoặc chứng nhận tuân thủ tiêu chuẩn an toàn thông tin y tế.

### 1.3. Cơ sở thực hiện

Việc đánh giá được xây dựng từ:

- Mã nguồn dự án Cardio Care
- Nội dung Test Report v1.
- Thông tin mô tả về công nghệ và phạm vi sử dụng được mô tả trong file README.


---

## 2. TỔNG QUAN CÁC THÀNH PHẦN LIÊN QUAN ĐẾN BẢO MẬT

### 2.1. Kiến trúc hệ thống

CardioCare được xây dựng theo mô hình ứng dụng web gồm:

| Thành phần | Công nghệ | Vai trò |
|---|---|---|
| Frontend | React, Tailwind CSS | Hiển thị giao diện và tiếp nhận thao tác người dùng |
| Backend | FastAPI | Cung cấp API và xử lý yêu cầu |
| ORM | SQLAlchemy | Hỗ trợ thao tác với cơ sở dữ liệu |
| Cơ sở dữ liệu | PostgreSQL | Lưu trữ thông tin tài khoản và dữ liệu hệ thống |
| Xác thực | JWT | Tạo token cho phiên đăng nhập |
| Băm mật khẩu | bcrypt | Băm mật khẩu trước khi lưu trữ |

### 2.2. Các nhóm dữ liệu cần được bảo vệ

Trong phạm vi hệ thống, các nhóm dữ liệu cần được quan tâm gồm:

- Thông tin định danh và thông tin tài khoản người dùng.
- Thông tin phân loại vai trò và trạng thái tài khoản.
- Hồ sơ bệnh nhân và chỉ số sinh hiệu.
- Lịch hẹn, cảnh báo và thông tin theo dõi.
- Thông tin xác thực và dữ liệu phục vụ phiên đăng nhập.

Dữ liệu sử dụng trong quá trình trình diễn và kiểm thử là dữ liệu giả lập, không sử dụng hồ sơ bệnh án hoặc thông tin cá nhân thật.

---

## 3. CÁC CƠ CHẾ BẢO MẬT ĐƯỢC GHI NHẬN

### 3.1. Xác thực người dùng

Backend có API đăng nhập, thực hiện tìm kiếm tài khoản, kiểm tra trạng thái hoạt động và xác minh mật khẩu. Khi thông tin đăng nhập hợp lệ, hệ thống tạo JWT chứa thông tin định danh người dùng và vai trò.

Ở phía frontend, thông tin phiên đăng nhập được sử dụng để xác định giao diện tương ứng với vai trò người dùng. Khi đăng xuất, một số thông tin phiên được xóa khỏi bộ nhớ lưu trữ của trình duyệt.

### 3.2. Băm mật khẩu

Mã nguồn backend sử dụng thư viện bcrypt để tạo giá trị băm mật khẩu trước khi lưu vào trường dữ liệu dành cho mật khẩu. Đây là cách tiếp cận phù hợp hơn so với lưu mật khẩu trực tiếp dưới dạng văn bản thông thường.

Tuy nhiên, việc sử dụng bcrypt trong một hàm xử lý chưa đủ để kết luận toàn bộ luồng tài khoản đều được bảo vệ nhất quán. Cần rà soát các luồng đăng ký, quản lý tài khoản và dữ liệu lưu phía trình duyệt để bảo đảm không phát sinh cách lưu trữ khác.

### 3.3. Token đăng nhập

Hệ thống có cơ chế tạo JWT và thiết lập thời hạn cho token. Token được sử dụng ở frontend để duy trì trạng thái đăng nhập.

Qua xem xét mã nguồn backend , nhóm chức năng tạo token đã xuất hiện, nhưng chưa bổ sung cơ chế xác minh token được áp dụng đồng nhất cho các API nghiệp vụ được xem xét. Vì vậy, việc tạo JWT chưa đủ là bằng chứng rằng mọi API đã được bảo vệ bằng xác thực.

### 3.4. Kiểm tra dữ liệu đầu vào

Một số schema của backend sử dụng Pydantic để khai báo kiểu dữ liệu và giới hạn giá trị, ví dụ như các trường chỉ số sinh hiệu có ràng buộc về khoảng giá trị. Cách làm này hỗ trợ phát hiện dữ liệu không đúng định dạng hoặc nằm ngoài giới hạn đã khai báo.

---

## 4. ĐÁNH GIÁ CÁC KHÍA CẠNH BẢO MẬT

### 4.1. Đánh giá xác thực

| Nội dung | Nhận xét từ mã nguồn | Đánh giá |
|---|---|---|
| Kiểm tra tài khoản khi đăng nhập | Có kiểm tra tài khoản và trạng thái hoạt động | Đã có cơ chế cơ bản |
| Xác minh mật khẩu | Có sử dụng hàm kiểm tra mật khẩu với bcrypt | Đã có cơ chế cơ bản; cần rà soát tính nhất quán |
| Tạo token | Có tạo JWT với thời hạn | Đã có cơ chế tạo token |
| Xác minh token trên API nghiệp vụ | Chưa áp dụng đồng nhất trong các API được xem xét | Cần cải thiện trong các phiên bản sau|

### 4.2. Đánh giá phân quyền

Giao diện CardioCare có phân nhánh hiển thị theo vai trò như bệnh nhân, bác sĩ và admin. Đây là cách tổ chức giao diện giúp người dùng tiếp cận các chức năng tương ứng.

Phân quyền ở giao diện không thay thế cho kiểm tra quyền tại backend. Thông qua xem xét các API nghiệp vụ trong mã nguồn, chưa có cơ chế kiểm tra vai trò người dùng được áp dụng đồng nhất trước khi xử lý yêu cầu.

Do đó, mức độ phân quyền ở phía máy chủ là nội dung cần cải thiện, thay vì kết luận rằng việc ẩn hoặc hiện trang trên frontend đã bảo đảm an toàn.

### 4.3. Đánh giá lưu trữ dữ liệu phía trình duyệt

Frontend sử dụng localStorage để lưu một số thông tin phục vụ phiên đăng nhập và hoạt động của giao diện. Cách triển khai này thuận tiện cho một bản mô phỏng và trình diễn chức năng.

Tuy nhiên, các thao tác có ảnh hưởng đến dữ liệu cần được xác minh ở backend trong hệ thống triển khai thực tế.

---

## 5. PHƯƠNG PHÁP VÀ PHẠM VI KIỂM THỬ

### 5.1. Phương pháp đánh giá

Báo cáo sử dụng hai nguồn đánh giá:

1. **Xem xét tĩnh mã nguồn:** đọc các thành phần xác thực, tạo token, xử lý dữ liệu đầu vào, lưu trữ frontend và các API liên quan.
2. **Tham chiếu kiểm thử chức năng:** sử dụng Test Report v1 để xác định những chức năng đã được nhóm kiểm thử trong môi trường dự án.


### 5.2. Danh sách nội dung đánh giá bảo mật

| STT | Nội dung đánh giá | Phương pháp | Kết quả ghi nhận |
|---|---|---|---|
| 1 | Cơ chế đăng nhập | Xem xét mã nguồn | Có xử lý xác thực tài khoản và mật khẩu |
| 2 | Băm mật khẩu | Xem xét mã nguồn | Có sử dụng bcrypt |
| 3 | Tạo JWT | Xem xét mã nguồn | Có tạo token và thời hạn |
| 4 | Xác minh token trên API | Xem xét các API được cung cấp | Chưa áp dụng đồng nhất |
| 5 | Phân quyền theo vai trò | Xem xét frontend và backend | Có phân nhánh giao diện; kiểm tra quyền backend cần cải thiện |
| 6 | Kiểm tra dữ liệu đầu vào | Xem xét schema API | Có ràng buộc dữ liệu ở một số trường |
| 7 | Lưu trữ phía trình duyệt | Xem xét mã nguồn frontend | Có sử dụng localStorage; cần giới hạn dữ liệu nhạy cảm lưu tại đây |


---

## 6. HẠN CHẾ VÀ HƯỚNG CẢI THIỆN

### 6.1. Hạn chế được ghi nhận

Qua phạm vi đánh giá, hệ thống có một số hạn chế:

- Cơ chế xác thực token chưa thể hiện đồng nhất trên các API nghiệp vụ được xem xét.
- Việc phân quyền chủ yếu thể hiện rõ ở luồng giao diện; kiểm tra quyền ở backend cần hoàn thiện.
- Một số dữ liệu nghiệp vụ được lưu ở phía trình duyệt, phù hợp với mục đích mô phỏng nhưng chưa phù hợp để làm cơ chế bảo vệ dữ liệu cho hệ thống triển khai thực tế.
- Chưa thực hiện kiểm thử bảo mật chuyên sâu.
### 6.2. Đề xuất cải thiện

| STT | Nội dung | Hướng cải thiện |
|---|---|---|
| 1 | Xác thực API | Bổ sung cơ chế xác minh JWT ở backend cho các API cần bảo vệ |
| 2 | Phân quyền | Kiểm tra vai trò và quyền sở hữu dữ liệu trước khi xử lý yêu cầu |
| 3 | Mật khẩu | Duy trì cơ chế băm mật khẩu nhất quán trong mọi luồng tài khoản |
| 4 | Lưu trữ frontend | Hạn chế lưu dữ liệu nhạy cảm ở trình duyệt |
| 5 | Cấu hình | Tách thông tin cấu hình nhạy cảm khỏi mã nguồn |
| 6 | Dữ liệu đầu vào | Bổ sung kiểm tra dữ liệu ở backend cho các API nghiệp vụ |
| 7 | Kiểm thử | Xây dựng thêm test case bảo mật và kiểm thử tự động |
---

## 7. KẾT LUẬN

Báo cáo đã xem xét một số cơ chế bảo mật cơ bản của CardioCare dựa trên mã nguồn và tài liệu kiểm thử chức năng hiện có. Hệ thống đã có những thành phần nền tảng như xử lý đăng nhập, tạo JWT, sử dụng bcrypt và kiểm tra một số dữ liệu đầu vào.

Bên cạnh đó, việc xác minh token và kiểm tra quyền ở backend, quản lý dữ liệu phía trình duyệt vẫn là những nội dung cần tiếp tục cải thiện. Các nhận xét về bảo mật được được thực hiện ở mức xem xét mã nguồn và tài liệu hiện có.

Nhìn chung, quá trình đánh giá đã giúp nhóm nhận thức rõ hơn vai trò của bảo mật trong quy trình phát triển phần mềm, đồng thời xác định được những nội dung cần ưu tiên nếu tiếp tục phát triển CardioCare ở những phiên bản tiếp theo.

---

## 8. BẢNG KIỂM BẢO MẬT OWASP TOP 10 RÚT GỌN

| Mã OWASP | Hạng mục kiểm tra | Trạng thái | Minh chứng trong mã nguồn | Rủi ro còn lại & Hướng xử lý |
| :--- | :--- | :---: | :--- | :--- |
| **A01** | Broken Access Control (Kiểm soát truy cập & RBAC) | **Đạt (cốt lõi)** | `require_roles()` trong `auth.py`; gắn trên `/api/admin/users`, `/api/admin/users/approve`, `/alerts/{id}/acknowledge`, `/etl/normalize`; kiểm thử 4 test RBAC (`401`/`403`/`200`). | Cần mở rộng kiểm tra quyền sở hữu dữ liệu (*object-level*) cho các API đồng bộ `/api/patients` khi chạy thật. |
| **A02** | Cryptographic Failures (Mã hóa mật khẩu & dữ liệu) | **Đạt** | Mật khẩu băm bằng `bcrypt` có salt ngẫu nhiên (`auth.py:14-35`); 100% dữ liệu giả lập (*Zero PII/PHI*). | Khi triển khai sản xuất cần bắt buộc HTTPS và truyền `SECRET_KEY` qua biến môi trường. |
| **A03** | Injection (SQL Injection & kiểm định đầu vào) | **Đạt** | Toàn bộ truy vấn dùng SQLAlchemy ORM có tham số hóa (`models.py`, `main.py`); đầu vào kiểm định bằng Pydantic (`VitalSignCreate`, `EmailStr`). | Tránh dùng `text()` thuần ở nhánh migration khi mở rộng schema về sau. |
| **A04** | Insecure Design (Thiết kế an toàn) | **Đạt (v1.0)** | Tách cảnh báo luật tĩnh khỏi AI-CDSS; tuyệt đối không tự động ra y lệnh; tách dữ liệu giả lập Zero PII. | Bổ sung quy trình phê duyệt từng mục trước khi công bố kết quả theo góp ý bác sĩ. |
| **A05** | Security Misconfiguration (Cấu hình bảo mật) | **Một phần** | Đã chuẩn hóa định dạng lỗi JSON không lộ stack trace (`main.py`); nhưng `CORS` đang mở `allow_origins=["*"]` và `LocalStorage` còn lưu sinh hiệu cục bộ. | Giới hạn `allow_origins` đúng tên miền Vercel và chuyển toàn bộ sinh hiệu sang PostgreSQL. |
| **A07** | Identification & Authentication Failures | **Đạt** | JWT HS256 có hạn `exp`; từ chối tài khoản bị khóa/chờ duyệt (`403`) và sai mật khẩu (`401`); có test tự động khóa sau 5 lần sai (`test_kpis.py`). | Bổ sung cơ chế Refresh Token và giới hạn tần suất gọi (*rate limiting*) cho `/api/auth/login`. |
| **A09** | Security Logging & Monitoring | **Một phần** | Có endpoint `/health` và ghi nhận log khởi tạo DB/sự kiện cảnh báo. | Bổ sung Audit Log lưu tập trung vào CSDL cho mọi thao tác nhạy cảm của Admin/Bác sĩ. |

---

## 9. BẢNG MA TRẬN PHÂN QUYỀN (VAI TRÒ × CHỨC NĂNG)

| Nhóm chức năng / Endpoint | Admin (`ADMIN`) | Bác sĩ (`DOCTOR`) | Bệnh nhân (`PATIENT`) | Chưa đăng nhập |
| :--- | :---: | :---: | :---: | :---: |
| Kiểm tra trạng thái (`GET /`, `GET /health`) | Cho phép (`200`) | Cho phép (`200`) | Cho phép (`200`) | Cho phép (`200`) |
| Đăng ký / Đăng nhập (`/api/auth/register`, `/login`) | Cho phép | Cho phép | Cho phép | Cho phép |
| Quản lý & phê duyệt tài khoản (`GET /api/admin/users`, `POST /api/admin/users/approve`) | **Cho phép (`200`)** | **Từ chối (`403`)** | **Từ chối (`403`)** | **Từ chối (`401`)** |
| Ghi nhận chỉ số sinh hiệu (`POST /vitals`) | Cho phép (`201`) | Cho phép (`201`) | **Cho phép (`201`)** | **Từ chối (`401`)** |
| Xác nhận xử lý cảnh báo (`PUT /alerts/{id}/acknowledge`) | Cho phép (`200`) | **Cho phép (`200`)** | **Từ chối (`403`)** | **Từ chối (`401`)** |
| Chuẩn hóa dữ liệu ETL (`POST /etl/normalize`) | Cho phép (`200`) | **Cho phép (`200`)** | **Từ chối (`403`)** | **Từ chối (`401`)** |
| Đồng bộ hồ sơ, lịch hẹn, mẫu bệnh án (`/api/patients`, `/appointments`, `/medical-templates`) | Quản trị toàn hệ thống | Quản lý BN phụ trách | Xem/đặt lịch cá nhân | Hạn chế (chỉ thử nghiệm) |

---

## 10. MINH CHỨNG KIỂM TRA PHÂN QUYỀN RBAC Ở PHÍA MÁY CHỦ

Cơ chế kiểm tra JWT & vai trò phía máy chủ (`auth.py`: `decode_access_token`, `get_current_user`, `require_roles`) được kiểm chứng trực tiếp bằng bộ kiểm thử tự động `src/cadiocare-backend/test_core_rbac.py` (chạy ngày 29/12/2026):

```text
test_core_rbac.py::test_rbac_unauthenticated_rejected_401 PASSED                 [ 60%]
test_core_rbac.py::test_rbac_patient_forbidden_403 PASSED                        [ 66%]
test_core_rbac.py::test_rbac_doctor_forbidden_on_admin_allowed_on_clinical PASSED [ 73%]
test_core_rbac.py::test_rbac_admin_allowed_200 PASSED                            [ 80%]
```

* **Không có Bearer Token** gọi `/api/admin/users`, `/alerts/ALT-901/acknowledge`, `/etl/normalize`, `/vitals` → Máy chủ trả **`401 Unauthorized`**.
* **Token vai trò `PATIENT`** gọi API của `ADMIN` hoặc `DOCTOR` → Máy chủ trả **`403 Forbidden`** theo định dạng lỗi thống nhất.
* **Token vai trò `DOCTOR`** gọi `/api/admin/users` → **`403 Forbidden`**; gọi `/alerts/ALT-901/acknowledge` → **`200 OK`**.
* **Token vai trò `ADMIN`** gọi `/api/admin/users` và `/api/admin/users/approve` → **`200 OK`**.

---

**Nhóm thực hiện:** N07  
**Dự án:** CardioCare – Hệ thống quản lý bệnh nhân suy tim  
**Tài liệu:** Security Report
