# BLOG 10K · Research checkpoint

Ngày 2026-11-29 tại Việt Nam. Baseline `1c1c0b388668662c22a5ecd0598e05a541754475`.

- 6,320 bài sống và 7,875 từ khóa/tín hiệu sau chuẩn hóa.
- 164 brief được rà, 88 chủ đề có thể đưa vào refill theo quy trình.
- 36 mục chờ nguồn hoặc xác minh, 40 mục loại trong vòng này.
- 92 hàng PLANNED riêng trong Factory. Còn 3,500 khoảng trống nếu PLANNED và lô này đều được sản xuất.
- Kiểm stage PASS. Mô phỏng nhiều writer PASS.

## Dữ liệu

CSV và JSON có cùng các trường bắt buộc của stage-refill-batch.py. Trong CSV, kw2 và links là mảng JSON. Từng tệp trong batches chứa candidates[]. Chỉ sao chép từng lô vào đường dẫn refill của Factory khi bắt đầu đợt sản xuất được duyệt. Sau khi refill hợp lệ cấp BLG-ID, writer tải main mới, dùng slot riêng và chạy theo quy trình hiện hành.

Search Console dùng snapshot repo 08/10–15/11/2026. Điểm gần là chỉ báo so văn bản dùng khi rà, không phải search volume, độ khó hay thứ hạng. Dữ liệu Google Trends ở mức xu hướng chung. Google PAA và Related Searches chưa có dữ liệu trực tiếp vì HTTP 429. Các đề xuất taxonomy nằm trong Excel.
