# Audit Issue #20 — "Pages deploy liên tục bị hủy; bài PUBLISHED vẫn 404 trên live"

- Phạm vi: `thuexemayhanoi/blog`, nhánh `main` = `2c1798039a7dea89bd976c2ab18887ce9a514543` (`git rev-parse origin/main HEAD` trùng nhau).
- Chế độ: CHỈ ĐỌC. Không sửa tệp tracked, không commit/push, không ghi lên GitHub. `git status --short` sau audit: 0 dòng.
- Thời điểm dữ liệu: GitHub Actions đọc ngày 2026-11-28/29 (UTC). Run Pages mới nhất là #5880 (2026-11-27T21:02:58Z); các run cron sau đó (watchdog 2026-11-28T23:10Z) vẫn chạy trên `2c179803`, tức `main` không có commit mới hơn.
- Host production không gọi được từ container này: mọi dữ kiện "live hiện tại" ghi **NOT_VERIFIED**; bằng chứng live lấy từ báo cáo máy sinh đã commit trong repo.
- GSC: không phần nào của audit này cần Google Search Console. Việc đối chiếu index trên GSC (nếu có quyền) xếp CUỐI chiến dịch theo chỉ đạo của chủ website; không phải điều kiện đóng Issue #20.

## 1. Kết luận ngắn

1. **Lỗi gốc của Issue #20 (bài PUBLISHED trả 404 vì Pages chưa deploy) KHÔNG còn tồn tại ở trạng thái hiện tại.** Commit `d55579f6` (BLG-02481, BLG-02482) được deploy bởi run Pages #3871 lúc 2026-10-12T17:56:13Z, tức 4 phút sau khi issue được mở (17:52:04Z). Audit live 2026-10-24 ghi cả hai URL HTTP 200 và có trong sitemap. HEAD hiện tại của `main` có run Pages SUCCESS (#5880, job `deploy` success 21:02:56Z).
2. **Cơ chế gây ra sự cố vẫn còn nguyên**: Pages dùng cơ chế built-in theo nhánh (`dynamic/pages/pages-build-deployment`), mỗi push lên `main` tạo một run và hủy run đang chạy. 4.654/5.880 run (79,1%) bị hủy; toàn bộ 4.654 lần hủy đều do push mới hơn thay thế. Không push nào bị bỏ sót vĩnh viễn (0/5.880), nhưng trong đợt cao điểm 13–21/10 thời gian chờ deploy có trung vị 29,7 phút, p95 111,8 phút, tối đa 161 phút.
3. **Mức độ hiện nay thấp** vì (a) build Pages đã giảm từ 10–18 phút xuống khoảng 4–6 phút, (b) nhịp push tháng 11 thưa. Mô phỏng lại nhịp push 13–21/10 với build 5,5 phút vẫn cho p90 35 phút, tối đa 126 phút, nên khi chạy đa writer liên tục hiện tượng sẽ lặp lại ở mức nhẹ hơn.
4. **Không có thành phần nào trong repo tự phát hiện "CI xanh nhưng production không tiến"**: hai watchdog chỉ đọc state trong repo; publisher kết thúc ngay sau khi push; `confirm` của writer chỉ đọc matrix; audit live chỉ chạy tay và không đối chiếu với tập URL PUBLISHED của repo.
5. Issue #20 có thể đóng sau một lượt kiểm live trên HEAD hiện tại (workflow chuẩn `factory-liveness.yml`, `live_audit=true`) và một lần chủ site mở thử bài trên điện thoại (tiêu chí nghiệm thu thứ ba của issue).

## 2. Issue #20 — nội dung và đối chiếu

Nguồn: `mcp__github__issue_read` (get, get_comments). Trạng thái `open`, tạo 2026-10-12T17:52:04Z, `updated_at` bằng `created_at`, 0 bình luận, không PR liên kết.

| Điều issue nêu | Đối chiếu | Kết quả |
|---|---|---|
| Run Pages bị hủy nối tiếp ở `d55579f6`, `e64aa054`, `127b8407`, `7bb0d182` | #3864 (`d55579f6`), #3865 (`e64aa054`), #3867 (`127b8407`), #3868 (`7bb0d182`) đều `cancelled` | Đúng |
| Lần SUCCESS gần nhất trước đợt dồn: run 38272405688 (12/10 15:44 UTC) | #3851, id 38272405688, `a659b1ed`, hoàn tất 15:55:59Z | Đúng |
| BLG-02481/02482 trả 404 sau publish | Từ 15:55:59Z tới 17:56:13Z không có deploy nào thành công (2 giờ, 19 run bị hủy); `d55579f6` push lúc 17:29:45Z | Phù hợp với dữ liệu run (404 lúc đó không kiểm lại được) |
| Nghiệm thu 1: Pages `success` trên SHA có bài | #3871, id 38286259510, `9e648611` (hậu duệ của `d55579f6`: `git merge-base --is-ancestor d55579f6 9e648611` thành công), hoàn tất 17:56:13Z | ĐẠT |
| Nghiệm thu 2: hai URL HTTP 200 và có trong sitemap | `reports/factory/seo-master/live-inventory-baseline-20261024.csv:2600` và `:2610` (status 200); `live-sitemap-baseline-20261024.txt:4424` và `:4434`. Nguồn: run 40099351054 (`factory-liveness` live_audit) trên `f40b17c`, 2026-10-24T13:44Z | ĐẠT tại 2026-10-24 |
| Nghiệm thu 3: thử ít nhất một URL bài hiện tại trên điện thoại | Không có bằng chứng trong repo/issue | NOT_VERIFIED (việc của chủ site) |

Bằng chứng live bổ sung đã commit:
- 2026-10-24: 6.923/6.923 URL sitemap HTTP 200 (`live-baseline-summary-20261024.json`). Đối chiếu matrix tại `f40b17c` với sitemap live: 5.664/5.664 hàng PUBLISHED và 473/473 hàng EXISTING đều có mặt (50 hàng khớp theo dạng permalink `/cm/YYYY-MM-DD/slug/`, đúng hiện tượng lệch matrix đã ghi ở AGENTS.md mục Slug/URL).
- 2026-10-30: run 40995672844, 6.980/6.980 URL HTTP 200, 0 link hỏng (`docs/PRODUCTION-LOG-2026-10.md:27`).
- 2026-10-31: run 41173363657, bước crawl success (số liệu không được ghi vào repo).
- 2026-11-27: `reports/factory/seo-master/batch-2026-11-27.md` ghi sitemap production 7.117 URL gồm 6.319 bài, bằng đúng số tệp `_posts` tại `76f98b32` (`git ls-tree --name-only 76f98b32 _posts/ | wc -l` = 6319).
- Sau đó còn 2 commit: `68e0c056` (BLG-06413, run #5879 success) và `2c179803` (run #5880 success). URL live của BLG-06413: NOT_VERIFIED.

## 3. Cách repo deploy Pages

- Workflow `pages-build-deployment`, id 357177961, path `dynamic/pages/pages-build-deployment`, event `dynamic`: cơ chế built-in "Deploy from a branch" của GitHub, không phải workflow tùy biến.
- Job của mỗi run: `build` (image `ghcr.io/actions/jekyll-build-pages:v1.0.13`), `report-build-status`, `deploy`.
- `.github/workflows/` trên `main` có đúng 8 tệp, không tệp nào dùng `deploy-pages`, `upload-pages-artifact`, `configure-pages`, `pages: write` (grep 0 kết quả).
- Tài liệu khóa lựa chọn này: `docs/factory-workflow-contract.md:56-57` ("Pages deploy bằng cơ chế built-in của GitHub (branch main), không cần workflow riêng") và `docs/TURBO-WRITER-RUNBOOK.md:69` ("Không sửa cấu hình Pages built-in hoặc tự tạo workflow deploy khác").
- Commit của publisher (GITHUB_TOKEN) VẪN kích hoạt Pages: 1.599 run có actor `github-pages[bot]`, ví dụ #5879 cho `68e0c056`.
- Run #5880 (HEAD): `Build with Jekyll` 20:57:46 → 21:02:20Z (4 phút 34 giây), `Deploy to GitHub Pages` 21:02:41 → 21:02:56Z, cả ba job success.

## 4. Phân tích lịch sử run Pages (đủ 5.880/5.880 run)

Cách lấy: `actions_list list_workflow_runs` cho workflow 357177961, `perPage=100`, trang 1–59 (kết quả lưu ra tệp, phân tích bằng Python). Kiểm chéo bằng bộ lọc: `status=success` → 1.145, `status=failure` → 81 (bộ lọc `cancelled`/`completed` bị API chặn trần ở 2.500 nên không dùng làm tổng). Đối chiếu SHA với `git log origin/main --first-parent` (5.870 commit): 100% `head_sha` của run nằm trên first-parent của `main`.

Dữ liệu và script tái lập: `<scratchpad>/audit/pages-tools/` (`runs3.json`, `an1.py` … `an4.py`).

### 4.1 Tổng quan

| Phạm vi | Success | Cancelled | Failure | Tổng | Tỷ lệ success |
|---|---:|---:|---:|---:|---:|
| Toàn bộ (13/09 → 27/11) | 1.145 | 4.654 | 81 | 5.880 | 19,5% |
| Tháng 9 | 497 | 1.686 | 80 | 2.263 | 22,0% |
| Tháng 10 | 623 | 2.949 | 1 | 3.573 | 17,4% |
| Tháng 11 | 25 | 19 | 0 | 44 | 56,8% |
| Kỷ nguyên factory (từ 27/09) | 929 | 3.753 | 1 | 4.683 | 19,8% |

- Mọi run đều `run_attempt=1` (chưa từng có re-run).
- 80/81 failure thuộc giai đoạn sửa theme 13–16/09. Failure duy nhất sau đó: #2994 (`bfd84dbd`, 2026-10-07T15:06Z, commit docs); log job không còn (API trả 0 job); push kế tiếp 15 phút sau deploy thành công.
- Bản chất lần hủy: 4.645/4.654 run bị hủy trong 0–180 giây sau khi run kế tiếp được tạo (trung vị 5 giây); 8 run bị hủy sau ~5 phút; 1 run (#5576) bị hủy 12 giây trước khi run kế xuất hiện trong API. Không có lần hủy nào xảy ra khi không có push mới hơn. "Cancelled" ở đây là hành vi concurrency của Pages, không phải lỗi build.

### 4.2 Sau mỗi đợt push, commit cuối có được deploy không

Định nghĩa: "đỉnh đợt" là run mà sau đó không có push nào trong X phút.

| Ngưỡng lặng X (từ 27/09) | Số đợt | Đỉnh success | Đỉnh không success |
|---|---:|---:|---|
| 15 phút | 353 | 350 | #2994 failure; #5052 cancelled (chạy 16,8 phút rồi bị push kế hủy); #5576 cancelled |
| 30 phút | 223 | 222 | #5576 cancelled |
| 60 phút | 145 | 145 | không có |

- Mọi push đều được một run success phủ về sau: 0/5.880 push không có deploy bao trùm. 1.140/1.140 commit publisher từ 27/09 đều đã được deploy (246 bằng chính run của nó, 894 bằng run của commit sau).
- Ngoại lệ đáng chú ý, #5576 (`ac1cd940`, 2026-10-25, PR #94 di trú slug lô 03): bước `Build with Jekyll` chạy 03:48:49 → 04:36:56Z (48 phút, bình thường khi đó là 9–11 phút) rồi bị hủy khi có push #5577. Trong 51 phút đó đỉnh `main` không được deploy và không thành phần nào cảnh báo.
- Ngoại lệ thứ hai, #5493 (`4f61156e`, 2026-10-22): job `deploy` xếp hàng 13:31:53 → 14:08:47Z (37 phút) rồi chạy 28 giây. `updated_at` của run này là 15:14:02Z nên con số 127 phút trong bảng 4.3 là cận trên; thời gian thật từ push #5492 tới deploy xong là khoảng 63 phút.
- Trạng thái hiện tại: run success mới nhất #5880 có `head_sha` = `2c179803` = đỉnh `main`. Sản phẩm của repo đã được deploy đầy đủ theo dữ liệu Actions.

### 4.3 Độ trễ từ push tới lần deploy đầu tiên bao trùm (phút, theo `updated_at` của run success)

| Giai đoạn | Số push | Trung vị | p90 | p95 | p99 | Tối đa | Số push chờ > 60 phút |
|---|---:|---:|---:|---:|---:|---:|---:|
| 13–21/09 (sửa theme, có chuỗi failure) | 1.197 | 5,2 | 677,0 | 786,9 | 805,9 | 808,5 | 188 |
| 27/09–06/10 | 1.575 | 3,9 | 7,4 | 10,7 | 20,8 | 35,5 | 0 |
| 07–12/10 (trước issue) | 1.112 | 13,4 | 52,1 | 69,2 | 93,2 | 106,7 | 89 |
| 13–21/10 (sau issue, cao điểm) | 1.607 | 29,7 | 90,1 | 111,8 | 145,6 | 161,2 | 389 |
| 22/10–01/11 | 364 | 12,3 | 27,7 | 31,2 | 52,0 | 127,4 (cận trên, xem #5493) | 3 |
| 16–27/11 | 25 | 5,5 | 7,3 | 8,6 | 9,1 | 9,1 | 0 |

Các cửa sổ "đói deploy" dài nhất của kỷ nguyên factory:
- #5256 → #5364, 2026-10-20 09:21 → 12:02Z: 161 phút, 108 run bị hủy liên tiếp.
- #4760 → #4795, 2026-10-16 00:19 → 02:54Z: 155 phút, 35 run bị hủy.
- #4800 → #4867, 2026-10-16 03:21 → 05:40Z: 139 phút, 67 run bị hủy.
- #4444 → #4523, 2026-10-15 09:14 → 11:12Z: 119 phút, 79 run bị hủy.
- Cửa sổ của chính Issue #20: #3851 → #3871, 2026-10-12 15:56 → 17:56Z: 120 phút, 19 run bị hủy.

Như vậy sau khi issue được mở, hiện tượng còn nặng hơn trong 9 ngày (13–21/10) rồi mới giảm.

### 4.4 Vì sao bị hủy hàng loạt

- Nhịp push cao điểm 13–21/10: khoảng cách giữa hai push có trung vị 1,2 phút, p75 3,7 phút, p90 11,1 phút; chỉ 18% khoảng cách ≥ 5,5 phút và 10% ≥ 11 phút.
- Thành phần push cao điểm (1.607 push): 469 commit publisher, 428 push draft, 387 commit lease `writer-claim`, 241 commit refill, 71 khác, 9 extract-rows, 2 nudge. Mỗi lô bài tạo ít nhất 3 push (lease, draft, publish) và mỗi push hủy build đang chạy.
- Chỉ 44/469 (9%) commit publisher cao điểm được deploy bằng chính run của nó; 0/428 push draft (publisher commit ngay sau đó).
- Thời lượng run success theo tuần (trung vị): W40 2,9 phút → W41 5,7 → W42 9,9 → W43 11,2 → W44 10,8 → W47 5,2 → W48 5,1. Build chậm dần theo số bài là nguyên nhân làm tháng 10 xấu đi; tối ưu template (`reports/factory/seo-master/build-performance.md` mục 4 và 6) đưa về khoảng 5 phút.
- Vượt giới hạn mềm của GitHub: 185 giờ có hơn 10 run Pages khởi tạo trong một giờ (70 giờ tính từ 13/10, tối đa 50 run/giờ); từ 01/11: 0 giờ. Tài liệu GitHub Pages limits: "soft limit of 10 builds per hour" (không áp dụng nếu build bằng workflow tùy biến).

### 4.5 Mô phỏng: nhịp push cũ với thời gian build hiện tại

Phát lại đúng mốc thời gian push, mỗi push hủy build đang chạy, build + deploy cố định B phút.

| Kịch bản (13–21/10, 1.607 push) | Run success | Trung vị | p90 | p99 | Tối đa | Push chờ > 60 phút |
|---|---:|---:|---:|---:|---:|---:|
| Thực tế | 148 | 29,7 | 90,1 | 145,6 | 161,2 | 389 |
| Mô phỏng B = 11 phút (hiệu chỉnh, khớp thực tế) | 165 | 29,0 | 98,7 | 144,6 | 153,8 | 392 |
| Mô phỏng B = 7 phút | 229 | 14,1 | 55,2 | 118,4 | 130,2 | 138 |
| Mô phỏng B = 5,5 phút (mức tháng 11) | 294 | 8,1 | 35,5 | 98,5 | 125,6 | 49 |
| Mô phỏng B = 4,5 phút | 353 | 6,1 | 18,1 | 37,1 | 58,6 | 0 |

Kết luận: giảm thời gian build là đòn bẩy chính và đã có tác dụng, nhưng ở nhịp đa writer liên tục, với build khoảng 5,5 phút vẫn còn các cửa sổ 1–2 giờ không có deploy.

## 5. Thành phần nào phát hiện "CI xanh nhưng production không tiến"

| Thành phần | Thực tế đọc được | Phát hiện trễ Pages |
|---|---|---|
| `scripts/factory/watchdog.py` | Chỉ transaction/lock/checkpoint/matrix (dòng 14–28, 123–250) | Không |
| `scripts/factory/production-watchdog.py` | `last_valid_progress` (dòng 115–166) chỉ lấy checkpoint, txn PUBLISHED, writer-claims, QA evidence. Guard `build_deploy_active` (dòng 63, 224–226) đọc `data/state/deploy-active.json`, tệp này không tồn tại và không mã nào ghi (grep: chỉ có script và `tests/test_production_watchdog.py:298`) | Không; guard deploy là guard chết |
| `.github/workflows/production-watchdog.yml` | Chạy `production-watchdog.py --dry-run`, `contents: read` | Không |
| `.github/workflows/factory-publish.yml` | Kết thúc ở "Assert clean factory state" (dòng 214–224); không bước nào đọc trạng thái Pages | Không |
| `scripts/factory/publisher-push.py` | In `BLOG_PUBLISHER_PUSH {...head...}` sau push (dòng 209–213) | Không |
| `scripts/factory/writer-session.py confirm` | Trả PUBLISHED/REPAIR/PENDING theo matrix trên `origin/main` (dòng 916–980); grep `pages|live|deploy|urlopen` = 0 kết quả | Không |
| `.github/workflows/quality-gate.yml` | Build Jekyll trên runner riêng ở mode FULL: chứng minh build được, không chứng minh đã deploy | Không |
| `.github/workflows/factory-liveness.yml` + `scripts/seo/live-url-audit.py` | Chỉ `workflow_dispatch`, `live_audit=true`: crawl theo sitemap LIVE; không đối chiếu với `_posts`/matrix (grep `_posts|content-matrix|PUBLISHED` trong script = 0 kết quả liên quan) | Chỉ gián tiếp và chạy tay; run gần nhất #71 ngày 2026-10-31 |
| `scripts/factory/validate.py` mục `live_sitemap` (dòng 199–228) | Opt-in `FACTORY_LIVE_SITEMAP=1`, scope full: kiểm URL legacy (`inv_urls`) có trong sitemap live và sitemap không có URL lạ; KHÔNG kiểm hàng factory PUBLISHED có mặt trên live | Không cho bài factory |

Bộ test liên quan trong baseline đều PASS: `test_hardening`, `test_watchdog`, `test_workflow_syntax`, `test_production_watchdog`, `test_live_url_audit` (`run-tests-all-baseline.log` dòng 4, 6, 10, 14, 32). `TESTS_EXIT=1` của baseline đến từ suite khác, ngoài phạm vi này.

Quan sát thêm về cron (đo từ lịch sử run, không đề xuất đổi tần suất):
- `production-watchdog.yml` khai `*/30 * * * *` nhưng 100 run gần nhất trải 28,0 ngày: khoảng cách trung vị 422 phút, nhỏ nhất 202, lớn nhất 702; đạt 7,4% số lần khai báo.
- `factory-publish.yml` khai `17,47 * * * *`: 97 run schedule trong 27,5 ngày, khoảng cách trung vị 424 phút, lớn nhất 715; đạt 7,3%.
- Hệ quả: "cron phục hồi backlog mỗi 30 phút" thực tế là mỗi 3,5–12 giờ; mọi cơ chế phát hiện gắn vào cron đều có độ trễ cỡ đó.

## 6. Tài liệu có mô tả cách giảm thiểu không

Có, ở mức quy tắc:
- AGENTS.md quy tắc 10: chỉ tuyên bố xong khi Pages deploy SUCCESS + URL live 200.
- `docs/TURBO-WRITER-RUNBOOK.md:67-69`: 10 bài một commit để giảm build; không tuyên bố live trước khi Pages SUCCESS trên đúng commit; không tự tạo workflow deploy.
- `docs/AI-WRITER-QUICKSTART.md:99,152`, `docs/CONTINUOUS-WRITER.md:85`, `docs/PROC-PUBLISH.md:144-145`, `docs/SEO-MASTER.md:107,113-114`.
- `reports/factory/seo-master/build-performance.md`: đo và giảm thời gian build; ghi rõ hàng đợi deploy là hành vi của GitHub.
- `reports/factory/seo-master/deployment-verification.md:135`: ghi chú run `cancelled` không phải lỗi.

Còn thiếu:
- `docs/RECOVERY.md:100-102` ("Bài đã push nhưng Pages build lỗi") chỉ nói về lỗi build. Không có hướng dẫn cho build treo (#5576), deploy xếp hàng (#5493), đỉnh `main` bị failure (#2994), cũng không nói ai kiểm và kiểm bằng gì.
- Không tài liệu nào nói writer chỉ có git (không có API) kiểm trạng thái Pages bằng cách nào.
- Tài liệu vẫn nói cron 30 phút như thể được đảm bảo.

## 7. Điều kiện để đóng Issue #20

1. Chạy `factory-liveness.yml` với `live_audit=true` trên HEAD hiện tại (đường chuẩn, read-only, chạy trên runner GitHub vì container agent không gọi được production). Kỳ vọng: số URL sitemap ≥ 7.117, toàn bộ HTTP 200, có URL BLG-06413 `/thue-xe/2026/11/27/app-thue-xe-may-ha-noi-tim-xe-tu-lai-va-kiem-tra-truoc-khi-dat/`.
2. Chủ site mở một bài mới trên điện thoại (tiêu chí thứ ba của issue).
3. Ghi bình luận bằng chứng vào #20: run #3871 (38286259510), baseline live 2026-10-24 (run 40099351054), run 40995672844, run #5880 (46067082678) trên `2c179803`, kết quả bước 1; rồi đóng với `state_reason=completed`.
4. Phần "cơ chế vẫn còn" nên chuyển thành việc theo dõi riêng (PAGES-02, PAGES-03) thay vì giữ issue P1 mở.

Các bước 1–3 đều là thao tác ghi lên GitHub nên không làm trong lượt chỉ đọc này.

## 8. Gia cố phía repo được chứng minh là hợp lý (không thêm publisher, không đổi tần suất cron)

1. **Probe "deploy freshness" chỉ đọc (PAGES-02).** Script stdlib gọi REST API của chính GitHub (không vi phạm quy tắc 8 "không gọi host ngoài GitHub"): lấy 20 run mới nhất của `pages-build-deployment`, so `head_sha` của run success mới nhất với đỉnh `main`, tuổi của đỉnh, trạng thái run đỉnh (in_progress quá 30 phút, failure). Gắn làm một bước trong `factory-liveness.yml` (chạy tay, fail-closed) và có thể thêm một bước cảnh báo trong `production-watchdog.yml` (cron sẵn có). Cần `permissions: actions: read`, cập nhật `docs/factory-workflow-contract.md` và test hợp đồng (`test_hardening.py` khóa `CURRENT_WORKFLOWS` 8 tệp ở dòng 545–554, nên thêm bước vào workflow sẵn có thay vì thêm workflow mới).
2. **Mở rộng đối chiếu live opt-in**: `validate.py` mục `live_sitemap` hoặc một chế độ mới của `live-url-audit.py` kiểm N hàng PUBLISHED mới nhất (theo permalink thật) có trong sitemap live.
3. **Runbook** cho build treo, deploy xếp hàng, đỉnh failure (PAGES-04): kiểm ở đâu, chờ bao lâu, cách re-run run Pages từ Actions UI mà không tạo commit rỗng.
4. **Kỷ luật push** đã có sẵn (10 draft một commit). Không đề xuất thêm commit nudge để "ép" Pages: mỗi nudge lại hủy một build.
5. **Đổi nguồn Pages sang workflow tùy biến có hàng đợi** là cách duy nhất gỡ tận gốc và cũng gỡ giới hạn mềm 10 build/giờ, nhưng trái `docs/TURBO-WRITER-RUNBOOK.md:69` và hợp đồng workflow hiện hành, cần chủ website quyết định và đổi cấu hình Pages trong Settings. Không tự làm.

## 9. Rủi ro dung lượng liên quan trực tiếp tới deploy Pages (PAGES-08)

- Bản build baseline (`site-baseline`, Jekyll cục bộ, `BUILD_EXIT=0`, 7 phút 25 giây): 8.711 tệp, 769.430.596 byte (733,8 MiB); HTML 8.528 tệp, 715,1 MiB.
- 6.320 trang bài: 635,2 MiB, trung bình 102,9 KiB/trang. Mẫu 40 bài: trung vị 101,1 KiB, trong đó SVG inline 39,0 KiB, `<article>` 15,3 KiB.
- Giới hạn tài liệu GitHub: "Published GitHub Pages sites may be no larger than 1 GB".
- Ngoại suy tuyến tính: khoảng 861 MiB ở 7.463 bài, 922 MiB ở 8.000 bài, 1.148 MiB ở 10.000 bài; chạm 1 GiB quanh 8.700 bài. Đây là ước lượng từ build cục bộ; kích thước artifact thật trên GitHub NOT_VERIFIED (API trả 0 artifact cho run #5880).
- Repo không có bước nào đo kích thước `_site` (grep 0 kết quả); `docs/CAPACITY-20K-FEASIBILITY.md:38` ghi kích thước site là hạng mục chưa đo.

## 10. Bảng trạng thái

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Issue #20 trên GitHub | PENDING (còn mở, 0 bình luận) | `issue_read` |
| Nghiệm thu 1: Pages success trên SHA có BLG-02481/02482 | DONE | run #3871, id 38286259510 |
| Nghiệm thu 2: hai URL 200 + trong sitemap | DONE (tại 2026-10-24) | `live-inventory-baseline-20261024.csv:2600,2610` |
| Nghiệm thu 3: thử trên điện thoại | NOT_VERIFIED | không có bằng chứng |
| HEAD `2c179803` có Pages SUCCESS | DONE | run #5880, id 46067082678, job `deploy` success |
| URL live của BLG-06413 và HEAD hiện tại | NOT_VERIFIED | host production không gọi được |
| Mọi push đều được deploy về sau | DONE | 0/5.880 push không có run success bao trùm |
| Đỉnh mỗi đợt push được deploy | PARTIAL | 222/223 đợt (lặng 30 phút); ngoại lệ #5576 |
| Cơ chế hủy build khi push dồn | PENDING (còn nguyên) | 79,1% run cancelled; mô phỏng mục 4.5 |
| Giảm thời gian build | DONE | W43 11,2 phút → W48 5,1 phút |
| Phát hiện tự động "production không tiến" | PENDING (chưa có) | bảng mục 5 |
| Tài liệu giảm thiểu | PARTIAL | mục 6 |
| Cron dự phòng 30 phút | PARTIAL | thực tế trung vị ~7 giờ |
| Guard `deploy-active.json` | STALE | không mã nào ghi tệp |
| Docstring `watchdog.py:9-10`, chú thích `factory-publish-verify.yml:20-21` | STALE | nói liveness có cron; workflow chỉ dispatch |
| Kích thước site so với 1 GB | PARTIAL | 733,8 MiB tại 6.320 bài |

## 11. Phát hiện

### PAGES-01 (P2) — Issue #20 còn mở dù điều kiện nghiệm thu chính đã có bằng chứng
- Bằng chứng: mục 2.
- Hành động: dispatch `factory-liveness.yml` (`live_audit=true`) trên HEAD; chủ site thử một bài trên điện thoại; bình luận bằng chứng và đóng #20. Cần quyền ghi GitHub và chủ site xác nhận.
- Tự sửa an toàn: không.

### PAGES-02 (P2) — Không có cơ chế tự phát hiện Pages không theo kịp `main`
- Bằng chứng: mục 5; sự kiện #5576 (build treo 48 phút), #5493 (deploy xếp hàng 37 phút), các cửa sổ 2–2,7 giờ ngày 15–20/10.
- Hành động: mục 8.1 và 8.2. Tệp: `scripts/factory/pages-deploy-status.py` (mới), `.github/workflows/factory-liveness.yml`, tùy chọn `.github/workflows/production-watchdog.yml`, `docs/factory-workflow-contract.md`, `scripts/factory/tests/test_hardening.py` và một test mới, `scripts/factory/run-tests.py`.
- Tự sửa an toàn: không (đổi hợp đồng workflow và thêm quyền `actions: read`; cần gate FULL và chủ duyệt).

### PAGES-03 (P2) — Cơ chế "đói deploy" vẫn còn khi chạy đa writer liên tục
- Bằng chứng: mục 4.3–4.5.
- Hành động: giữ kỷ luật 10 draft một commit; thêm quy tắc "chốt đợt" vào runbook (cuối phiên xác nhận run Pages của đỉnh `main` success trước khi báo live); quyết định đổi nguồn Pages thuộc về chủ website.
- Tự sửa an toàn: không.

### PAGES-04 (P3) — Runbook thiếu tình huống build treo, deploy xếp hàng, đỉnh failure
- Bằng chứng: `docs/RECOVERY.md:100-102`; #5576, #5493, #2994.
- Hành động: bổ sung `docs/RECOVERY.md`, `docs/TURBO-WRITER-RUNBOOK.md` mục 4, `docs/AI-WRITER-QUICKSTART.md`.
- Tự sửa an toàn: có (chỉ tài liệu trong `docs/`).

### PAGES-05 (P3) — Guard `build_deploy_active` là guard chết
- Bằng chứng: `scripts/factory/production-watchdog.py:21,63,224-226`; `ls data/state/` không có `deploy-active.json`; grep chỉ thấy test dòng 298.
- Hành động: thay bằng probe của PAGES-02 hoặc ghi rõ là marker thủ công chưa dùng trong `docs/factory-workflow-contract.md`.
- Tự sửa an toàn: không (mã engine + test).

### PAGES-06 (P3) — Docstring và chú thích workflow lỗi thời về lịch liveness
- Bằng chứng: `scripts/factory/watchdog.py:9-10` ("cron tuần"); `.github/workflows/factory-publish-verify.yml:20-21` ("liveness 6 gio"); thực tế `factory-liveness.yml:11-25` chỉ `workflow_dispatch` và `test_hardening.py:830-831` khẳng định không cron. `.github/workflows/factory-publish.yml:42` còn ghi "up to 3 independent writers".
- Hành động: sửa chú thích, chạy `test_hardening` và `test_workflow_syntax`.
- Tự sửa an toàn: có (chỉ chú thích).

### PAGES-07 (P2) — Cron chạy khoảng 7% số lần khai báo
- Bằng chứng: mục 5 (trung vị 422 và 424 phút).
- Hành động: không đổi cron. Ghi rõ độ trễ thực tế trong `docs/factory-workflow-contract.md`, `docs/PROC-PUBLISH.md`; nhắc writer dùng `writer-session.py confirm` (nudge) và chủ dùng `workflow_dispatch` khi cần xử lý ngay; câu chữ trong AGENTS.md do chủ quyết định.
- Tự sửa an toàn: không (liên quan AGENTS.md; chồng lấn khu vực workflow).

### PAGES-08 (P2) — Kích thước site tiến gần giới hạn 1 GB của Pages trước mốc 10.000 bài
- Bằng chứng: mục 9.
- Hành động: thêm bước đo kích thước `_site` vào build FULL của `quality-gate.yml` (ngưỡng cảnh báo và ngưỡng chặn do chủ duyệt); ghi số đo vào `docs/CAPACITY-20K-FEASIBILITY.md`; xem xét giảm SVG inline (39 KiB/trang).
- Tự sửa an toàn: không.

## 12. Ghi chú ngoài phạm vi (không tính là phát hiện của khu vực này)

- API liệt kê 17 workflow "active" trong khi `main` có 8 tệp. 8 workflow còn lại: `diag-dump.yml` (nhánh `origin/diag-dump`), `diag-factory-tests.yml` (`origin/diag/factory-verify`), `webmcp-smoke.yml` (`origin/webmcp/ask-site-pilot-20261017`), và 5 tệp không còn trên nhánh remote nào (`ops-diagnose-slug-two.yml`, `ops-finish-slug-d-20261028.yml`, `ops-retarget-c02b.yml`, `ops-revise-migrate-00485.yml`, `webmcp-pilot-check.yml`).
- Cột `published_date` của matrix rỗng ở cả 5.837 hàng PUBLISHED.
- Tài liệu giới hạn GitHub Pages có câu về việc không dùng Pages làm hosting cho website chủ yếu phục vụ giao dịch thương mại; đây là việc chủ website tự cân nhắc.
