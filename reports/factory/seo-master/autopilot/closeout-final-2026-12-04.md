# Nghiệm thu cuối và đóng Autopilot SEO (04/12/2026)

**Kết luận:** việc trong phạm vi được phép đã xong và đã lên production. Autopilot của chiến dịch này kết thúc, checkpoint khóa (`SEO_CHECKPOINT.json` → `status: CLOSED`). Còn lại **44 mục cần chủ quyết định** (trường khóa, viết lại, gộp bài, số liệu kinh doanh, chính sách), ghi riêng ở [`owner-decisions-final-2026-12-04.md`](owner-decisions-final-2026-12-04.md); autopilot không xử lý mục nào trong đó.

## 1. Phát hành và production

| Mốc | SHA trên `main` | Bằng chứng |
|---|---|---|
| PR #233 (lô 1–21) | `daf27b24` | Quality gate push 47307312911, Pages 47307311262, Factory soak 47307375610, Factory publish verify (FULL) 47307380398, Production watchdog 47310446537: tất cả SUCCESS |
| PR #234 (22 bài nối tiếp, lô 22) | `be1ff826` | Trên PR: Quality gate + Engine tests 47314876895 SUCCESS. Trên `main`: Quality gate push 47319550105 SUCCESS (content FAST + Engine tests), Pages build and deployment 47319548594 SUCCESS, deployment github-pages 8283666931 |
| Hồ sơ đóng (PR này) | xem SEO_CHECKPOINT | Chỉ đổi `reports/factory/**` (ngoài paths của Quality gate theo thiết kế) |

- **Production SHA = `main`**: deployment github-pages mới nhất trỏ `be1ff8260aa7fa1099a511e6e372114389e56c97` đúng đầu `main` sau khi merge PR #234.
- **PR #233 trên production**: 346/346 bài đổi trong PR khớp bản dựng cục bộ (HTTP 200, canonical tự trỏ, một H1, title, thân bài, liên kết trong `<main>`, 0 khối đính chính).
- **PR #234 trên production**: 22/22 bài khớp bản dựng cục bộ theo cùng tiêu chí.
- **10 bài legacy REVIEW trên production**: 10/10 HTTP 200, 53 liên kết thân bài, khớp bản dựng.

## 2. 22 bản sửa còn lại (SEO-FOLLOWUP-233)

Nguồn: `followup-after-pr233-2026-12-04.json` (51 sửa) → rà lại trên văn bản `main` `daf27b24` → bản áp `followup-233-applied-2026-12-04.json` (50 sửa, 22 bài). `revise-published.py plan` lần đầu 17/22 (5 REGRESSION do `word_count` ±15% và đoạn >160 từ); rút gọn mệnh đề phụ, giữ nguyên ý pháp lý, **không hạ chuẩn**; plan lại 22/22, `apply` lô `revise-20261204-seo-followup`, `verify` chấm lại độc lập 22/22. Không đổi title, meta description, heading, permalink, canonical hay tập liên kết (công cụ khóa).

## 3. Đối chiếu 6.340 / 6.350 bài trong QA liên kết nội bộ

Chi tiết: [`iss08-reconcile-6340-6350-2026-12-04.json`](iss08-reconcile-6340-6350-2026-12-04.json).

| Báo cáo | Tập bài | Đơn vị đếm | Tổng | Bài 0 liên kết |
|---|---|---|---|---|
| `qa-iss08-post-body-2026-12-04.json` (lô 20) | 6.350 (mọi file `_posts`) | trang đích khác nhau mỗi bài | 30.667 | 0 |
| `qa-final-2026-12-04.json` → `iss08_regression` | 6.340 (matrix PUBLISHED 5.867 + EXISTING 473) | thẻ `<a>` hợp lệ | 32.131 | 0 |

- Chênh **10 bài** = 10 hàng matrix `REVIEW` legacy (BLG-00005, 00017, 00018, 00053, 00227, 00228, 00410, 00411, 00423, 00424) có file trong `_posts`, đang sống; bộ kiểm hồi quy chỉ lọc PUBLISHED + EXISTING nên bỏ qua chúng.
- Chênh **tổng liên kết** do khác đơn vị. Đếm lại trên cùng bản dựng cho đúng cả hai số: 30.667 (đích khác nhau, 6.350 bài) và 30.142 + 1.989 = 32.131 (thẻ `<a>`, 6.340 bài); tổng thẻ `<a>` trên 6.350 bài là 32.184.
- Cả hai cách đếm: **0 bài không có liên kết thân bài**. ISS-08 giữ `DONE`, không sửa bài nào, không làm lại liên kết toàn site.

## 4. Đồng bộ hồ sơ

- **batch-log**: +339 hàng `DEPLOYED` (317 `PR233-DEPLOY` SHA `daf27b24`, 22 `PR234-DEPLOY` SHA `be1ff826`) cho đúng các bài đã kiểm trên production; hàng gốc giữ nguyên.
- **Master SEO Matrix** (CSV + Excel 25 sheet): 8.562 hàng; MONITORING 7.709, DEPLOYED 505, QA_PASS 328, BLOCKED 16, OWNER_REVIEW 4, **TODO 0**. 280/328 hàng QA_PASS có SHA trong lịch sử `main`; 48 hàng (B01, L1) ghi SHA nhánh trước squash merge (nội dung đã vào `main` qua PR #212, deploy 29/11), giữ nguyên.
- **SEO_ISSUES**: ISS-03 → `DONE_MONITORING`; SEO-FOLLOWUP-233 → `DONE_MONITORING`; SEO-BLOCKED-RECHECK-10 → `BLOCKED_OWNER` (cả 16 ID nằm trong hồ sơ chủ); ISS-08 thêm bằng chứng đối chiếu; SEO-OWNER-2026-12-04 trỏ hồ sơ chủ cuối.
- **SEO_PROGRESS**: mục "Đóng chiến dịch". **SEO_CHECKPOINT**: khóa.

## 5. QA cục bộ trên HEAD của PR #234

`validate.py --scope chunk` và `--scope full` 0 lỗi; Jekyll build 8.563 HTML; `check-built-links.py` PASS; FAQ 0 lỗi; `check-slug-redirects.py` OK (1.408 dòng registry, 0 đã gỡ); `check-site-urls.py` OK; `build-price-notices.py --check` OK; `run-tests.py --suites ci` 47/47 PASS (1.074 s); gitleaks trên các commit mới: không có leak. Không audit lại toàn site, không làm lại bài đã PASS.

## 6. Ràng buộc đã giữ

Không viết bài mới; không đổi title, meta description, homepage, URL, permalink, canonical; không gộp, xóa, chuyển hướng bài; giữ 1.408 trang chuyển hướng (HTTP 200 + meta refresh 0 s + canonical, không phải HTTP 301) và hai ngoại lệ URL đã duyệt (BLG-00485, BLG-00576); không sửa tay evidence, matrix nhà máy hay `_posts`; không xóa nhánh; không đổi quyền hay lịch workflow; không dùng dịch vụ trả phí.

## 7. Lịch lặp của chiến dịch

Không có lịch lặp nào của chiến dịch này đang bật: không có cron trong phiên, không có scheduled task nào gắn với repo blog. Scheduled task duy nhất đang bật của tài khoản thuộc dự án khác và **không bị động tới**. Workflow cron của repo (publisher, watchdog) là hạ tầng nhà máy, không thuộc chiến dịch, giữ nguyên.

## 8. Việc còn lại (không thuộc quyền autopilot)

- 44 mục chủ quyết định: [`owner-decisions-final-2026-12-04.md`](owner-decisions-final-2026-12-04.md) / `.csv` (cột `owner_decision` để chủ ghi).
- 10 hàng legacy REVIEW: phân loại sẵn trong `reports/factory/review-pairs.md` (4 cặp SAFE_DISTINCT chờ duyệt chuyển EXISTING, cặp BLG-00227/00228 chờ chọn bài chính).
- Theo dõi GSC 28 ngày từ 04/12/2026 cho các bài DEPLOYED; ISS-06 (yêu cầu lập chỉ mục) chỉ làm được trong giao diện Search Console.
