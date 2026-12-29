# 07. BÁO CÁO ĐÁNH GIÁ KẾT QUẢ VÀ ĐỀ XUẤT CẢI TIẾN

## 7.1. Đánh giá kết quả hệ thống

Sau quá trình phân tích, thiết kế, xây dựng và kiểm thử, nhóm đã hoàn thiện hệ thống CardioCare – nền tảng web hỗ trợ quản lý bệnh nhân suy tim.

### 7.1.1. Kết quả đạt được

Hệ thống đã xây dựng được các chức năng chính phục vụ ba nhóm người dùng gồm Admin, Doctor và Patient.

Các kết quả nổi bật:

- **Quản lý tài khoản:** Hỗ trợ đăng nhập và phân chia giao diện, chức năng theo vai trò người dùng.
- **Quản lý thông tin bệnh nhân:** Hỗ trợ lưu trữ và hiển thị thông tin liên quan đến bệnh nhân.
- **Theo dõi sức khỏe:** Hỗ trợ ghi nhận và theo dõi các chỉ số sức khỏe theo những chức năng đã triển khai.
- **Quản lý lịch khám:** Hỗ trợ các thao tác liên quan đến lịch hẹn và lịch khám.
- **Trao đổi thông tin:** Hỗ trợ thông báo và chia sẻ thông tin giữa các nhóm người dùng theo phạm vi chức năng hiện có.

### 7.1.2. Đánh giá ưu điểm

- Giao diện được xây dựng theo hướng trực quan, dễ tiếp cận.
- Hệ thống có sự phân chia chức năng theo từng vai trò người dùng.
- Các thành phần Backend, Frontend và cơ sở dữ liệu được tổ chức riêng biệt.
- Hỗ trợ tập trung một số thông tin liên quan đến quá trình quản lý và theo dõi bệnh nhân.
- Có tài liệu kiểm thử và hình ảnh minh chứng cho các chức năng đã thực hiện.

### 7.1.3. Hạn chế

Bên cạnh các kết quả đạt được, hệ thống vẫn còn một số hạn chế:

- Chưa được triển khai và đánh giá trong môi trường bệnh viện thực tế.
- Dữ liệu sử dụng trong quá trình phát triển và kiểm thử chủ yếu là dữ liệu giả lập (Synthetic Data).
- Chưa có phản hồi thực tế từ bác sĩ, bệnh nhân và nhân viên y tế.
- Một số chức năng và quy trình quản lý vẫn cần được hoàn thiện, kiểm tra thêm.
- Chưa đánh giá đầy đủ hiệu năng, khả năng mở rộng và mức độ an toàn khi vận hành trên quy mô lớn.

## 7.2. Dữ liệu khảo sát người dùng thật ($N = 26$) và thay đổi sản phẩm

### 7.2.1. Thiết kế khảo sát (Phương pháp, cỡ mẫu $N$, thời điểm đo)
* **Thời điểm đo:** Từ **14/11/2026** đến **18/12/2026** (ngay sau khi người tham gia trải nghiệm trực tiếp bản web CardioCare v1.0 trên dữ liệu giả lập).
* **Cỡ mẫu thật ($N$):** Tổng cộng **$N = 26$ phản hồi hợp lệ**, gồm **$n = 15$ bệnh nhân** (57,7%) và **$n = 11$ bác sĩ** (42,3%).
* **Phương pháp & Cách đo:** Khảo sát trực tuyến ẩn danh qua 2 biểu mẫu Google Forms riêng cho từng vai trò (Form bác sĩ: `https://me-l.co/06mclbge`; Form bệnh nhân: `https://me-l.co/x1ctqo0q`), sử dụng câu hỏi trắc nghiệm hành vi, câu hỏi mở góp ý và thang đo Likert 5 mức (tỷ lệ hài lòng tính từ mức *Hài lòng* trở lên; loại bỏ bản ghi trùng/khuyết thiếu).

### 7.2.2. Kết quả chính và hạn chế ghi nhận
| Tiêu chí đánh giá | Bệnh nhân ($n = 15$) | Bác sĩ ($n = 11$) |
| :--- | :---: | :---: |
| Đăng nhập / truy cập thuận tiện | 13/15 (86,7%) | 10/11 (90,9%) |
| Thông tin hồ sơ đầy đủ / tương đối đầy đủ | 14/15 (93,3%) | 9/11 (81,8%) |
| Giao diện dễ đọc / trình bày thuận tiện tra cứu | 15/15 (100,0%) | 10/11 (90,9%) |
| Yên tâm về bảo mật dữ liệu | 12/15 (80,0%) | 9/11 (81,8%) |
| Mức độ hài lòng (Hài lòng / Rất hài lòng) | 12/15 (80,0%) | 11/11 (100,0%) |
| Sẵn sàng tiếp tục sử dụng / thử nghiệm | 15/15 (100,0%) | 11/11 (100,0%) |

* **Kết quả nổi bật:** 88,5% hài lòng chung (23/26); 80,0% bệnh nhân hoàn tất tạo hồ sơ trong $<5$ phút; 81,8% bác sĩ ghi nhận giảm tổng thời gian khám và ghi chép; 100% bác sĩ đánh giá hệ thống hỗ trợ nâng cao chất lượng chăm sóc.
* **Hạn chế ghi nhận từ người dùng thật:**
  1. **Mất dữ liệu khi đổi thiết bị:** 5/15 bệnh nhân (33,3%) phản ánh phải nhập lại dữ liệu do bản đầu lưu cục bộ trên `LocalStorage`.
  2. **Lo ngại về bảo mật & phân quyền:** 20,0% bệnh nhân (3/15) và 18,2% bác sĩ (2/11) chưa hoàn toàn yên tâm về bảo mật dữ liệu.
  3. **Ổn định kết nối & luồng công bố kết quả:** 2/15 bệnh nhân gặp lỗi kết nối lần đầu; 4/15 gặp trễ giao diện; 36,4% bác sĩ muốn có cơ chế duyệt từng mục trước khi công bố kết quả.
  4. **Giới hạn cỡ mẫu:** $N = 26$ còn nhỏ và thu thập ngắn ngày nên mang tính đánh giá bước đầu.

### 7.2.3. Thay đổi sản phẩm thực tế từ kết quả khảo sát
Từ các phản hồi định lượng trên, nhóm đã trực tiếp triển khai **2 thay đổi sản phẩm cụ thể** trên mã nguồn:
1. **Bổ sung nhóm API đồng bộ cơ sở dữ liệu tập trung (khắc phục lỗi 33,3% bệnh nhân mất dữ liệu khi đổi thiết bị):**
   * *Trước khảo sát:* Hồ sơ bệnh nhân, lịch hẹn và mẫu bệnh án chỉ lưu cục bộ trong `LocalStorage` (`cadiocareStorage.ts`).
   * *Sau khảo sát:* Nhóm bổ sung các bảng `patients`, `appointments`, `medical_templates` trong `models.py` cùng các endpoint đồng bộ `GET/POST /api/patients`, `GET/POST /api/appointments`, `GET/POST /api/medical-templates` trong `src/cadiocare-backend/main.py` và kết nối đồng bộ từ Frontend (`src/utils/userSyncApi.ts`, `src/utils/medicalTemplatesSync.ts`), được kiểm chứng tự động tại `test_patient_appointment_template_sync_apis`.
2. **Tăng cường bảo mật bằng kiểm soát phân quyền RBAC phía máy chủ (khắc phục lo ngại bảo mật của 20% bệnh nhân & 18,2% bác sĩ):**
   * *Trước khảo sát:* Phân quyền chủ yếu kiểm tra ở Frontend; gọi thẳng API Backend chưa kiểm tra vai trò trong JWT.
   * *Sau khảo sát:* Nhóm bổ sung `decode_access_token`, `get_current_user`, `require_roles` trong `src/cadiocare-backend/auth.py` và gắn kiểm tra vai trò bắt buộc trên các endpoint nhạy cảm trong `main.py` (trả `401`/`403` theo định dạng lỗi thống nhất), kiểm chứng tự động tại `src/cadiocare-backend/test_core_rbac.py`.

## 7.3. Danh sách đề xuất cải tiến

Dựa trên kết quả phát triển và kiểm thử, nhóm đề xuất một số hướng cải tiến cho CardioCare trong tương lai:

| STT | Hạng mục | Đề xuất cải tiến | Mức độ ưu tiên |
|---|---|---|---|
| 1 | Giao diện | Tiếp tục tối ưu bố cục, khả năng hiển thị trên điện thoại và máy tính bảng. | Trung bình |
| 2 | Theo dõi sức khỏe | Bổ sung biểu đồ trực quan để hỗ trợ quan sát sự thay đổi của các chỉ số sức khỏe theo thời gian. | Cao |
| 3 | Cảnh báo | Hoàn thiện cơ chế cảnh báo khi các chỉ số sức khỏe vượt ngưỡng được cấu hình phù hợp. | Cao |
| 4 | Quản lý lịch khám | Cải thiện chức năng tìm kiếm, lọc và quản lý lịch hẹn. | Trung bình |
| 5 | Thông báo | Bổ sung khả năng quản lý trạng thái đã đọc và chưa đọc của thông báo. | Trung bình |
| 6 | Bảo mật | Hoàn thiện cơ chế xác thực, kiểm soát quyền truy cập và bảo vệ dữ liệu người dùng. | Cao |
| 7 | Hiệu năng | Tối ưu truy vấn cơ sở dữ liệu và tốc độ phản hồi của hệ thống. | Trung bình |
| 8 | Đánh giá người dùng | Tổ chức khảo sát thực tế với bác sĩ, bệnh nhân và nhân viên y tế để xác định nhu cầu cải tiến. | Cao |

Trên đây là các đề xuất phát triển trong tương lai nếu có các kế hoạch mở rộng dự án, các chức năng trên chưa được triển khai hoàn chỉnh trong phiên bản hiện tại.

## 7.4. Kết luận

CardioCare đã đạt được mục tiêu xây dựng một nền tảng web hỗ trợ quản lý thông tin và theo dõi bệnh nhân suy tim ở mức độ của một dự án học tập. Hệ thống đã hình thành các chức năng cơ bản, có phân chia vai trò người dùng và được kiểm tra thông qua quá trình kiểm thử.

Tuy nhiên, do chưa được triển khai trong môi trường y tế thực tế và chưa thu thập được phản hồi từ người dùng mục tiêu, kết quả đánh giá hiện tại chủ yếu phản ánh góc độ kỹ thuật và quá trình phát triển của nhóm. Các đề xuất cải tiến sẽ là cơ sở để tiếp tục hoàn thiện hệ thống trong những giai đoạn tiếp theo.