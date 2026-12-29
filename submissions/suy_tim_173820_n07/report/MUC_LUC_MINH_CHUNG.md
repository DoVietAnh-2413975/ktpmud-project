# MỤC LỤC MINH CHỨNG HẠNG MỤC NÂNG CAO (1 TRANG)

* **Đề tài:** CardioCare – Hệ thống quản lý bệnh nhân suy tim tại Bệnh viện Hữu Nghị
* **Nhóm thực hiện:** Nhóm N07 – Lớp 173820 (`173820_N07_tv1`, `173820_N07_tv2`, `173820_N07_tv3`)
* **Nhánh nộp bài (PR #98):** `submit/suy_tim-173820_n07-v3` | **Demo:** https://cadiocare-75pg.vercel.app/

| STT | Hạng mục nâng cao | Thực hiện | Vị trí minh chứng (File / Commit / Link) |
| :-: | :--- | :---: | :--- |
| **1** | **Kiến trúc C4 & ADR** | `[x] Có` | • C4 mức 1–4: `report/Technical_document/03_C4_UML.md` + `images/C1.png..C4.png` + Báo cáo Chương 3 (Mục 3.4).<br>• 4 bản ghi ADR (`ADR-01..04`): `report/Technical_document/03b_ADR.md`. |
| **2** | **Bảng truy vết đầy đủ** | `[x] Có` | • Backlog (`PB-xx`, ưu tiên) & 10 Tiêu chí chấp nhận (`AC-01..10`): `report/Technical_document/01_project-charter_back-log_acceptance.md`.<br>• Bảng truy vết đầy đủ & rút gọn: `report/Technical_document/02_SRS_RTM.md` (Mục 7) & Báo cáo Chương 4 (Mục 4.5). |
| **3** | **ERD & Đặc tả API** | `[x] Có` | • ERD khớp `models.py` (4 bảng): `report/Technical_document/04_ERD.md` + Báo cáo Chương 2.<br>• OpenAPI 3.1 (17 paths): `report/Technical_document/openapi.json`.<br>• Định dạng lỗi thống nhất: `report/Technical_document/05_API.md` (Mục 5.6–5.7) & `src/cadiocare-backend/main.py`. |
| **4** | **Kiểm thử tự động & Coverage** | `[x] Có` | • Bộ test 1 lệnh (`pytest -v --cov=auth --cov=main --cov=models`): `src/cadiocare-backend/test_core_rbac.py` + `test_kpis.py`.<br>• Minh chứng chạy thật (**15/15 PASSED**, Coverage phần lõi **78%**: `models.py` 100%, `auth.py` 94%, `main.py` 72% + giải thích 22% chưa phủ): `report/COVERAGE_REPORT.md`. |
| **5** | **Bảo mật OWASP & Phân quyền** | `[x] Có` | • Bảng kiểm OWASP rút gọn (7 mục) & Ma trận phân quyền `Vai trò × Chức năng`: `report/SECURITY_REPORT.md` (Mục 8–9).<br>• Kiểm tra RBAC phía máy chủ (`401`/`403`/`200`): `src/cadiocare-backend/auth.py`, `main.py`, `test_core_rbac.py` & `report/SECURITY_REPORT.md` (Mục 10). |
| **6** | **CI/CD & Vận hành** | `[ ] Có` | *Ghi chú: Nhóm phát triển mã nguồn cục bộ trên 1 thiết bị nên chưa thiết lập CI/CD chạy tự động khi push/PR; đã có sẵn endpoint kiểm tra sức khỏe `GET /health` tại `src/cadiocare-backend/main.py`.* |
| **7** | **Khảo sát người dùng thật** | `[x] Có` | • Phương pháp, cỡ mẫu $N=26$ ($n=15$ BN, $n=11$ BS; `14/11–18/12/2026`), kết quả, hạn chế & link/QR Google Forms: Báo cáo Chương 5 (Mục 5.1, 5.4) & `report/Technical_document/07_Bao-cao-danh-gia.md`.<br>• Thay đổi sản phẩm từ khảo sát: Bổ sung API đồng bộ DB tập trung (`/api/patients`, `/appointments`, `/medical-templates`) & RBAC phía máy chủ (`07_Bao-cao-danh-gia.md`, Mục 7.2.3). |
| **8** | **Đối chiếu & Đánh giá AI** | `[x] Có` | • Khai báo AI: `AI_USAGE.md` (commit `47ecf24`).<br>• Bảng đối chiếu commit PR #98 (`a8dcefd..47ecf24`) & đánh giá đầu ra AI kèm ví dụ/số liệu (4/12 trường hợp phát hiện lỗi & tự sửa): `report/AI_EVALUATION_REPORT.md` (Mục 8). |
| **9** | **Mục lục minh chứng (1 trang)** | `[x] Có` | • Tài liệu này: `report/MUC_LUC_MINH_CHUNG.md` và bản PDF 1 trang `173820_N07_MUC_LUC_MINH_CHUNG.pdf` (đồng bộ bản nộp trên Teams & Drive). |
