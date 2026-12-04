# Hồ sơ quyết định của chủ website — 44 mục (chốt 04/12/2026)

Nguồn: `owner-review-2026-12-04.csv` (44 dòng), đối chiếu Master Matrix (BLOCKED 16 + OWNER_REVIEW 4 = 20 hàng, đều có trong danh sách), `content-fix-blocked.csv` (BLG-00529 DESCRIPTION_LOCKED, BLG-00533 HEADING_LOCKED) và B02 (BLG-05025). Bản máy đọc có cột để chủ ghi quyết định: `owner-decisions-final-2026-12-04.csv`.

Autopilot **không** xử lý mục nào dưới đây: không đổi title, meta description, heading, URL, permalink, canonical; không gộp, xóa hay chuyển hướng bài; không thêm ID vào `owner-rewrite-approved.json`; không sửa `business-facts.json`; không xóa nhánh.

| Nhóm | Loại quyết định | Số mục |
|---|---|---|
| A | Trường khóa title/meta/heading hoặc owner-rewrite (Matrix BLOCKED) | 16 |
| B | Sai sự thật cốt lõi, chỉ sửa được bằng owner-rewrite | 4 |
| C | Chọn bài chính / gộp (không tự gộp, không redirect) | 14 |
| D | Luận điểm gắn giá mốc cũ, cần viết lại | 3 |
| E | Meta description (trường khóa) | 1 |
| F | Số liệu kinh doanh chưa xác minh | 2 |
| G | Chính sách toàn site | 4 |
| | **Tổng** | **44** |

## A. Trường khóa title/meta/heading hoặc owner-rewrite (Matrix BLOCKED) (16)

Cách thực hiện khi chủ duyệt: Duyệt từng ID: thêm vào data/factory/owner-rewrite-approved.json rồi revise-published.py --owner-rewrite (giữ title/permalink); đổi title/meta cần quyết định riêng, hiện không có công cụ được phép.

| ID | URL | Trường khóa | Vấn đề | Đề xuất |
|---|---|---|---|---|
| BLG-00529 | /thue-xe/2026/09/27/dieu-kien-nhan-lai-tien-coc-du/ | TITLE/META/HEADING/OWNER_REWRITE | OLD_URL_STUB_STILL_IN_GOOGLE;CONTENT_FIX_BLOCKED:DESCRIPTION_LOCKED | Chính sách hoàn cọc theo hợp đồng không phải cam kết hoàn đủ mặc định; thân đã có điều kiện, giữ meta cho tới khi được duyệt riêng. |
| BLG-00533 | /thue-xe/2026/09/27/nhan-lai-tien-coc-khi-tra-xe-dieu-kien-thuong-gap/ | TITLE/META/HEADING/OWNER_REWRITE | OLD_URL_STUB_STILL_IN_GOOGLE;CONTENT_FIX_BLOCKED:HEADING_LOCKED | Thân đã dẫn điều khoản hợp đồng; hồ sơ mốc cũ giữ heading chờ chủ, không tự xóa blocker. |
| BLG-01040 | /du-lich/2026/10/01/den-bao-tang-lich-su-quan-su-viet-nam-bang-xe-may-gui-xe-va-duong-di/ | TITLE/META/HEADING/OWNER_REWRITE | OLD_URL_STUB_STILL_IN_GOOGLE;GSC_STRIKING_DISTANCE_5_20 | Chủ duyệt riêng: META + OWNER_REWRITE |
| BLG-01381 | /an-toan-phap-ly/2026/10/05/thi-bang-a1-bang-xe-may-thue-co-duoc-chap-nhan-khong/ | TITLE/META/HEADING/OWNER_REWRITE | OLD_URL_STUB_STILL_IN_GOOGLE;GSC_STRIKING_DISTANCE_5_20 | Giữ đính chính trong thân bài; meta còn gợi khả năng dùng xe riêng. Chỉ chốt khi đối chiếu cơ sở sát hạch và có duyệt riêng meta. |
| BLG-01888 | /an-toan-phap-ly/2026/10/10/doc-bien-bao-cam-do-va-cam-dung-tren-via-he/ | TITLE/META/HEADING/OWNER_REWRITE | GSC_STRIKING_DISTANCE_5_20 | Duyệt owner-rewrite theo ID, không sửa trường khóa. |
| BLG-02227 | /thue-xe/2026/10/11/ngan-sach-mot-tuan-600000d-800000d-hay-1-trieu-thue-duoc-dong-xe-nao/ | TITLE/META/HEADING/OWNER_REWRITE | CONTENT_FIX_BLOCKED:BLOCKED_REWRITE | Mốc 600k/800k/1 triệu trong title là ngân sách, có thể giữ. Thân gắn nhiều mốc cũ: Click/Mio/Wave 700k, Vision/Air Blade 1 triệu/tuần theo bảng hiện hành. Lập bản sửa hẹp đồng bộ, thử canonical plan; |
| BLG-02386 | /thue-xe/2026/10/11/bao-gia-thue-xe-may-la-mot-khoang-lap-ngan-sach-theo-muc-thap-hay-muc-cao/ | TITLE/META/HEADING/OWNER_REWRITE | CONTENT_FIX_BLOCKED:BLOCKED_FRONTMATTER | Title/meta không nêu giá; tag vẫn mang ví dụ tuần cũ. Thử chỉnh thân phân biệt ví dụ giả định với giá chính thức, chưa tự đổi tag và không đóng blocker khi chưa kiểm đủ. |
| BLG-02547 | /xe-may/2026/10/11/thue-air-blade-ngay-200000d-tuan-800000d-hay-thang-1400000d-chon-goi-nao/ | TITLE/META/HEADING/OWNER_REWRITE | CONTENT_FIX_BLOCKED:BLOCKED_TITLE | Title còn 800k/tuần và 1,4 triệu/tháng; bảng Air Blade là 1 triệu/tuần, 1,5 triệu/tháng. Không tự đổi title/URL. |
| BLG-02840 | /hoi-dap/2026/10/14/bang-gia-ghi-khoang-nhu-800k1tr-mot-tuan-hieu-the-nao-va-hoi-gi/ | TITLE/META/HEADING/OWNER_REWRITE | CONTENT_FIX_BLOCKED:BLOCKED_TITLE | Title dùng con số làm ví dụ, thân lại gọi là mức đang niêm yết của Vision. Kiểm phương án nói rõ chỉ là ví dụ, bổ sung giá tuần hiện hành 1 triệu. Chưa tự đổi title. |
| BLG-03478 | /du-lich/2026/10/15/nha-tho-do-tren-nui-ba-vi-bang-xe-may-duong-len-cot-400-va-doan-di-bo-trong-rung/ | TITLE/META/HEADING/OWNER_REWRITE | GSC_STRIKING_DISTANCE_5_20 | Chủ duyệt riêng: TITLE/META + HEADING |
| BLG-03561 | /thue-xe/2026/10/15/honda-wave-chi-niem-yet-gia-ngay-150000d-muon-thue-wave-ca-tuan-hoac-ca-thang-th/ | TITLE/META/HEADING/OWNER_REWRITE | CONTENT_FIX_BLOCKED:BLOCKED_TITLE | Title/meta nói Wave chỉ có giá ngày; bảng đã có 700k/tuần và 900k–1,2 triệu/tháng. Không tự đổi title/meta. |
| BLG-03562 | /thue-xe/2026/10/15/vision-va-air-blade-cung-200000d-mot-ngay-vi-sao-gia-tuan-gia-thang-lai-khac-nha/ | TITLE/META/HEADING/OWNER_REWRITE | CONTENT_FIX_BLOCKED:DESCRIPTION_LOCKED | Thân nói đúng hai mẫu cùng 1 triệu/tuần; meta vẫn nói giá tuần khác nhau. Không tự đổi meta. |
| BLG-03939 | /xe-may/2026/10/15/o-ha-noi-4-den-6-ngay-thue-honda-click-theo-ngay-150000d-hay-lay-goi-tuan-600000/ | TITLE/META/HEADING/OWNER_REWRITE | CONTENT_FIX_BLOCKED:BLOCKED_TITLE | Title còn dải 600–700k/tuần; bảng hiện là 700k/tuần. Mốc 6 ngày cần hỏi, không tự nhân giá ngày. Không tự đổi title. |
| BLG-03940 | /xe-may/2026/10/15/o-ha-noi-2-den-3-tuan-ghep-goi-tuan-honda-click-hay-chuyen-sang-goi-thang-100000/ | TITLE/META/HEADING/OWNER_REWRITE | CONTENT_FIX_BLOCKED:BLOCKED_TITLE | Title còn tháng 1–1,2 triệu; bảng Click/Mio hiện 900k–1,2 triệu/tháng. Không tự đổi title/URL. |
| BLG-04893 | /xe-may/2026/10/15/mot-tuan-du-lich-ha-noi-lay-goi-tuan-honda-click-600000700000d-hay-honda-vision/ | TITLE/META/HEADING/OWNER_REWRITE | CONTENT_FIX_BLOCKED:BLOCKED_TITLE | Title còn dải Click 600–700k và Vision 800k–1 triệu. Bảng là Click/Mio 700k và Vision 1 triệu/tuần. Không tự đổi title. |
| BLG-05025 | /xe-may/2026/10/17/bo-sac-xe-may-dien-keu-re-co-tieng-quat-hoac-nong-am-khi-sac-muc-nao-binh-thuong/ | TITLE/META/HEADING/OWNER_REWRITE | GSC_STRIKING_DISTANCE_5_20 | META: mô tả vẫn hướng dẫn “phích nóng chảy là phải rút ngay”. Cần duyệt sửa riêng mô tả BLG-05025 từ thao tác rút phích sang ngừng sạc an toàn; giữ title và URL. |

## B. Sai sự thật cốt lõi, chỉ sửa được bằng owner-rewrite (4)

Cách thực hiện khi chủ duyệt: Thêm ID vào data/factory/owner-rewrite-approved.json, chạy revise-published.py --owner-rewrite (QA trước/sau trong evidence).

| ID | URL | Trường khóa | Vấn đề | Đề xuất |
|---|---|---|---|---|
| BLG-00648 | /an-toan-phap-ly/2026/09/28/ca-vat-xe-va-dang-ky-xe-khac-nhau-the-nao/ | OWNER_REWRITE | Định nghĩa cốt lõi sai: "cà vạt/cà vẹt xe" là giấy chứng nhận đăng ký xe, không phải tem kiểm định | Chủ quyết định; nếu duyệt viết lại thì thêm ID vào data/factory/owner-rewrite-approved.json và chạy revise-published.py --owner-rewrite |
| BLG-01046 | /du-lich/2026/10/01/den-bao-tang-van-hoc-viet-nam-bang-xe-may-gui-xe-va-duong-di/ | OWNER_REWRITE + META | Bảo tàng Văn học đặt ở 27 Nguyễn Đình Chiểu | Chủ quyết định; nếu duyệt viết lại thì thêm ID vào data/factory/owner-rewrite-approved.json và chạy revise-published.py --owner-rewrite |
| BLG-01175 | /du-lich/2026/10/04/den-cong-vien-hoa-binh-bang-xe-may-gui-xe-va-duong-di/ | OWNER_REWRITE + META | Vị trí Công viên Hòa Bình ghi Hà Đông/Nguyễn Trãi | Chủ quyết định; nếu duyệt viết lại thì thêm ID vào data/factory/owner-rewrite-approved.json và chạy revise-published.py --owner-rewrite |
| BLG-02125 | /xe-may/2026/10/11/xe-so-khong-co-den-bao-so-cach-biet-ban-dang-o-so-may/ | OWNER_REWRITE | Sơ đồ số "đạp xuống hết là số một, mo giữa 1 và 2" là kiểu xe côn tay; xe số kiểu Wave dùng N-1-2-3-4 | Chủ quyết định; nếu duyệt viết lại thì thêm ID vào data/factory/owner-rewrite-approved.json và chạy revise-published.py --owner-rewrite |

## C. Chọn bài chính / gộp (không tự gộp, không redirect) (14)

Cách thực hiện khi chủ duyệt: Chủ chọn URL chính theo intent; gộp/redirect chỉ khi chủ duyệt bằng văn bản; trong lúc chờ giữ cả hai bài + liên kết hai chiều.

| ID | URL | Trường khóa | Vấn đề | Đề xuất |
|---|---|---|---|---|
| BLG-00499 | /thue-xe/2026/09/27/thu-tuc-thue-xe-may-o-ha-noi-cho-nguoi-lan-dau/ | MERGE_DECISION | Gần trùng intent với BLG-00004; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-00525 | /thue-xe/2026/09/27/gia-han-hop-dong-thue-xe-theo-thang/ | MERGE_DECISION | Gần trùng intent với BLG-01815, BLG-02047, BLG-03175; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-00568 | /xe-may/2026/09/27/khoang-de-do-duoi-yen-xe-ga-cho-duoc-gi/ | MERGE_DECISION | Gần trùng intent với BLG-01547, BLG-02061; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-00714 | /du-lich/2026/09/28/trai-nghiem-bao-tang-khong-khi-khong-gian-sao-nen-di-cung-ai-va-luc-nao/ | MERGE_DECISION | Trùng hoàn toàn BLG-01256 (cùng Bảo tàng Phòng không - Không quân, cùng intent) | Chủ quyết định; nếu duyệt viết lại thì thêm ID vào data/factory/owner-rewrite-approved.json và chạy revise-published.py --owner-rewrite |
| BLG-00731 | /du-lich/2026/09/28/chay-vong-ho-tay-cung-duong-va-diem-dung/ | MERGE_DECISION | Gần trùng intent với BLG-00911; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-00757 | /cung-duong/2026/09/28/chay-xe-tu-ha-noi-den-chua-huong-cuoi-tuan/ | MERGE_DECISION | Gần trùng intent với BLG-00957; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-00946 | /thue-xe/2026/09/30/xe-thue-bi-thung-lop-giua-duong-xu-ly-the-nao/ | MERGE_DECISION | Gần trùng intent với BLG-01805; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-00968 | /hoi-dap/2026/09/30/lan-dau-thue-xe-may-o-ha-noi-nen-hoi-gi/ | MERGE_DECISION | Gần trùng intent với BLG-01982, BLG-01814; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-01114 | /cung-duong/2026/10/03/chay-thu-cung-duong-tay-ho-nhat-tan-sang-som/ | MERGE_DECISION | Gần trùng intent với BLG-01281; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-01284 | /cung-duong/2026/10/04/di-bien-do-son-bang-xe-may-tu-ha-noi-cung-duong-va-diem-nghi/ | MERGE_DECISION | Gần trùng intent với BLG-01072; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-01335 | /cung-duong/2026/10/04/cung-duong-cuoi-tuan-ha-noi-ba-vi-mot-ngay-bang-xe-may/ | MERGE_DECISION | Gần trùng intent với BLG-00772, BLG-01977; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-01840 | /xe-may/2026/10/10/xe-may-dien-het-pin-giua-duong-xu-ly-the-nao/ | MERGE_DECISION | Gần trùng intent với BLG-01818; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-02579 | /xe-may/2026/10/13/di-lang-gom-bat-trang-bang-xe-ga-duong-di-tu-pho-co-va-luc-nen-ve/ | MERGE_DECISION | Gần trùng intent với BLG-02469; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |
| BLG-03178 | /thue-xe/2026/10/14/di-ba-vi-bang-xe-may-tu-ha-noi-trong-ngay-lo-trinh-va-luu-y-cho-khach-quoc-te/ | MERGE_DECISION | Gần trùng intent với BLG-00743, BLG-01569, BLG-01977; đã tách góc ở đoạn mở đầu nhưng sửa nhẹ chỉ tách được một phần | Chủ chọn bài chính cho truy vấn chung hoặc quyết định gộp (không tự gộp/chuyển hướng) |

## D. Luận điểm gắn giá mốc cũ, cần viết lại (3)

Cách thực hiện khi chủ duyệt: Duyệt owner-rewrite theo ID; trong lúc chờ giữ lớp đính chính giá _data/price-notices.json.

| ID | URL | Trường khóa | Vấn đề | Đề xuất |
|---|---|---|---|---|
| BLG-02846 | /hoi-dap/2026/10/14/dung-tu-nhan-gia-ngay-de-doan-gia-tuan-va-thang-cach-doc-bang-gia-xe-may/ | BLOCKED_REWRITE | Giá trong luận điểm bài gắn với mốc cũ | Chủ quyết định; nếu duyệt viết lại thì thêm ID vào data/factory/owner-rewrite-approved.json và chạy revise-published.py --owner-rewrite |
| BLG-03574 | /thue-xe/2026/10/15/tinh-tien-lan-cuoi-khi-tra-xe-may-thue-doi-chieu-so-ngay-goi-gia-va-khoan-da-tra/ | BLOCKED_REWRITE | Giá trong luận điểm bài gắn với mốc cũ | Chủ quyết định; nếu duyệt viết lại thì thêm ID vào data/factory/owner-rewrite-approved.json và chạy revise-published.py --owner-rewrite |
| BLG-03581 | /thue-xe/2026/10/15/ban-hoa-dip-2010-83-thue-them-xe-may-vai-ngay-cao-diem-giao-hang-tinh-theo-ngay/ | BLOCKED_REWRITE | Giá trong luận điểm bài gắn với mốc cũ | Chủ quyết định; nếu duyệt viết lại thì thêm ID vào data/factory/owner-rewrite-approved.json và chạy revise-published.py --owner-rewrite |

## E. Meta description (trường khóa) (1)

Cách thực hiện khi chủ duyệt: Chủ duyệt nội dung meta mới (autopilot không đổi meta).

| ID | URL | Trường khóa | Vấn đề | Đề xuất |
|---|---|---|---|---|
| BLG-05606 | /an-toan-phap-ly/2026/10/20/nguoi-khiem-thinh-nghe-kem-co-thi-duoc-bang-lai-xe-may-a1-khong-doc-dung-tieu-ch/ | META | Meta mô tả "ngưỡng thính lực" chưa phân biệt Nhóm 1 (A1) và Nhóm 3 | Chủ quyết định; nếu duyệt viết lại thì thêm ID vào data/factory/owner-rewrite-approved.json và chạy revise-published.py --owner-rewrite |

## F. Số liệu kinh doanh chưa xác minh (2)

Cách thực hiện khi chủ duyệt: Chủ cập nhật data/business-facts.json; sau đó mới được nêu số trong bài.

| ID | URL | Trường khóa | Vấn đề | Đề xuất |
|---|---|---|---|---|
| BUSINESS_FACTS | — | business-facts.json | Bổ sung số tiền đã kiểm vào verified_legal_amounts trước khi bài được nêu số: lệ phí đổi/cấp lại GPLX 115.000 đồng/lần (TT 154/2025/TT-BTC); phí biển số theo khu vực (TT 155/2025); mức phạt đi xe máy lên cầu cấm 200.000–400.000 và 600.000–800.000 đồng (NĐ 168/2024 Điều 7 k1a, k3d) | Chủ cập nhật data/business-facts.json |
| BUSINESS_FACTS | — | business-facts.json | Xác nhận chi phí làm chìa khóa xe thuê (bài BLG-02393 đang nêu 150.000/200.000 đồng chưa có nguồn) | Chủ cập nhật data/business-facts.json |

## G. Chính sách toàn site (4)

Cách thực hiện khi chủ duyệt: Quyết định chính sách; autopilot không tự thực hiện.

| ID | URL | Trường khóa | Vấn đề | Đề xuất |
|---|---|---|---|---|
| ISS-07 | — | OWNER_POLICY | Title dài hơn 70 ký tự | Chủ quyết định thí điểm 20 bài |
| ISS-10 | — | OWNER_POLICY | URL legacy có dấu cách/dấu | Không đổi URL khi chưa có quyết định |
| ISS-11 | — | OWNER_POLICY | Bài thiếu ảnh minh họa thật | Chủ cung cấp ảnh |
| ISS-18 | — | OWNER_POLICY | Nhánh remote hết vai trò | Chủ duyệt xóa (autopilot không xóa nhánh) |

## Ngoài 44 mục: 10 hàng legacy REVIEW (đã có hồ sơ riêng)

10 bài trạng thái matrix `REVIEW` (BLG-00005, 00017, 00018, 00053, 00227, 00228, 00410, 00411, 00423, 00424) đang sống, đều có liên kết thân bài (53 liên kết, khớp production). Phân loại đã có trong `reports/factory/review-pairs.md`: 4 cặp SAFE_DISTINCT chờ chủ duyệt chuyển EXISTING; cặp BLG-00227/BLG-00228 MERGE_CANDIDATE chờ chủ chọn bài chính. Autopilot giữ nguyên trạng thái (matrix chỉ publisher/CI ghi).
