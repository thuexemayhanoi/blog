# Lệch giữa `_data/seo-leads.yml` và đầu ra `build-leads.py` (29/11/2026)

Khi tái tạo Master Matrix trên bản build của `main` `1c1c0b38`, chạy lại `scripts/seo/build-leads.py` cho ra danh sách "Bài nên đọc trước"
khác tệp đang chạy trên production ở 3 hub. Điểm QA của 6 bài liên quan không đổi (100/100 trước và sau chiến dịch); khác biệt đến từ
bài mới xuất bản sau lần sinh gần nhất (31/10/2026).

| Hub | Bài bị loại | Bài thay thế |
|---|---|---|
| `C-CD-HA-GIANG` (/cung-duong/ha-giang/) | BLG-01737 "Thuê xe máy Hà Nội chạy Hà Giang nên hay không nên" | BLG-06257 "Hà Giang dịp Tết Nguyên đán và mùa hoa đào, mận, cải vàng đầu năm…" |
| `C-BAO-HIEM` (/an-toan-phap-ly/bao-hiem/) | BLG-04404 "Mất giấy chứng nhận bảo hiểm xe máy bản giấy…" | BLG-06116 "Bảo hiểm xe máy hết hạn vài ngày mới phát hiện…" |
| `C-QUY-DINH` (/an-toan-phap-ly/quy-dinh-giao-thong/) | BLG-00655 "Chở người trên xe máy: quy định hiện hành" | BLG-00999 "Quy định chở hàng cồng kềnh trên xe máy" |

**Không áp dụng trong chiến dịch này.** Lý do: thay đổi ở hub Hà Giang loại một bài có cụm "thuê xe máy" khỏi khối đầu trang, ngược với
ưu tiên chủ website đặt ra ngày 27/11 (ưu tiên tiêu đề "thuê xe máy" trong danh sách bài nên đọc). `_data/seo-leads.yml` trên `main` giữ nguyên;
các báo cáo kiểm kê trong thư mục `seo-master/` được sinh theo tệp đang chạy thật.

Việc cần chủ website quyết định (ISS-17 trong `SEO_ISSUES.csv`): giữ danh sách hiện tại, hoặc bổ sung quy tắc ưu tiên tiêu đề "thuê xe máy"
vào `build-leads.py` rồi sinh lại.
