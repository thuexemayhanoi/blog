# TOTAL CLEANUP FINAL REPORT — blog.thuexemaynguyentu.com

Chiến dịch: MASTER COMMAND — BLOG TOTAL CLEANUP & PRODUCTION SYNC (chủ website, 28/11/2026).
Thực hiện: 28–29/11/2026. `main` trước chiến dịch: `2c179803`. `main` đang chạy trên production: `1c1c0b38`.

> Cập nhật 29/11/2026: các việc còn mở ở mục 10 đã được đóng trong đợt chốt; trạng thái hiện hành là **COMPLETE** — xem `FINAL-CHECKPOINT-CLOSURE.md`.

**Trạng thái: PARTIAL COMPLETE.**
Kiểm toán, sửa lỗi, merge, deploy, xác minh production và đồng bộ Master Matrix đã xong cho mọi việc nằm trong quyền thực thi.
Chưa thể ghi "hoàn tất toàn bộ" vì còn các việc ở mục 10, trong đó ba việc cần chủ website quyết định (5 bài evidence lệch hash, quyền
Search Console cho snapshot mới, chủ đề mới cho hàng đợi) và ba hạng mục kiểm thử chưa chạy được (Firefox, WebKit, quét secret toàn lịch sử).

Mọi con số dưới đây lấy từ lệnh hoặc công cụ đã chạy trong chiến dịch; tệp bằng chứng nằm cùng thư mục này.

## 1. Tóm tắt

| Chỉ số | Trước | Sau |
|---|---|---|
| Lỗi `validate.py --scope full` | 596 (301 ID lệch hash evidence) | 7 (5 ID, mục 10.1) |
| Suite `run-tests.py --suites ci` | 46/46 PASS | 46/46 PASS |
| Hai suite nặng ngoài nhóm CI (`test_qa_modes`, `test_soak_recovery`) | FAIL | FAIL, chỉ còn vì 5 ID ở mục 10.1 |
| Bài có câu pháp lý sai đã biết (tuổi cấp A1, phạm vi B1, thời hạn bằng, ranh giới 50 cm³, mức phạt đèn đỏ) | 7 bài | 0 câu thuộc 5 nhóm này trong 7 bài (sửa gốc qua công cụ chuẩn) |
| Điều khiển không có chỉ báo focus bàn phím | 11 loại (452 mẫu đo) | 0 |
| Vi phạm axe-core (106 trang, 308 lượt) | 4 quy tắc | 0 |
| Liên kết nguồn trỏ vào trang chuyển hướng (ngưỡng ratchet) | 4 | 1 (BLG-02840) |
| Bài bị Master Matrix xếp BLOCKED | 104 (sổ 17/11) | 22 |
| Issue mở | 6 | 2 (#4, #77) |
| PR mở | 9 | 0 |

## 2. Phạm vi kiểm toán

- **URL đã audit:** 8.528 tệp HTML của bản build = 7.120 trang thật + 1.408 trang chuyển hướng (meta refresh). Sitemap: 7.118 URL.
- **Bài viết đã kiểm tra:** 6.320 trang bài (khớp 6.320 tệp `_posts`); toàn bộ 6.413 hàng matrix (5.837 PUBLISHED, 473 EXISTING, 92 PLANNED, 10 REVIEW, 1 BLOCKED).
- **Loại trang:** 1 trang chủ, 7 pillar, 56 hub, 721 trang danh sách/phân trang, 14 trang tĩnh, 1 trang 404.
- **Trình duyệt:** Chromium (Playwright) ở 390×844, 820×1180, 1440×900 và cảm ứng 1366×1024. Firefox và WebKit không có trong môi trường kiểm thử → BLOCKED.
- **Production:** toàn bộ 7.118 URL sitemap, 7.120 đích liên kết nội bộ, 78 tài nguyên và 1.408 trang chuyển hướng (mục 8).

## 3. Lỗi phát hiện và xử lý theo mức ưu tiên

| Mức | Phát hiện | Đã sửa | Còn lại |
|---|---|---|---|
| P0 | 0 lỗi kỹ thuật trên bản build và trên production (canonical, sitemap, liên kết hỏng, chuỗi chuyển hướng, noindex ngoài ý muốn) | — | 0 |
| P1 | 7 bài pháp lý sai; thiếu focus bàn phím; focus menu mobile; 301 ID evidence lệch hash; lệnh `apply` có thể gỡ lại 1.408 trang chuyển hướng | 7/7 bài; 2/2 lỗi focus; 296/301 ID; khóa bằng mã | 5 ID evidence (mục 10.1) |
| P2 | extract-rows bỏ qua W4–W12; công cụ phục hồi có thể ghi đè lock đang sống; menu thả xuống không mở được bằng chạm; 2 hàng matrix lệch URL; 3 liên kết qua trang chuyển hướng; 4 lỗi axe; 5 draft tồn; 1 bài có con số mức phạt chưa đối chiếu (BLG-00872); nhãn và trạng thái sai trong Master Matrix | tất cả | 483 URL legacy không ASCII; H1 trùng ở 780 trang (trang phân trang dùng chung H1 với trang đầu); 722 trang không có liên kết biên tập trỏ vào (trang phân trang); 3 bài legacy không có liên kết trong thân bài (bản render); 1 liên kết tới trang chuyển hướng (BLG-02840) |
| P3 | tài liệu lỗi thời, Python trôi ở refill workflow, placeholder ô tìm kiếm | đã sửa | 4.457 `<title>` > 70 ký tự (gồm hậu tố thương hiệu); 721 mô tả ngắn ở trang phân trang; 174 mô tả > 165 ký tự; 114 headline > 110 ký tự; liên kết `http://` ngoài ở 5 trang |

Chi tiết từng URL: `seo-audit-issues.csv` (url, loại trang, lỗi, mức, chi tiết) và `url-status.csv` (index, sitemap, canonical, độ dài, liên kết vào, độ sâu click).
Tiêu đề, mô tả và URL của bài đã xuất bản bị khóa theo quy tắc của chủ website nên các mục P3 về độ dài chỉ được ghi nhận, không sửa.

## 4. Việc đã làm

### 4.1 Factory và dữ liệu
- **Re-attest evidence:** lô R18 (291 ID, `DOMAIN_ONLY_PROVEN`, chấm lại độc lập đạt) và R19 (3 ID theo chuỗi commit đã rà) bằng `reattest-legacy-qa.py`; `revise-published.py --domain-drift` cho BLG-00639 và BLG-00872. Còn 5 ID (mục 10.1).
- **Sửa gốc pháp lý qua `revise-published.py`** (chấm lại độc lập đạt ngưỡng 75/70, không tiêu chí nào tụt, backup byte-exact):
  BLG-00614, BLG-00615, BLG-00621, BLG-01480 (A1, A, B1 từ đủ 18 tuổi; B1 gồm xe của hạng A1; A1/A/B1 không thời hạn);
  BLG-00870, BLG-01548 (xe gắn máy là *không lớn hơn* 50 cm³ hoặc 4 kW, không cần giấy phép, người lái đủ 16 tuổi; A1 đến 125 cm³);
  BLG-00639 (gỡ mức phạt vượt đèn đỏ sai). BLG-00872: bỏ một con số mức phạt chưa có bản ghi đối chiếu.
- **Lớp đính chính `_data/legal-notices.json`:** gỡ mục ở bài đã sửa gốc (BLG-00870, BLG-01548, mã `A1_AGE`); BLG-00614 còn mã `TT_SAT_HACH`; gắn `CLASS_B1_TERM` cho BLG-01561, BLG-01687, BLG-01427. Hiện 25 bài có lớp đính chính.
- **Slug/URL:** khóa `retire-slug-stubs.py apply` bằng `data/factory/slug-stub-policy.json` theo quyết định 21/11 (rollback không bị khóa); `sync-matrix-urls.py` lô s02; `links-apply` lô p48; ratchet 4 → 1. 1.408/1.408 trang chuyển hướng khớp registry, không chuỗi, không vòng. **Đây là HTTP 200 + meta refresh + canonical, không phải HTTP 301**; GitHub Pages không phát được 301/308.
- **Writer pool / workflow:** `factory-extract-rows.yml` đọc `max_slots` từ `writer-pool.json`; `factory-refill.yml` ghim Python 3.12; 5 draft tồn của ID đã PUBLISHED được lưu trữ nguyên byte. Không thêm publisher, không đổi lịch chạy, `chunk_size` giữ 2, ngưỡng QA giữ nguyên.
- **Công cụ phục hồi:** `repair-agent.py release-stale-writer-lock` không còn coi lock chuẩn (`expires_at: null`) là hỏng; `supervisor-agent.py` kiểm cả sentinel.
- **Refill:** không thêm chủ đề. 36 chủ đề thương mại soạn từ Search Console qua gate từ vựng 34/36 nhưng đều đã có bài cùng intent (`refill-batch-rejected.md`). Hàng đợi giữ 92 PLANNED.

### 4.2 Gộp việc tồn
- PR #212 (đợt 5) vào `main` qua PR #225: 18 bài sửa theo truy vấn Search Console, 75 liên kết nội bộ mới ở 30 bài legacy, gợi ý tìm bài trên 404, snapshot Search Console 08/10–15/11/2026.

### 4.3 Giao diện và truy cập
- Viền focus bàn phím; focus vào menu mobile khi mở; menu thả xuống mở bằng chạm; gạch chân "Đọc tiếp"; tương phản số trang ở giao diện tối; cỡ đích breadcrumb; landmark trang tìm kiếm; màu placeholder ô tìm kiếm. Không thiết kế lại.
- Tin cho thuê do người dùng đăng (UGC): chỉ kiểm tra. Bản build không có trang đăng ký hay đăng tin (chỉ 3 trang có biểu mẫu: trang chủ, bảng giá, tìm kiếm); `docs/UGC-RENTAL-LISTINGS.md` vẫn là tài liệu thiết kế. Không mở đăng ký, không dùng dịch vụ trả phí.

### 4.4 Master Matrix và sổ sách (mục 9)

## 5. Kiểm thử

| Kiểm thử | Kết quả | Ghi chú |
|---|---|---|
| Unit / integration / regression engine (`run-tests.py --suites ci`, 46 suite) | PASS | gồm factory semantic, publisher, refill, multi-writer, recovery, concurrency, slug/URL, link integrity nguồn; chạy trên CI ở cả hai PR |
| `test_qa_modes`, `test_soak_recovery` (ngoài nhóm CI) | FAIL (có từ baseline) | chỉ vì 5 ID evidence còn lệch hash |
| `validate.py --scope chunk` | PASS | |
| `validate.py --scope full` | FAIL 7 lỗi | 5 ID ở mục 10.1; trước chiến dịch 596 lỗi |
| Jekyll production build | PASS | 8.528 HTML |
| `check-regressions.py` (bất biến SEO bề mặt) | PASS 10/10 | |
| `check-built-links.py`, `check-slug-redirects.py --site`, `check-site-urls.py` | PASS | |
| Kiểm toán SEO toàn site (`scripts/qa/seo_audit.py`) | 0 P0, 0 P1 | P2/P3 ở mục 3 |
| Schema JSON-LD (mọi trang) | PASS | 0 lỗi parse; BlogPosting + BreadcrumbList trên 6.320 bài; NAP khớp `_data/business.yml` |
| Sitemap / robots | PASS | 7.118 URL, không trang chuyển hướng, không noindex |
| Batch trình duyệt 7.120 trang × 3 bề rộng | PASS | 0 tràn ngang, 0 lỗi console/JS, 0 request lỗi, 0 ảnh gãy, CLS tối đa 0,012 |
| Chức năng (menu, theme, tìm kiếm, máy tính giá, trợ lý, bài, phân trang, 404, WebMCP) | PASS 133/133 | Chromium |
| JavaScript (`node --check`, `scripts/tests/*.cjs`) | PASS | |
| Accessibility (axe-core, 308 lượt) | PASS | 0 vi phạm sau sửa |
| Hiệu năng lab | PASS | load trung vị 80 ms, p95 154 ms trên máy chủ cục bộ; không phải số thực địa |
| Bảo mật (rò rỉ draft, liên kết ngoài, XSS ô tìm kiếm) | PASS phần đã chạy | quét secret toàn lịch sử: NOT_RUN |
| Khối bài liên quan | PASS | 6.320 bài, mỗi bài đúng 4 thẻ; 0 tự trỏ, 0 trùng, 0 trỏ tới trang chuyển hướng |
| Workbook `Master-SEO-Matrix.xlsx` | PASS | 23 sheet; tính lại bằng LibreOffice, 0 ô lỗi công thức |
| Production: live URL audit | PASS | run 46249429339 (mục 8) |
| Production: đối chiếu trang với bản build | PASS 46/46 | 7 pillar, 15 hub, 24 bài (mục 8) |
| Firefox, WebKit | BLOCKED | trình duyệt không có trong môi trường |
| Core Web Vitals thực địa (trang chủ, dữ liệu cấp origin) | PASS | PageSpeed 29/11 12:45 UTC: Lighthouse 100/100 desktop và mobile; người dùng thật LCP 1,3 s desktop / 1,91 s mobile, CLS 0; INP chưa đủ dữ liệu. Chưa đo riêng trang bài |
| Quét secret toàn lịch sử | NOT_RUN | |
| `factory-soak.yml`, `factory-publish-verify.yml` trên CI | NOT_RUN | sẽ đỏ vì 5 ID ở mục 10.1; không chạy để tránh run đỏ đã biết trước |

## 6. Issues và Pull Requests

| Mục | Trước | Kết quả |
|---|---|---|
| Issue #2 (refill phải tạo việc hoặc báo lỗi rõ) | mở | Đóng, hoàn thành; có bình luận bằng chứng |
| Issue #3 (kiểm thử ngữ nghĩa refill) | mở | Đóng, hoàn thành; thêm hợp đồng tĩnh cho refill workflow và khóa suite trong nhóm CI. Còn 2 kịch bản bổ sung nhỏ chưa viết (ghi trong bình luận) |
| Issue #4 (phát hiện không tiến triển, phục hồi) | mở | **Giữ mở**: đã sửa công cụ phục hồi + 3 kiểm thử; còn tầng soak đỏ vì 5 ID, vài kiểm thử, một quyết định của chủ |
| Issue #20 (Pages deploy bị hủy, bài 404 trên live) | mở | Đóng, hoàn thành: 7.118/7.118 URL trả 200 trên production; phần giám sát chuyển thành ISS-16 |
| Issue #77 (slug đ→d, 404) | mở | **Giữ mở**: còn BLG-00485, BLG-00576 chờ chủ quyết định và việc đo hợp nhất trên Search Console |
| Issue #211 | mở | Đóng (không thuộc dự án) |
| PR #212 | mở | Đóng: nội dung đã vào `main` qua #225 |
| PR #200, #83 | mở | Đóng: #200 đã được thay thế; #83 chuẩn bị HTTP 301 mà GitHub Pages không phát được |
| PR #38 | mở | Đóng: `main` đã có bản WebMCP đầy đủ hơn |
| PR #36, #35 | mở | Đóng: phần còn giá trị (banner trạng thái theme, focus bàn phím) đã vào `main` qua #225 |
| PR #27, #25 | mở | Đóng: `main` đã có nội dung hub tương ứng |
| PR #26 | mở | Đóng: thay bằng #226 (sửa qua công cụ chuẩn thay vì sửa tay `_posts`) |
| PR #225 | mới | Merged → `487b21f1` |
| PR #226 | mới | Merged → `1c1c0b38` |
| PR hồ sơ (tệp này, Master Matrix, sổ sách) | mới | xem lịch sử `git log -- reports/factory/seo-master` |

Không xóa nhánh nào. Không force push lên nhánh của người khác; nhánh làm việc chỉ được dựng lại từ `main` sau khi PR của nó đã merge.

## 7. Triển khai

| Bước | Commit | Bằng chứng |
|---|---|---|
| PR #225 — cổng chất lượng | head `157516d5` | Quality gate run 46243836439: job "Quality gate (content FAST / engine FULL)" và "Engine unit + concurrency tests (offline)" đều SUCCESS |
| PR #225 — merge | `487b21f164f714b8c2491dc949a378cabd8fbe83` | Quality gate (push) run 46246051549 SUCCESS; Factory Publish run 46246051543 SUCCESS (không có việc) |
| PR #225 — deploy | `487b21f1` | Pages run 46246051137 (#5881) SUCCESS, xong 09:15:48 UTC 29/11 |
| PR #226 — cổng chất lượng | head `c50c65f7` | Quality gate run 46246134653: cả hai job SUCCESS |
| PR #226 — merge | `1c1c0b388668662c22a5ecd0598e05a541754475` | merge 09:39:51 UTC 29/11; Quality gate (push) run 46248509729: cả hai job SUCCESS |
| PR #226 — deploy | `1c1c0b38` | Pages run 46248509393 (#5882) SUCCESS, xong 09:44:47 UTC 29/11 |
| Kiểm tra production | `1c1c0b38` | Factory liveness run 46249429339 (#72) SUCCESS, xong 09:53:20 UTC 29/11 |

PR #226 tách khỏi #225 vì cổng chất lượng verify lại mọi backup re-attest có trong PR: lô revise của cùng ID phải đi sau khi lô re-attest đã vào `main`.
Lần chạy đầu của #225 đỏ vì lý do này; đã xử lý bằng commit revert trên nhánh (không force push) rồi đưa các commit revise sang #226.

Đính chính: phần thân thông điệp commit `1c1c0b38` ghi nhầm "BLG-00615, 01548, 01561, 01687". Nhóm bài sửa đúng là BLG-00615, 00621, 01480, 01548
(BLG-01561 và 01687 chỉ được gắn lớp đính chính). Nội dung thay đổi không bị ảnh hưởng; đã ghi chú trên PR #226.

## 8. Xác minh production

**Live URL audit** — workflow chỉ-đọc `factory-liveness.yml` (`live_audit=true`, `stub_check=all`) chạy trên runner GitHub, run 46249429339, trên `1c1c0b38`:

| Hạng mục | Kết quả |
|---|---|
| URL trong sitemap production | 7.118, tất cả HTTP 200 |
| Đích liên kết nội bộ | 7.120, 0 lỗi |
| Soft-404, lỗi canonical, canonical trùng, noindex trong sitemap, trang mồ côi | 0 |
| Trang chuyển hướng trong sitemap | 0 |
| Liên kết tới trang chuyển hướng | 1 (BLG-02840, đã biết) |
| Tài nguyên (CSS, JS, ảnh) | 78, 0 lỗi |
| Trang chuyển hướng theo registry | 1.408/1.408 đạt: HTTP 200 + meta refresh 0 giây + canonical về URL mới; 0 `RETIRED`. Không phải HTTP 301 |
| Đường dẫn không ASCII (thông tin) | 483 |

**Đối chiếu 46 trang với bản build cuối** (HTML production lấy mới, so bằng `scripts/qa/prod_compare.py`): 7 pillar, 15 hub, 24 bài — 46/46 khớp về
HTTP 200, canonical tự trỏ, một H1, `<title>`, thân bài, khối "Bài viết liên quan" (4 thẻ), khối "Bài nên đọc trước" (đúng thứ tự) và tập liên kết trong `<main>`.
Đây cũng là điểm kiểm "46 trang có khối đề xuất" còn treo từ đợt 27/11.

**Dấu hiệu deploy:** `main.js` có `_focusWhenVisible`; `components.css` có quy tắc focus mới; `/tim-kiem/` có landmark mới; sitemap production trùng 100% tập URL
của bản build; trang 404 trả HTTP 404 kèm gợi ý tìm bài; URL cũ `/thue-xe/2026/09/27/gia-thue-xe-may-ien-o-ha-noi/` dẫn về URL mới. Trước khi Pages #5882 xong,
bài BLG-00870 trên production vẫn là nội dung cũ; sau đó thân bài của 5/5 bài đã sửa trùng bản build.

Bằng chứng: `qa/production-verification.json`.

## 9. Master Matrix đã tái tạo

Sinh lại bằng các công cụ sẵn có của repo trên bản build của `main` `1c1c0b38`; không tạo ma trận mới.

| Tệp | Nội dung 29/11 |
|---|---|
| `url-inventory.csv`, `inventory-summary.json` | 8.527 hàng (7.119 URL thật trong kiểm kê + 1.408 trang chuyển hướng); 0 đích liên kết hỏng |
| `MASTER_SEO_MATRIX.csv`, `autopilot/matrix-summary.json` | 8.527 hàng; KEEP 8.031 · OPTIMIZE 169 · DUPLICATE_REVIEW 127 · LEGAL_REVIEW 111 · QA_PASS 59 · BLOCKED 22 · CONTENT_UPGRADE 8 |
| `Master-SEO-Matrix.xlsx` | 23 sheet; sheet "GSC PERFORMANCE" có số thật của snapshot; 0 lỗi công thức sau khi tính lại |
| `keyword-intent-map.csv`, `pillar-topic-mapping.csv`, `internal-link-*.csv`, `cannibalization-*` | sinh lại cùng chuỗi lệnh |
| `SEO_CHECKPOINT.json`, `SEO_PROGRESS.md`, `SEO_ISSUES.csv`, `SEO_CHANGELOG.md`, `fix-log.csv`, `autopilot/batch-log.csv`, `checkpoint.json`, `wave6-changes.json` | cập nhật trạng thái, NEXT_CURSOR, HEAD production, việc chờ chủ |

Ba chỗ bộ sinh in sai thực tế đã được sửa ở nguồn:
- `build-master-xlsx.py` in "N/A — Search Console chưa kết nối" dù repo đã có snapshot thật của blog; nay đọc `gsc/gsc-snapshot.json`.
- `build-seo-master-matrix.py` gắn nhãn `OLD_URL_404_STILL_IN_GOOGLE` cho 756 URL cũ dù các URL này đã là trang chuyển hướng HTTP 200 từ 21/11; nay nhãn theo trạng thái registry.
- Cũng bộ sinh đó xếp 87 bài vào BLOCKED "evidence lệch hash" theo sổ `content-fix-blocked.csv` lập ngày 23/10, trong khi sau re-attest chỉ còn 5 ID lệch.
  Nay evidence được đối chiếu bằng đúng hai phép kiểm của `validate.py`; 74 bài chuyển sang phát hiện `CONTENT_FIX_UNBLOCKED` (có thể sửa nội dung trở lại).

`_data/seo-leads.yml` **không đổi**. Chạy lại `build-leads.py` sẽ đổi bài chủ lực ở 3 hub, trong đó hub Hà Giang mất bài "Thuê xe máy Hà Nội chạy Hà Giang nên hay không nên".
Thay đổi này ngược ưu tiên "thuê xe máy" của đợt 27/11 nên không áp dụng; chi tiết ở `leads-drift.md`.

## 10. Việc còn tồn thật sự

Cần chủ website quyết định:

1. **5 bài evidence lệch hash không có đường công cụ chuẩn** (ISS-14):
   - BLG-00484, BLG-00485, BLG-00493: bài pilot 27/9, 620–819 từ, không có liên kết nội bộ, chấm lại không đạt ngưỡng; `revise-published` không được đổi liên kết/heading nên không đưa lên ngưỡng được. Hướng đề xuất: cho phép một đường "viết lại bài đã xuất bản" có QA đầy đủ, hoặc ghi nhận ngoại lệ vào tài liệu.
   - BLG-01478, BLG-01479: evidence buộc bản nháp cũ hơn bản đã xuất bản. Cần đường re-attest riêng cho ca "byte đã xuất bản chưa từng được chấm".
   - Hệ quả: `validate --scope full` còn 7 lỗi; hai suite nặng và hai workflow audit (`factory-soak`, `factory-publish-verify`) chưa xanh được.
2. **Snapshot Search Console mới** (ISS-19, mục 11).
3. **Hàng đợi 92 < 100** (ISS-15): cần chủ đề mới thật ngoài vùng thương mại; lần refill kế tiếp sẽ báo `NEEDS_TOPIC_EXPANSION`.
4. **Hai URL baseline đ→d chưa di trú** (Issue #77): BLG-00485 (cùng ca mục 1), BLG-00576 (slug đúng trùng BLG-00045).
5. **3 hub lệch `build-leads.py`** (ISS-17) và **227 nhánh remote hết vai trò** (ISS-18, `audits/branches.csv`; `feat/slug-retire-r01..r03` tuyệt đối không merge lại).
6. **Giám sát deploy** (ISS-16): chưa có bước nào so SHA Pages đã deploy với `main`; `quality-gate.yml` không chạy khi PR chỉ đổi `assets/**`.

Việc nội dung cho các lô sau (không cần quyết định mới):

7. **9 bài còn trích Thông tư 35/2024/TT-BGTVT trong thân bài** (BLG-00614, 00615, 00616, 00618, 00619, 00620, 00621, 00622, 01480). Các bài này đang hiển thị lớp đính chính `TT_SAT_HACH` nên người đọc thấy thông tin đúng; sửa gốc cần đối chiếu văn bản rồi chạy `revise-published`.
8. **113 bài pháp lý rủi ro cao chưa đối chiếu văn bản** (`LEGAL_CLAIMS_UNVERIFIED` trong Master Matrix).
9. **74 bài `CONTENT_FIX_UNBLOCKED`**: từng bị chặn sửa vì evidence lệch, nay evidence nguyên vẹn; rà lại phần cần sửa ghi trong `content-fix-blocked.csv`.
10. **483 URL legacy không ASCII** (`/kinh nghiệm/…`, `/chia sẻ/…`, `/du lịch/…`): đang được index; đổi URL cần trang chuyển hướng như đợt đ→d.
11. **466 bài chưa có liên kết nội bộ trong thân bài nguồn** (lô L2 trở đi).
12. **Nút gọi nhanh nổi chỉ hiện dưới 768px**: ở tablet/desktop, trang bài chỉ có CTA cuối bài. Là thiết kế hiện hành; nêu để chủ website cân nhắc.

Kiểm thử chưa chạy:

13. Firefox, WebKit (BLOCKED); quét secret toàn lịch sử (NOT_RUN); Core Web Vitals thực địa mới đo ở trang chủ, chưa đo riêng trang bài và chưa có INP; `factory-soak.yml`, `factory-publish-verify.yml` (NOT_RUN, phụ thuộc mục 1).

## 11. Search Console (làm cuối theo chỉ đạo)

- **Dữ liệu đang dùng:** snapshot thật của property `https://blog.thuexemaynguyentu.com/` lấy ngày 17/11/2026, kỳ 08/10–15/11/2026: 1.967 lượt nhấp, 105.973 lượt hiển thị, CTR 1,86%, vị trí trung bình 7,8
  (28 ngày gần nhất của kỳ: 1.791 lượt nhấp, 97.432 lượt hiển thị). Trong Master Matrix: 3.272 URL thật và 756 URL cũ có dữ liệu; 3.847 URL thật ghi `NO_GSC_DATA`.
- **Điều đã dùng từ dữ liệu này:** chọn 18 bài lô B01; sửa gốc hai bài nhiều lượt hiển thị nhất mà trước đó bị khóa sửa:
  BLG-00614 (1.153 lượt hiển thị, vị trí trung bình 16,7, 2 lượt nhấp trong kỳ) và BLG-00870, trang chủ lực của cụm "xe 50cc có cần bằng lái không"
  (1.074 lượt hiển thị, vị trí trung bình 21,9, 0 lượt nhấp).
- **Truy vấn thương mại:** trong 2.178 truy vấn mà Search Console cho xem (13.321 lượt hiển thị, 101 lượt nhấp; Google ẩn các truy vấn hiếm nên nhỏ hơn tổng),
  có 71 truy vấn chứa chữ "thuê" (tính cả gõ không dấu): 459 lượt hiển thị và 35 lượt nhấp. Tức nhóm này chỉ chiếm 3,4% lượt hiển thị nhìn thấy được
  nhưng mang về 35/101 lượt nhấp nhìn thấy được (CTR 7,6%): blog được tìm thấy chủ yếu qua truy vấn thông tin, còn truy vấn thuê xe ít nhưng nhấp nhiều.
- **Snapshot mới sau 15/11: BLOCKED.** Kiểm tra ngày 29/11:
  - Connector Console GSC đang bật 4 property khác, không có blog.
  - OpenRush chưa kết nối gì; OpenSEO chưa liên kết tài khoản Google.
  - zaDojo: tài khoản Google đã liên kết thấy property `https://blog.thuexemaynguyentu.com/` (quyền siteOwner), nhưng muốn đọc phải tạo một project riêng cho blog, tính vào giới hạn số website của gói. Không tự tạo vì có thể ảnh hưởng project đang dùng.
- **Hệ quả:** chưa đo được tác động của việc khôi phục 1.408 trang chuyển hướng (21/11) và của các sửa đổi hôm nay; chưa có báo cáo lập chỉ mục từ Search Console. Không có số liệu nào trong báo cáo này được suy diễn thay cho dữ liệu thiếu.

## 12. Backup và điểm hoàn tác

- Điểm hoàn tác toàn cục: `main` trước chiến dịch = `2c179803`. Hoàn tác từng PR bằng `git revert` commit squash tương ứng (`487b21f1`, `1c1c0b38`).
- Từng lô dữ liệu có sao lưu byte-exact và lệnh `rollback` của chính công cụ:
  `reports/qa-audit/reattest/reattest-20261129-R18.json`, `…-R19.json`;
  `reports/qa-audit/revise/revise-20261129-legal-*.json` (5 tệp), `revise-20261118-seo-b01.json`;
  `reports/qa-audit/links/links-20261129-p48.json`; `reports/qa-audit/matrix-sync/matrix-sync-20261129-s02.json`;
  `reports/factory/draft-archive/20261129/index.json`.
- Không xóa lịch sử, backup, evidence QA hay nội dung đã xuất bản. Không sửa tay `checkpoint`, matrix hay `data/qa`.

## 13. Tệp trong thư mục này

- `seo-audit-summary.json`, `seo-audit-issues.csv`, `url-status.csv` — kiểm toán SEO toàn site.
- `qa/` — batch trình duyệt, chức năng, axe-core, cổng trên bản build, `production-verification.json`.
- `audits/` — 8 báo cáo rà Issues/PR/nhánh/factory (bước chỉ-đọc đầu chiến dịch) và `branches.csv`.
- `refill-batch-rejected.md` — 36 chủ đề bị loại và bài đã có tương ứng.
- `leads-drift.md` — 3 hub lệch đầu ra `build-leads.py`.
- Công cụ tái lập: `scripts/qa/` (`site_index.py`, `seo_audit.py`, `batch_qa.cjs`, `functional_qa.cjs`, `axe_scan.cjs`, `prod_compare.py`).
