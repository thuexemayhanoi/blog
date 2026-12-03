# Đối soát tồn đọng SEO /blog (03/12/2026)

**PARTIAL_BLOCKED — không phải nghiệm thu cuối.** Baseline chính xác 0a8c4c017a2ef69ad3ebfe6afafb62ebfe4c5bbb (PR #232); không kích hoạt sản xuất 10K.

## Bằng chứng theo phạm vi

- Đọc 8.527 hàng Matrix (6.320 BLG-ID thật), 21 issue, batch-log và hai báo cáo đóng đợt 29/11. Phân biệt PASS cũ với lô mới và hành động khác trên cùng ID.
- #230/#231: 47 + 47 bài OPTIMIZE; 179 bài legacy, 445 liên kết; ISS-16/17 đã xử lý.
- #232: N1 25, O3a 35, O3b 32, BF1 5, U1 7. Tái chấm canonical 104 lượt, không lỗi. GitHub Quality Gate [46425235233](https://github.com/thuexemayhanoi/blog/actions/runs/46425235233) và [Pages 46425234418](https://github.com/thuexemayhanoi/blog/actions/runs/46425234418) SUCCESS cho đúng baseline; deployment 8166752032 success. Kiểm tra ví dụ 5/5 nội dung đã lên live.
- CONTENT_FIX_UNBLOCKED: 78/78 ID gắn cờ lịch sử có biên nhận trong sổ resolved; sổ có 83 ID tổng. Không mở lại chỉ vì Matrix cũ còn nhãn.
- CONTENT_UPGRADE: 8/8 lịch sử có bằng chứng (7 U1 + BLG-00625 N1). ISS-04 đã sửa 4 bài; hiệu quả tìm kiếm vẫn theo dõi.
- OPTIMIZE: 4 bài lịch sử có sửa/QA mới BLG-00643, 01381, 04598, 05886; 01381 thân bài đã sửa, meta khóa. Kiểm thêm BLG-01480 vì hồi quy pháp lý và BLG-05587 vì giá xe 50cc; 6/6 verify canonical.
- DUPLICATE_REVIEW: 39 giữ riêng khi góc bài thực sự khác (đọc bài, không dự đoán GSC); xem CSV cùng thư mục. Ca còn lại chưa PASS.
- LEGAL_REVIEW: 111 ID lịch sử độc lập với N1; không suy diễn rà trọn chỉ từ lint hay kiểm vài câu. Giữ mở các ID chưa đủ nguồn chính thức. Nguồn sửa A1: [NĐ 94/2026/NĐ-CP](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/4/94-ndcp.signed.pdf); ga: [Luật 95/2025/QH15](https://vanban.chinhphu.vn/?docid=214604&pageid=27160) và [TT 33/2025/TT-BXD](https://congbao.chinhphu.vn/tai-ve-van-ban-so-33-2025-tt-bxd-46717-60027?format=pdf).
- B02: không tìm thấy danh sách 30 ID hoặc hồ sơ audit độc lập trong repo; không gán hoàn thành cho lô cũ. Đánh giá lại theo GSC đã cập nhật; BLG-05587 đã chỉnh giá theo business-facts, không gộp với BLG-00870.
- L2d: 72 ID, 180 liên kết có trong diff #232. 1 liên kết mỗi đoạn thêm/sửa; 172 URL legacy bị regex nguồn bỏ qua vì khoảng trắng trước Liquid, không tương đương 172 trang không liên kết; không xóa/gỡ các liên kết lịch sử.
- Legacy REVIEW: 8 ID SAFE_DISTINCT, 2 ID MERGE_CANDIDATE trong review-pairs.md. Đã đối chiếu danh sách: BLG-00005, BLG-00053, BLG-00017, BLG-00018, BLG-00410, BLG-00411, BLG-00423, BLG-00424, BLG-00227, BLG-00228. Giữ nguyên 10 trạng thái cho chủ; không gộp/redirect.
- GSC: 2.979 nhấp/155.555 hiển thị cấp property trong 54 ngày 08/10–30/11; 4 luồng phân trang tới hết. Theo URL, không suy diễn lên cấp property. Không đổi quyền, không dùng tín dụng.

## QA lô đang chạy

- 9 bài revise QA lại độc lập; 18 bài legacy được thêm 18 liên kết qua công cụ chuẩn trên bản build UTC. 27 bài duy nhất thay đổi; không đổi front matter.
- Full validation 0 lỗi/0 cảnh báo với sitemap live; soak cục bộ 20 round PASS. Không dùng QA hoặc deploy baseline để đóng checkpoint mới.

- LEGAL_REVIEW đợt này: đã đọc nguồn chính thức cho 10 ID ưu tiên, sửa chắc 3 ID BLG-04583, BLG-04610 và BLG-05606. Giữ mở phần còn lại và các tuyên bố không thuộc phạm vi đã sửa; xem `legal-review-2026-12-03.csv`.
- B02 tái lập hàng đợi 30 ID từ snapshot mới, không phải danh sách cũ. PageRank nội bộ dùng đồ thị Jekyll và hệ số 0,85 (không phải điểm Google), loại stub/URL noindex; xem CSV trong thư mục này.

## Kết quả kiểm thử bản build cuối

- Jekyll 3.10.0 UTC PASS: 8.528 HTML; regression 10/10; Chromium/Firefox/WebKit mỗi trình duyệt 133/133. Secret scan: 0; soak cục bộ PASS.
- Đã sửa dương tính giả SITEMAP_LASTMOD_FUTURE của audit (ngày 30/11 ghim cứng); kiểm UTC 6/6 và chạy audit lại 8.528 trang. Không đổi sitemap.
- Matrix: 305 TODO (P0: 0, P1: 133, P2: 108, P3: 64), 14 BLOCKED (P1: 1, P2: 13). Các số là trạng thái theo URL, không cộng với sổ quyết định theo ID.
- Xem qa-2026-12-03.json; chưa xác nhận full publish verify và Quality Gate chính xác cho head mới. Không merge/deploy; production vẫn 0a8c4c01.

## Chủ website quyết định / ngoại lệ khóa

- ISS-07 title/meta; ISS-10 đổi URL; ISS-11 ảnh thật; ISS-18 nhánh (không xóa); 10 REVIEW trên; không khởi động 10K.
- ISS-21: BLG-00485 và BLG-00576 giữ nguyên URL. Giữ nguyên 1.408 stub HTTP 200 + meta refresh + canonical; không phải 301.
- **BLG-00529**: Phần thân đã sửa; meta description khóa
- **BLG-00533**: Phần thân đã sửa; heading còn chờ chủ
- **BLG-00648**: Viết lại cần chủ duyệt, title/meta/URL bất biến
- **BLG-01040**: Viết lại cần chủ duyệt, title/meta/URL bất biến
- **BLG-01175**: Viết lại cần chủ duyệt, title/meta/URL bất biến
- **BLG-01381**: Thân bài đã sửa; meta mô tả việc dùng xe riêng vẫn bị khóa
- **BLG-02227**: BLOCKED_REWRITE
- **BLG-02386**: BLOCKED_FRONTMATTER
- **BLG-02547**: BLOCKED_TITLE
- **BLG-02840**: BLOCKED_TITLE
- **BLG-02846**: BLOCKED_REWRITE
- **BLG-03561**: BLOCKED_TITLE
- **BLG-03562**: BLOCKED_REWRITE
- **BLG-03574**: BLOCKED_REWRITE
- **BLG-03581**: BLOCKED_REWRITE
- **BLG-03939**: BLOCKED_TITLE
- **BLG-03940**: BLOCKED_TITLE
- **BLG-04893**: BLOCKED_TITLE
- **BLG-05606**: meta mô tả thuật ngữ “ngưỡng thính lực”; đã sửa phần thân phân biệt đúng Nhóm 1 và Nhóm 3, giữ meta bất biến.
