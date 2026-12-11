# Báo cáo matrix — TẠO MỚI (không phải khôi phục)

## Ngữ nghĩa năng lực (báo đúng, không đệm)

| Khái niệm | Giá trị | Ý nghĩa |
|---|---|---|
| HARD_CAPACITY | 10000 | Trần kỹ thuật của factory, KHÔNG phải chỉ tiêu biên tập. |
| EDITORIAL_TARGET | 6980 | Tổng planned_target trong taxonomy — chỉ tiêu chủ đề đã kiểm chứng. |
| CURRENT_VALID_ROWS | 7363 | Số hàng hiện tại, tất cả là ý định hợp lệ (không hàng đệm). |
| CURRENT_SEEDED_ROWS | 6880 | Hàng planned mới đã có ý định riêng. |
| RESERVED_CAPACITY | 2637 | HARD_CAPACITY trừ legacy và seed — chỉ dành cho chủ đề MỚI thật. |
| MISSING_VALID_TOPIC_SPACE | 100 | Thiếu so với EDITORIAL_TARGET — BÁO THIẾU, không đệm. |

Lưu ý trung thực: 483 (legacy) + 6980 (EDITORIAL_TARGET) = 7463 < HARD_CAPACITY 10000. Taxonomy hiện tại KHÔNG THỂ đạt 10.000 hàng. Muốn tăng phải mở rộng seed bằng chủ đề thật (khác biệt ý định, không hoán đổi tên/từ). Đạt HARD_CAPACITY không phải điều kiện hoàn thành của matrix; điều kiện là mọi hàng đều hợp lệ và chống trùng PASS.

TẠO MỚI 2026-09-27 theo phê duyệt của chủ xe - không phải khôi phục nguyên bản.

Sinh bởi `scripts/factory/generate-matrix.py` từ `data/state/matrix-seed.json` (cấu hình do người biên soạn) + taxonomy + inventory. Idempotent.

## Tổng quan

- Tổng hàng: 7363
- Legacy EXISTING: 473 (giữ nguyên URL/mapping, không đổi ID)
- Legacy REVIEW: 10 (giữ nguyên trạng thái, không tự PASS)
- PLANNED mới: 550
- Năng lực danh nghĩa cũ: 10.000 hàng; tổng planned_target trong taxonomy: 6980

## Chống trùng (đã kiểm máy, tất cả PASS)

- id, slug, output_path, canonical, expected_url duy nhất toàn matrix.
- Trong cùng child: primary_keyword và intent chuẩn hoá không trùng.
- 483 URL legacy đối chiếu inventory: 100% không đổi.

## Chênh lệch với chỉ tiêu — BÁO THIẾU, KHÔNG ĐỆM

Seed chỉ đăng ký được 550 hàng có giá trị riêng (mỗi hàng một ý định tìm kiếm khác nhau, không sinh bằng đổi vài từ). Không tự đệm hàng rỗng để đạt 10.000 vì làm vậy tạo hàng nghìn bài gần giống nhau — đúng điều cấm. Phần thiếu sẽ được bổ sung bằng cách mở rộng seed sau khi có chủ đề thật.

| Child | PLANNED đã có | planned_target (seed taxonomy) |
|---|---|---|
| C-THUE-GIA | 9 | 220 |
| C-THUE-THU-TUC | 9 | 200 |
| C-THUE-NGAY | 8 | 180 |
| C-THUE-TUAN | 8 | 170 |
| C-THUE-THANG | 6 | 200 |
| C-THUE-DAT-COC | 5 | 150 |
| C-THUE-QUOC-TE | 8 | 140 |
| C-THUE-NHAN-TRA | 13 | 180 |
| C-THUE-SU-CO | 9 | 180 |
| C-XE-SO | 14 | 160 |
| C-XE-GA | 7 | 160 |
| C-XE-50CC | 13 | 140 |
| C-XE-DIEN | 0 | 160 |
| C-XE-DAP-DIEN | 22 | 100 |
| C-HONDA-WAVE | 10 | 120 |
| C-HONDA-VISION | 7 | 120 |
| C-HONDA-AIR-BLADE | 12 | 110 |
| C-HONDA-CLICK | 0 | 100 |
| C-YAMAHA-SIRIUS | 8 | 100 |
| C-BAO-DUONG | 16 | 140 |
| C-GPLX | 24 | 150 |
| C-BAO-HIEM | 16 | 130 |
| C-NOI-DO-CONG | 0 | 120 |
| C-PHAT-NGUOI | 12 | 120 |
| C-BIEN-BAO | 4 | 100 |
| C-GIAY-TO | 26 | 110 |
| C-QUY-DINH | 16 | 150 |
| C-DIEM-DEN | 13 | 170 |
| C-BAO-TANG | 3 | 90 |
| C-PHO-CO | 6 | 110 |
| C-HO-TAY | 6 | 100 |
| C-LONG-BIEN | 7 | 110 |
| C-NGOAI-THANH | 4 | 110 |
| C-CD-NOI-THANH | 6 | 100 |
| C-CD-CUOI-TUAN | 29 | 130 |
| C-CD-MAI-CHAU | 3 | 80 |
| C-CD-MOC-CHAU | 0 | 80 |
| C-CD-HA-GIANG | 3 | 80 |
| C-CD-PHO-BAC | 4 | 90 |
| C-KY-NANG-CO-BAN | 13 | 180 |
| C-KY-NANG-TINH-HUONG | 19 | 180 |
| C-KY-NANG-THOI-TIET | 11 | 150 |
| C-KY-NANG-CHO-DO | 18 | 130 |
| C-KY-NANG-GUI-XE | 20 | 120 |
| C-KY-NANG-SUC-KHOE | 6 | 110 |
| C-HD-GIA | 8 | 90 |
| C-HD-THU-TUC | 5 | 90 |
| C-HD-PHAP-LY | 0 | 90 |
| C-HD-CHON-XE | 10 | 90 |
| C-HD-SU-CO | 4 | 90 |
| C-HD-NGUOI-MOI | 9 | 90 |
| C-THUE-DOI-TUONG | 9 | 80 |
| C-THUE-DIA-DIEM | 6 | 70 |
| C-XE-LUA-CHON | 17 | 80 |
| C-XE-KHAC-PHUC | 17 | 90 |
| C-XE-SO-SANH | 12 | 90 |
