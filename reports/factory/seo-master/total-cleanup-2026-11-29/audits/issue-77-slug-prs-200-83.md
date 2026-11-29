# Audit Issue #77 (slug đ→d + chuyển hướng + 404) và PR #200, #83

- Repo: `/home/user/blog` (thuexemayhanoi/blog), HEAD = `origin/main` = `2c1798039a7dea89bd976c2ab18887ce9a514543`.
- Ngày kiểm: 2026-11-28/29. Bước này CHỈ ĐỌC: không sửa tệp được theo dõi, không commit/push, không ghi gì lên GitHub.
- `git status --short` sau toàn bộ lệnh: rỗng (cây làm việc không đổi). Chỉ có thư mục bị ignore (`scripts/factory/__pycache__/`, `scripts/seo/__pycache__/`, `.sass-cache/`) — không thuộc cây theo dõi; tôi chạy mọi lệnh Python với `PYTHONDONTWRITEBYTECODE=1`.
- Tệp bằng chứng tạm: `<scratchpad>/audit/slug77/` (xem mục 13).

## 0. Tóm tắt

| Câu hỏi | Kết quả | Trạng thái |
|---|---|---|
| Registry theo status | 1.408 `MIGRATED`, 0 `RETIRED` (khớp kỳ vọng) | DONE |
| Baseline đóng băng | 1.410 dòng, sha256 khớp `slug_redirects.BASELINE_SHA256` | DONE |
| Baseline chưa di trú | 2: `BLG-00485` (evidence lệch + chấm lại REPAIR 55/65), `BLG-00576` (trùng slug với `BLG-00045`) | BLOCKED (cần chủ quyết) |
| Mỗi dòng registry có trang chuyển hướng | 1.408/1.408 tệp `redirects/slug-d/<ID>.html`, khớp byte `stub_source()`; 0 thừa, 0 thiếu | DONE |
| Đích của trang chuyển hướng tồn tại trong `_posts` | 1.408/1.408 (tệp có, `permalink` == `new_url`, tệp cũ không còn) | DONE |
| Chuỗi/vòng chuyển hướng | 0 (tập OLD ∩ NEW = rỗng; không trang nào trỏ sang trang chuyển hướng khác) | DONE |
| Liên kết nguồn còn trỏ URL cũ | 4 liên kết trong 4 bài `_posts`; 0 trong `_includes`, `_layouts`, trang gốc, `_data`, `_drafts`; ratchet = 4 | PARTIAL (3/4 nay sửa được bằng công cụ) |
| Kiểm trên bản build HEAD | `check-slug-redirects.py --site`: registry=1408, lỗi=0; `check-site-urls.py`: lỗi=0 | DONE (build cục bộ) |
| 50 URL matrix BLG-00820…00869 | 48 đã khớp; 2 còn lệch (`BLG-00858`, `BLG-00859`) và nay ĐỦ điều kiện `sync-matrix-urls.py` | PENDING |
| Kiểm live sau khi khôi phục 1.404 trang (2026-11-21) | Chưa có lượt `factory-liveness` nào sau 2026-10-31 | NOT_VERIFIED |
| GSC | Connector GSC đang nối KHÔNG có property của blog ⇒ để cuối theo yêu cầu người dùng | NOT_VERIFIED (hoãn) |
| PR #200 | Toàn bộ nội dung đã ở main qua #201 + #202; xung đột 3 tệp | Khuyến nghị CLOSE_SUPERSEDED |
| PR #83 | Lỗi thời, trái quyết định chủ; merge sạch nhưng sẽ làm đỏ engine-tests | Khuyến nghị CLOSE_OBSOLETE |
| Đóng được Issue #77? | CHƯA — còn 5 việc (mục 11) | PARTIAL |

Hai rủi ro tiềm ẩn đáng chú ý nhất (không phải lỗi đang xảy ra):
1. Nhánh cũ `origin/feat/slug-retire-r01-20261028` MERGE SẠCH vào main hiện tại và sẽ gỡ lại 469 trang chuyển hướng (đảo ngược quyết định chủ 2026-11-21) — xem SLUG-03.
2. `retire-slug-stubs.py apply --all-eligible` vẫn chạy được ngay (plan báo 1.405 ELIGIBLE); quyết định "không chạy apply lại" chỉ tồn tại trong văn bản, không có khóa trong mã/test — xem SLUG-04.

## 1. Phương pháp và lệnh đã chạy (đều chỉ đọc)

```
# 1) Registry / baseline / trang chuyển hướng / chuỗi / liên kết nguồn (script tạm dùng module chuẩn slug_redirects)
PYTHONDONTWRITEBYTECODE=1 python3 <scratch>/slug77/analyze.py
# 2) Kế hoạch (plan = "không ghi gì", --out vào scratch)
python3 scripts/factory/migrate-slug-urls.py plan --ids BLG-00485,BLG-00576 --out <scratch>/slug77/plan-remaining2.json
python3 scripts/factory/sync-matrix-urls.py plan --ids BLG-00858,BLG-00859 --out <scratch>/slug77/sync-plan-858-859.json
python3 scripts/factory/migrate-slug-urls.py links-plan --jobs 2 --out <scratch>/slug77/links-plan.json
python3 scripts/factory/retire-slug-stubs.py plan --out <scratch>/slug77/retire-plan.json
python3 scripts/factory/migrate-slug-urls.py refresh-data --check
# 3) Gate chỉ đọc
python3 scripts/factory/check-slug-redirects.py --from-source
python3 scripts/factory/check-slug-redirects.py --site <scratchpad>/site-baseline
python3 scripts/factory/check-site-urls.py --site <scratchpad>/site-baseline --root .
python3 scripts/factory/validate.py --scope chunk
# 4) Nhánh PR
git diff --stat origin/main...origin/<branch>; git merge-tree --write-tree origin/main origin/<branch>
```
GitHub (MCP, chỉ đọc): `issue_read` #77 (get + 12 comment), `pull_request_read` #200/#83/#213 (get, comments, check runs), `list_pull_requests` (open), `actions_list` (factory-liveness, quality-gate, pages), `list_issues` (open).

Kết quả baseline có sẵn đã đọc: `run-tests-all-baseline.log` (50 suite: 48 PASS, 2 FAIL = `test_soak_recovery`, `test_qa_modes` — ngoài phạm vi slug); mọi suite slug đều PASS: `test_slugify_vi`, `test_slug_policy`, `test_migrate_slug_urls`, `test_retire_slug_stubs`, `test_site_urls`, `test_sync_matrix_urls`, `test_live_url_audit`, `test_built_links`, `test_link_integrity`. `jekyll-baseline.log`: `BUILD_EXIT=0`, sitemap bản build có 7.118 `<loc>`.

## 2. Issue #77 — đọc đủ thân bài + 12 comment

Issue: "P0 Claude: slug đ→d + HTTP 301, deploy theo lô rồi audit/fix toàn bộ 404", mở 2026-10-24T10:11Z, cập nhật cuối 2026-10-28T12:49Z, trạng thái OPEN, 0 PR khai báo đóng issue.

### 2.1 Dòng thời gian comment
| # | Thời điểm (UTC) | Nội dung chính |
|---|---|---|
| 1 | 10-24 11:06 | Pause factory (`a073127`), mở PR #80 (audit live); chưa di trú vì chưa có 301 thật. |
| 2 | 10-24 11:14 | #80 merge (`9dffc05`); 40 URL mẫu live 200; 1.410 URL chưa đổi. |
| 3 | 10-24 12:01 | Tạo PR #83 (1.410 cặp 301 Cloudflare, STAGED, chưa bật). |
| 4 | 10-24 12:21 | Phát hiện 50 `expected_url` BLG-00820…00869 trong matrix trả 404, permalink thật 200; thêm CSV vào #83. |
| 5 | 10-24 12:21 | Phiên Claude: sandbox không gọi được production; sẽ audit live qua `factory-liveness.yml`. |
| 6 | 10-24 12:39 | CHỈ ĐẠO CHỦ: sửa 50 URL matrix (`--approval-ref ISSUE-77`, "chủ đã nói FIX"); không đổi permalink; không import CSV 1.410. |
| 7 | 10-24 13:32 | Bằng chứng runner: `server: GitHub.com`, không `cf-ray` ⇒ không thể 301. Chuyển hướng theo chỉ thị mới: HTTP 200 + meta refresh + canonical, KHÔNG gọi là 301. "PR #83 không còn cần… để nguyên làm tài liệu tham khảo, không merge". |
| 8 | 10-26 04:58 | 510/1.410 live; reattest tách PR; `sync-matrix-urls.py` (#103); BLG-00858/00859 chấm lại không đạt ⇒ giữ. |
| 9 | 10-26 22:33 | 1.378/1.410 live; 32 còn lại (22 FRESH_QA, 2 UNBOUND, 7 HAS_DRAFT, 1 SLUG_COLLISION). |
| 10 | 10-27 12:54 | Handoff chủ ủy quyền xử lý 29 URL còn lại; thứ tự công cụ; cấm gọi là 301. |
| 11 | 10-27 13:01 | Đối chiếu độc lập 29 ID còn lại; lô c02. |
| 12 | 10-28 12:49 | "Pha 3 xong": 1.405 URL cũ RETIRED (404), 1.408/1.408 URL mới OK; còn mở 4 mục (BLG-00485/00576; 3 trang chuyển tiếp còn liên kết; 483 URL legacy không ASCII; 301 thật/PR #83). |

Không có comment nào sau 2026-10-28. Issue KHÔNG ghi nhận quyết định chủ 2026-11-21 (khôi phục 1.404 trang chuyển hướng, PR #213 merge 2026-11-21T07:30Z). Comment cuối vì vậy ĐÃ LỖI THỜI: nó nói 1.405 URL cũ trả 404, trong khi HEAD có 0 `RETIRED`.

### 2.2 Đối chiếu từng yêu cầu của issue
| Yêu cầu trong issue | Hiện trạng | Trạng thái |
|---|---|---|
| 1. Pause writer, backup, không force-push | Đã pause 10-24; chủ mở lại 2026-10-29 (`data/factory/production-control.json` = `{"enabled": true, "chunk_size": 2}`, AGENTS.md dòng 3–7) | STALE (yêu cầu "giữ pause" đã bị quyết định sau thay thế) |
| 2. Re-audit, manifest OLD/NEW, không va chạm, khóa test slugify | `slugkit.py` duy nhất; `slug_policy` trong `validate.py`; `policy_errors` = 0; baseline đóng băng sha ghim | DONE |
| 3. HTTP 301/308 thật | Không thể trên GitHub Pages; chủ chọn không dùng Cloudflare (`docs/SLUG-URL-POLICY.md:29`); thay bằng HTTP 200 + meta refresh 0s + canonical | STALE (bị thay bằng quyết định chủ; không còn là việc phải làm) |
| 4. Công cụ migration dry-run/idempotent/rollback/provenance | `scripts/factory/migrate-slug-urls.py` (plan/apply/verify/rollback/refresh-data/links-*) | DONE |
| 5. Deploy theo lô 10–50 | 33 lô, 1.408 bài (26 lô 50 + 47 + 20 + 11 + 10 + 10 + 7 + 3) | DONE (1.408/1.410) |
| 6. Crawl + báo cáo `reports/factory/404-audit-2026-10-24.csv` | Audit live chạy qua `factory-liveness.yml` đến 2026-10-28 (run 40690450152 all_ok). Tệp CSV đúng tên KHÔNG có trong repo (kết quả nằm ở artifact của workflow chỉ đọc). Sau khôi phục 11-21: chưa crawl lại | PARTIAL |
| 7. Báo cáo theo lô; giữ writer pause | Báo cáo đến 10-28; thiếu báo cáo pha 4 | PARTIAL |

## 3. Hiện trạng dữ liệu tại HEAD (đo trực tiếp)

Nguồn: `reports/factory/seo-master/slug-redirect-registry.csv` (1.409 dòng = header + 1.408), `slug-d-baseline.csv` (1.411 dòng = header + 1.410), `redirects/slug-d/` (1.408 tệp).

```
registry rows 1408 Counter({'MIGRATED': 1408})
baseline rows 1410 ; baseline sha ok True
pending (baseline - registry): 2 ['BLG-00485', 'BLG-00576']
registry not in baseline: []
stub want 1408 have 1408 missing 0 extra 0 mismatch 0
target post problems 0            # tệp new_output_path có, permalink == new_url, tệp cũ không còn
chain (old∩new): [] ; dup old 0 ; dup new 0
stub->stub chains: [] ; stub self loops: []
old_url that is a live permalink of some post: [] ; new_url not a permalink: []
source link hits to MIGRATED old URLs: 4 (4 tệp) ; incl drafts: 4
source_errors 0 ; policy_errors 0
```
- `slug-d-baseline.csv` và `slug-d-migration-map.csv` GIỐNG HỆT nhau từng byte (`cmp` = IDENTICAL; sha256 `6a91c1c7…2197c` = `scripts/factory/slug_redirects.py:34`).
- Lô trong registry: `migrate-20261024-pilot10` (10), `b01`–`b14` (50×14), `b15` (10), `migrate-20261026-d01`–`d06`, `d08`–`d13` (50×12), `d07` (47), `d14` (11), `migrate-20261027-c01` (3), `c02a` (7), `migrate-20261028-c02b` (20). Tổng 1.408.
- Sao lưu pha 3: `reports/qa-audit/retire/retire-20261028-r01.json` (469), `r02` (468), `r03` (468) = 1.405; cộng 3 trang chưa từng gỡ (BLG-00499, 00966, 02383) = 1.408. Khớp `restore-slug-stubs-20261121.md` (khôi phục 1.404 + BLG-00944 đã khôi phục ở #210).
- `check-slug-redirects.py --from-source`: `registry=1408 liên_kết_tới_trang_chuyển_hướng(nguồn)=4 (từ 4 tệp) đã_gỡ=0 liên_kết_tới_URL_đã_gỡ=0`.
- Trên bản build HEAD: `registry=1408 đã_gỡ=0 liên_kết_tới_trang_chuyển_hướng=4 (từ 4 trang) ngưỡng=4 liên_kết_tới_URL_đã_gỡ=0 lỗi=0` + `OK: di trú slug — mọi trang cũ = HTTP 200 + meta refresh 0s + canonical mới; trang mới hợp lệ (KHÔNG phải 301)`.
- `check-site-urls.py`: `permalink(nguồn)=8045 sitemap=7118 không-ASCII đóng băng=483 (đã rời sitemap: 0) lỗi=0`.
- Mẫu HTML trang chuyển hướng đã build (`/thue-xe/2026/09/27/gia-thue-xe-may-ien-o-ha-noi/index.html`): có `<link rel="canonical" href="https://blog.thuexemaynguyentu.com/thue-xe/2026/09/27/gia-thue-xe-may-dien-o-ha-noi/">` và `<meta http-equiv="refresh" content="0; url=/thue-xe/2026/09/27/gia-thue-xe-may-dien-o-ha-noi/">`; không có `noindex`.
- `validate.py --scope chunk`: `KẾT QUẢ: PASS (0 cảnh báo)`, mục `slug_policy` có chạy.
- `migrate-slug-urls.py refresh-data --check`: `{"ok": true, "stale": []}` (dữ liệu phái sinh `_data/legal-notices.json`, `_data/seo-leads.yml`, `seo-topic-links.json`, `price-notices.json` khớp URL mới).
- Ratchet `reports/factory/seo-master/slug-stub-link-ratchet.json`: `max_links_to_stub_pages = 4` = số đo thực 4.

### 3.1 Bốn liên kết nội bộ còn đi qua trang chuyển hướng
| Bài nguồn | Dòng | Trỏ tới trang chuyển hướng của | `links-plan` tại HEAD |
|---|---|---|---|
| `BLG-00518` `_posts/2026-09-27-thue-xe-may-theo-tuan-phu-hop-nhu-cau-nao.md` | 52 | BLG-00499 `/thue-xe/2026/09/27/thu-tuc-thue-xe-may-o-ha-noi-cho-nguoi-lan-au/` | ELIGIBLE (100/100 → 100/100) |
| `BLG-00522` `_posts/2026-09-27-thue-xe-may-theo-thang-cho-nguoi-song-va-lam-viec-o-ha-noi.md` | 54 | BLG-00499 (như trên) | ELIGIBLE |
| `BLG-02846` `_posts/2026-10-14-dung-tu-nhan-gia-ngay-de-doan-gia-tuan-va-thang-cach-doc-bang-gia-xe-may.md` | 46 | BLG-00966 `/hoi-dap/2026/09/30/nen-thue-vision-hay-air-blade-khi-i-pho/` | ELIGIBLE |
| `BLG-02840` `_posts/2026-10-14-bang-gia-ghi-khoang-nhu-800k1tr-mot-tuan-hieu-the-nao-va-hoi-gi.md` | 49 | BLG-02383 `/thue-xe/2026/10/11/oc-gia-thue-xe-may-bang-tieng-viet-150k-1tr8-mot-tram-ruoi-la-bao-nhieu/` | `FRESH_QA_NOT_ELIGIBLE`: REPAIR q=80 s=100, failed `business_amounts` |

`links-plan`: `candidates 4, eligible 3, FRESH_QA_NOT_ELIGIBLE 1` (manifest gắn HEAD `2c179803`, `head_bound: true`). Comment 10-28 của issue nói cả 4 bài "không sửa được bằng công cụ" — nay 3 bài đã có evidence nguyên vẹn (khối `revision` kind `content-revision`) nên sửa được; còn 1 bài bị chặn vì tiêu đề gắn số giá cũ. Các liên kết này KHÔNG phải 404 (trang chuyển hướng HTTP 200), chỉ là thêm một bước nhảy.

## 4. Hai URL baseline chưa di trú

`migrate-slug-urls.py plan --ids BLG-00485,BLG-00576` tại HEAD: `eligible 0`; `EVIDENCE_NOT_INTACT: [BLG-00485]`, `SLUG_COLLISION: [BLG-00576]`.

### 4.1 BLG-00485 — "Những yếu tố làm giá thuê xe máy thay đổi"
- Matrix dòng 486: PUBLISHED, slug `nhung-yeu-to-lam-gia-thue-xe-may-thay-oi`, URL `/thue-xe/2026/09/27/nhung-yeu-to-lam-gia-thue-xe-may-thay-oi/` (bản build: BUILT, có trong sitemap; URL mới `…-thay-doi/` ABSENT).
- Evidence `data/qa/BLG-00485.json`: schema cũ (không có `result`), q=92 s=91, `content_sha256` KHỚP bài, `matrix_row_sha256` KHÔNG khớp hàng hiện tại ⇒ `EVIDENCE_NOT_INTACT`.
- Chấm lại độc lập bằng scorer chuẩn (`revise-published.score_candidate`, chỉ đọc): `REPAIR q=55 s=65, business_fact FAIL, critical=True`, failed checks: `business_amounts, description_keyword, headings_intent, intent_opening, links_count, links_matrix_required, links_parent_hub, word_count` (bài ~824 từ kể cả front matter, 7 H2).
- Bài còn ghi "Honda Vision, giá tuần dao động 800.000 – 1.000.000 và giá tháng 1.800.000 – 2.000.000"; có lớp đính chính hiển thị trong `_data/price-notices.json` (2 lần khớp).
- Đã có một lần thử qua workflow một lần trên nhánh `origin/ops/revise-migrate-00485-20261028` (`revise-published.py --domain-drift` 3 chỉnh giá rồi migrate): nhánh hiện KHÔNG có thay đổi ròng so với merge-base `b6c08c947` ⇒ lần thử không đạt.
- Kết luận: không có đường công cụ chuẩn nào hiện cho PASS — `revise-published.py` giữ bất biến title/permalink/liên kết/heading nên không sửa được `links_*`, `headings_intent`. Cần chủ quyết: (a) chấp nhận ngoại lệ vĩnh viễn (giữ URL cũ, đúng `docs/SLUG-URL-POLICY.md:23-25`), hoặc (b) duyệt một đường viết lại riêng.
- Có 8 tệp nguồn liên kết tới URL cũ này (URL đang sống, không phải 404).

### 4.2 BLG-00576 — "Thuê xe máy điện ở Hà Nội cần biết gì"
- Matrix dòng 577: PUBLISHED, slug `thue-xe-may-ien-o-ha-noi-can-biet-gi`; evidence NGUYÊN VẸN, chấm lại PASS 100/100.
- Bị chặn `SLUG_COLLISION`: slug đúng `thue-xe-may-dien-o-ha-noi-can-biet-gi` trùng slug của `BLG-00045` (matrix dòng 46, EXISTING, legacy `_posts/2026-09-18-thue-xe-may-dien-o-ha-noi-can-biet-gi.md`, URL `/chia sẻ/2026/09/18/thue-xe-may-dien-o-ha-noi-can-biet-gi/`). URL không trùng, nhưng chính sách yêu cầu slug duy nhất; đây cũng là cặp nguy cơ cannibalization.
- AGENTS.md dòng 9 cấm gộp/xóa bài hay đổi permalink bài đang sống để "mở đường". Cần chủ quyết: giữ nguyên làm ngoại lệ vĩnh viễn (khuyến nghị) hoặc quyết định riêng về cặp bài.

Cả hai URL cũ vẫn HTTP 200 trong bản build, có trong sitemap, `validate.py` chấp nhận (ngoại lệ lịch sử đúng quy tắc: `policy_errors` = 0). Không có liên kết nguồn nào trỏ tới URL MỚI chưa tồn tại của hai bài.

## 5. 50 URL matrix BLG-00820…00869 (lệch dạng ngày)

Đo trên toàn bộ 5.837 hàng PUBLISHED: đúng 2 hàng có `expected_url`/`canonical_url` khác permalink thật của bài:

| ID | Matrix (dòng) | Permalink thật (bản build: BUILT + trong sitemap) |
|---|---|---|
| BLG-00858 | 859: `/hoi-dap/2026/09/29/thue-xe-may-o-ha-noi-gia-bao-nhieu-mot-ngay/` (bản build: ABSENT) | `/hoi-dap/2026-09-29-thue-xe-may-o-ha-noi-gia-bao-nhieu-mot-ngay/` |
| BLG-00859 | 860: `/hoi-dap/2026/09/29/thue-xe-tuan-co-re-hon-thue-ngay-khong/` (ABSENT) | `/hoi-dap/2026-09-29-thue-xe-tuan-co-re-hon-thue-ngay-khong/` |

- 48/50 hàng còn lại đã khớp (36 qua `migrate-slug-urls.py` `matrix_url_drift`, 12 qua `sync-matrix-urls.py` lô `reports/qa-audit/matrix-sync/matrix-sync-20261026-s01.json`).
- Trước đây 2 hàng này bị giữ vì chấm lại không đạt (comment 10-26). Tại HEAD, `sync-matrix-urls.py plan --ids BLG-00858,BLG-00859`: `eligible 2` — `before` PASS 100/90, `after` PASS 100/100 (điểm SEO +10 vì `permalink_canonical`).
- URL sai của matrix KHÔNG xuất hiện trong nguồn site hay bản build (grep 0 kết quả ngoài `data/content-matrix.csv`, `reports/seo-aeo/*`, `reports/factory/rows/BLG-0085{8,9}.json`) ⇒ không tạo liên kết 404 trên site; đây là lệch dữ liệu matrix.
- Lỗ hổng gate: `scripts/factory/validate.py` không có kiểm tra nào so `expected_url` với `permalink` của bài (grep `permalink` trong `validate.py` = 0 dòng); `--scope chunk` PASS dù còn 2 hàng lệch. Chỉ scorer (`factory-operator.py:684`, `permalink_canonical`, 10 điểm SEO) phản ánh.
- Chỉ đạo chủ có sẵn cho đúng 50 ID này: comment #77 ngày 2026-10-24T12:39Z ("FIX 50 HTTP 404… `--approval-ref ISSUE-77` (chủ đã nói FIX)").

## 6. Pha 3 (gỡ) → pha 4 (khôi phục) và các lỗ hổng bảo vệ quyết định 2026-11-21

- Quyết định chủ 2026-11-21: AGENTS.md dòng 135; `docs/SLUG-URL-POLICY.md:110-123`; bằng chứng `reports/factory/seo-master/restore-slug-stubs-20261121.md`; PR #213 merged 2026-11-21T07:30:08Z → commit `2164b6758`. Trạng thái repo khớp: 1.408 MIGRATED, 0 RETIRED.

### 6.1 Công cụ gỡ không có khóa trong mã
- `retire-slug-stubs.py plan` tại HEAD: `ELIGIBLE_PROPOSAL_AWAITING_OWNER_APPROVAL: 1405`, `BLOCKED_STILL_LINKED: 3`, `source_error_count: 0`.
- `apply` chỉ yêu cầu hai chuỗi tự do dài ≥ 10 ký tự (`scripts/factory/retire-slug-stubs.py:181-184`) và `--all-eligible` (tối đa 700/lô). Không có đoạn mã nào đọc quyết định 2026-11-21.
- Docstring vẫn trình bày quyết định 2026-10-27 là hiện hành: `scripts/factory/retire-slug-stubs.py:5-6`, `:220` (`purpose`), `scripts/factory/slug_redirects.py:9-11`. `grep "2026-11-21|20261121"` trong `retire-slug-stubs.py`, `slug_redirects.py`, `check-slug-redirects.py`, `scripts/factory/tests/*.py`, `.github/workflows/*.yml` = 0 kết quả.
- Không test nào khóa "dữ liệu thật có 0 RETIRED"; nếu có dòng RETIRED kèm sao lưu `reports/qa-audit/retire/*.json` (vẫn nằm trên main làm lịch sử) thì `slug_redirects.source_errors` coi là hợp lệ (`slug_redirects.py:334-342`).

### 6.2 Nhánh cũ merge sạch sẽ gỡ lại 469 trang
```
git merge-tree --write-tree origin/main origin/feat/slug-retire-r01-20261028   → rc=0, 0 CONFLICT
cây kết quả: registry 939 MIGRATED + 469 RETIRED; redirects/slug-d còn 939 tệp (469 D, 1 M)
```
- Nhánh `origin/feat/slug-retire-r01-20261028` (tip `99063444d`, 2 commit trước main) là nhánh của PR #205 đã squash-merge. Vì bản khôi phục 11-21 trả tệp về đúng byte của merge-base, git coi main "không đổi" ở các tệp đó và nhận phía xóa của nhánh.
- `r02`, `r03` xung đột ở `slug-redirect-registry.csv` (không merge sạch); `feat/slug-retire-stubs-20261027` xung đột 4 tệp.
- Hệ quả nếu ai đó merge/mở PR lại nhánh r01 trong đợt dọn dẹp: 469 URL cũ quay lại 404, trái AGENTS.md dòng 135, và gate nhiều khả năng vẫn xanh (đủ sao lưu retire, 0 liên kết tới các URL đó).

## 7. PR #200 — `ops/finish-slug-d-20261028` ("di trú 20 URL đ→d còn đủ điều kiện — c02b")

- Head `434d10578`, base `b6c08c947`; 8 commit; 175 tệp (+6.995/−1.438): 23 A, 132 M, 20 R. So với main: 201 commit sau, 8 commit trước.
- Nội dung: 20 bài c02b (rename `_posts`, 20 trang `redirects/slug-d/`, registry +20, `reports/qa-audit/migrate/migrate-20261028-c02b.json`) + 2 lô `links-apply` (`links-20261028-c02b-01.json`, `-02.json`) + evidence/matrix.
- ĐÃ Ở MAIN: toàn bộ 195 đường dẫn (175 tệp tính cả hai đầu rename) có blob GIỐNG HỆT giữa tip PR và main tại `f64a6e3e7` (`same=195 diff=0`). Phần di trú vào qua #201 → `637b50a9a`; phần liên kết qua #202 → `f64a6e3e7`. Ba sao lưu có cùng blob id ở main và PR (`db6f7a45…`, `f0c06dfb…`, `90d2fff7…`). Registry main có đủ 20 dòng `migrate-20261028-c02b`.
- Xung đột với main hiện tại (`git merge-tree`, rc=1): `data/qa/BLG-01096.json`, `data/qa/BLG-03307.json`, `data/qa/BLG-03308.json` (main đã ghi tiếp evidence các bài này).
- CI: không có check run trên head (`total_count: 0`). Comment của chính PR (2026-10-27T23:21Z và 2026-10-28T00:29Z) xác nhận: gộp di trú + links trong một PR làm `verify` đỏ (`BLG-01096: bai khac ban da ghi`), ratchet vượt; dữ liệu đã tách sang #201/#202 "giữ nguyên byte… PR này có thể đóng mà không mất việc nào".
- Đối chiếu quyết định 2026-11-21: KHÔNG mâu thuẫn (PR thêm trang chuyển hướng, không gỡ; mô tả không gọi meta refresh là 301). Tip nhánh không còn workflow tạm (`.github/workflows/` = đúng 8 tệp).
- KHUYẾN NGHỊ: **CLOSE_SUPERSEDED**. Không merge, không rebase. Sau khi đóng có thể xóa nhánh `ops/finish-slug-d-20261028` (ghi lại tip `434d10578` để khôi phục nếu cần).

## 8. PR #83 — `fix/cloudflare-slug-redirect-staging-20261024` ("chuẩn bị 1.410 chuyển hướng 301")

- Head `a6eeea819`, base `9dffc0516`; 17 commit; 9 tệp, +2.263: `docs/CLOUDFLARE-SLUG-D-301-RUNBOOK.md`, `reports/factory/seo-master/cloudflare-301-DO-NOT-ACTIVATE.csv` (1.410 dòng), `cloudflare-301-50-MATRIX-404-DO-NOT-ACTIVATE.csv` (50), `matrix-50-404-to-live-200-20261024.csv`, `matrix-50-urls-absent-live-sitemap-20261024.csv`, `slug-d-36-matrix-drift-20261024.csv`, `scripts/seo/export-cloudflare-301.py`, `scripts/seo/repair-matrix-50-urls.py`, `scripts/factory/tests/test_slugify_vi.py` (+87). So với main: 316 commit sau, 17 trước.
- Chưa có tệp nào của PR ở main. `git merge-tree` rc=0 (MERGE SẠCH, chỉ thêm 9 tệp) — tức là có thể bị merge nhầm.
- CI trên head (2026-10-24): "Engine unit + concurrency tests (offline)" = **failure**; "Quality gate" = success.
- Vì sao lỗi thời / trái quyết định:
  1. Chủ đã chọn không dùng Cloudflare/dịch vụ ngoài; hướng chính thức là HTTP 200 + meta refresh (`docs/SLUG-URL-POLICY.md:27-38`). Runbook của PR ghi ngược lại: "không dùng meta-refresh/JS HTTP 200 thay 301". Comment #77 10-24 13:32: "PR #83… để nguyên làm tài liệu tham khảo, không merge".
  2. Dữ liệu đã cũ: mô phỏng `validate()` của `export-cloudflare-301.py` trên main — chỉ 2/1.410 dòng còn hợp lệ, 1.408 dòng báo `published matrix row drifted from migration map`. 1.408 nguồn trong CSV nay là trang chuyển hướng; 2 dòng còn lại (BLG-00485, 00576) trỏ tới URL mới chưa tồn tại.
  3. CSV 50 dòng: 36/50 đích "actual_200_url" nay là URL CŨ (trang chuyển hướng) ⇒ nếu từng kích hoạt sẽ tạo chuỗi 301 → meta refresh → bài.
  4. Ba test PR thêm sẽ ĐỎ trên main: (a) `test_full_staged_csv_matches_unmodified_published_manifest` → `ValueError … BLG-00621`; (b) `test_50_matrix_404_redirects_point_to_real_post_permalinks` đòi `matrix.expected_url == matrix_404_url` — chỉ còn đúng với BLG-00858/00859; (c) `test_50_route_repair_preflight…` chạy `repair-matrix-50-urls.py --dry-run`, công cụ từ chối `FACTORY_NOT_PAUSED` khi `enabled` khác `false` (hiện `true`) ⇒ rc=2.
  5. `scripts/seo/repair-matrix-50-urls.py` là đường GHI thứ hai vào `data/content-matrix.csv` và `data/qa/*.json` (`atomic_write` dòng 256, 263), trái AGENTS.md dòng 132 (hàng ngoài baseline chỉ sửa bằng `sync-matrix-urls.py`).
- Đối chiếu quyết định 2026-11-21: PR không gỡ trang nào và không gọi meta refresh là 301 (nó nói về 301 thật ở edge), nhưng trái lựa chọn hạ tầng của chủ và dữ liệu sẽ tạo chuỗi chuyển hướng với các trang đã khôi phục.
- Không mất thông tin khi đóng: cặp OLD→NEW suy ra được từ `slug-redirect-registry.csv` (cột `old_url`, `new_url`).
- KHUYẾN NGHỊ: **CLOSE_OBSOLETE**. Nếu sau này chủ muốn 301 thật ở edge: lập PR mới sinh từ registry hiện hành. Vì comment cũ nói "để nguyên làm tài liệu tham khảo", việc đóng nên được chủ xác nhận.

## 9. Kiểm tra live và GSC

- Môi trường này không gọi được host production ⇒ mọi dữ kiện live là NOT_VERIFIED.
- GitHub Actions: Quality gate trên HEAD `2c179803` = success (run 46067082621); Pages deploy HEAD = success (run 46067082678, 2026-11-27T21:02Z). Tức nội dung main (gồm 1.408 trang chuyển hướng) đã được build/deploy thành công.
- `factory-liveness.yml`: 71 lượt; lượt MỚI NHẤT là 41173363657 ngày 2026-10-31. Lượt audit live `stub_check=all` gần nhất có ghi kết quả là 40690450152 (2026-10-28, khi 1.405 URL cũ còn ở trạng thái RETIRED). KHÔNG có lượt nào sau PR #213 (2026-11-21) ⇒ 1.404 trang chuyển hướng vừa khôi phục chưa từng được audit live bằng công cụ chuẩn (`docs/SLUG-URL-POLICY.md:74`; AGENTS.md quy tắc 10).
- GSC (yêu cầu người dùng: "nếu không có GSC thì để cuối làm GSC"): connector Console_GSC đã đăng nhập nhưng chỉ bật 4 property — `https://hanoi-ride-hub.base44.app/`, `https://hanoi.thuexemaynguyentu.com/`, `https://rentbikehanoi.com/`, `https://thuexemaynguyentu.com/`. KHÔNG có `https://blog.thuexemaynguyentu.com/` (property URL-prefix của domain gốc không bao phủ subdomain blog). Gói Free: `inspect_url_enhanced` 10 URL/ngày, `batch_url_inspection` không dùng được. Tôi không gọi truy vấn GSC nào khác; các connector khác (OpenSEO, zaDojo, Windsor) CHƯA kiểm. ⇒ Việc GSC của #77 (xác nhận Google đã chuyển tín hiệu từ URL cũ sang URL mới sau khôi phục) để CUỐI chiến dịch.

## 10. Tài liệu / báo cáo lỗi thời

| Tệp | Vấn đề |
|---|---|
| `reports/factory/seo-master/slug-d-audit.json`, `slug-d-audit.md` (commit `b322c8003`, 2026-10-23) | Ghi `affected_urls: 1410`, `migration_ready: 0`, "BLOCKED_INFRA_301… Chưa đổi URL nào" — trái thực tế 1.408 đã di trú. Template trong `scripts/seo/slug-d-audit.py` (dòng 216) cũng cứng câu BLOCKED nên chạy lại không sửa được câu chữ, và sẽ ghi đè `slug-d-migration-map.csv` (đang được `scripts/seo/live-url-audit.py:52`, `scripts/seo/audit-live-sitemap.py:25` đọc). |
| `docs/SEO-MASTER.md:36` | "trạng thái BLOCKED (chưa đổi URL nào)". |
| `docs/LIVE-SITEMAP-404-AUDIT.md:7` | "The 1,410 historical URLs… are NOT automatically changed… Do not rewrite any published permalink…". |
| `reports/factory/seo-master/deployment-verification.md:144` | "SLUG_D_STRIPPED 1.410 (không đổi, BLOCKED)" (tài liệu lịch sử 10-23; `inventory-summary.json:26` hiện ghi đúng `SLUG_D_STRIPPED: 2`). |
| `scripts/factory/retire-slug-stubs.py:5-6,220`, `scripts/factory/slug_redirects.py:9-11` | Docstring/`purpose` coi quyết định 2026-10-27 là hiện hành. |
| Issue #77, comment cuối (10-28) | Nói 1.405 URL cũ RETIRED/404. |

Ghi nhận thêm: API GitHub còn liệt kê 4 workflow một lần đã đăng ký (`ops-diagnose-slug-two.yml`, `ops-finish-slug-d-20261028.yml`, `ops-retarget-c02b.yml`, `ops-revise-migrate-00485.yml`) nhưng không tệp nào còn trên main hay tip nhánh nào (main có đúng 8 workflow theo hợp đồng).

## 11. Việc còn lại của Issue #77 và khả năng đóng

Issue CHƯA đóng được. Việc còn lại, theo thứ tự đề xuất:

1. (Chỉ đọc, làm ngay được) Chạy `factory-liveness.yml` với `live_audit=true`, `stub_check=all` trên HEAD; kỳ vọng `registry_total=1408 ok=1408 all_ok=true` (URL cũ HTTP 200 + meta refresh + canonical mới, không trong sitemap; URL mới 200, tự canonical, trong sitemap). Ghi run id vào issue. [SLUG-10]
2. Đồng bộ 2 hàng matrix `BLG-00858`, `BLG-00859` bằng `sync-matrix-urls.py plan → apply --approval-ref … --ids … --batch-id matrix-sync-YYYYMMDD-s02 → verify`, một PR riêng, gate xanh. [SLUG-05]
3. Chủ quyết cho 2 URL baseline cuối: `BLG-00485`, `BLG-00576` (khuyến nghị: ghi nhận ngoại lệ vĩnh viễn trong `docs/SLUG-URL-POLICY.md`; không ép). [SLUG-08, SLUG-09]
4. Đóng PR #200 (CLOSE_SUPERSEDED) và PR #83 (CLOSE_OBSOLETE, cần chủ xác nhận); xử lý nhánh `feat/slug-retire-*`. [SLUG-01, SLUG-02, SLUG-03]
5. Đăng comment tổng kết pha 4 lên #77 (quyết định 2026-11-21, PR #213, 1.408 MIGRATED/0 RETIRED, 301 thật = không làm theo quyết định chủ). [SLUG-12]
6. (Tùy chọn, giá trị thấp) `links-apply` cho 3 bài `BLG-00518, 00522, 02846` rồi hạ ratchet 4 → 1. [SLUG-07]
7. (Để cuối, cần GSC) Kiểm index URL mới/URL cũ sau khôi phục. [SLUG-11]

Điều kiện đóng tối thiểu: (1) + (2) + (3 có quyết định ghi lại) + (4) + (5). Mục 483 URL legacy không ASCII (comment 10-28, mục 3) là đợt di trú khác, nên tách issue riêng thay vì giữ #77 mở; `check-site-urls.py` vẫn giữ danh sách đóng băng 483.

## 12. Findings

| ID | Ưu tiên | Tóm tắt | autofix_safe |
|---|---|---|---|
| SLUG-10 | P1 | Chưa audit live sau khi khôi phục 1.404 trang chuyển hướng (không có lượt `factory-liveness` nào sau 2026-10-31) | true (dispatch workflow chỉ đọc) |
| SLUG-03 | P2 | Nhánh `feat/slug-retire-r01-20261028` merge sạch và sẽ gỡ lại 469 trang chuyển hướng | false |
| SLUG-04 | P2 | Không có khóa mã/test cho "không chạy `retire apply` lại"; plan báo 1.405 ELIGIBLE | false |
| SLUG-05 | P2 | 2 hàng matrix `BLG-00858/00859` lệch permalink thật; nay ELIGIBLE cho `sync-matrix-urls.py` | true (có chỉ đạo chủ 2026-10-24 trong #77; qua PR + gate) |
| SLUG-02 | P2 | PR #83 lỗi thời, merge sạch nhưng làm đỏ test và thêm đường ghi matrix ngoài chuẩn | false (cần chủ xác nhận đóng) |
| SLUG-08 | P2 | `BLG-00485` chưa di trú: evidence lệch, chấm lại REPAIR 55/65, `business_fact` FAIL | false |
| SLUG-11 | P2 | GSC: connector không có property blog ⇒ chưa xác minh index; để cuối | false |
| SLUG-01 | P3 | PR #200 đã được #201 + #202 thay thế hoàn toàn, còn mở và xung đột 3 tệp | true (chỉ đóng PR) |
| SLUG-06 | P3 | `validate.py` không kiểm `expected_url` == `permalink` ⇒ lệch matrix không bị gate thấy | false |
| SLUG-07 | P3 | 4 liên kết nội bộ còn qua trang chuyển hướng; 3 nay sửa được bằng `links-apply` | false |
| SLUG-09 | P3 | `BLG-00576` chưa di trú do trùng slug với `BLG-00045` | false |
| SLUG-12 | P3 | Tài liệu/báo cáo/issue lỗi thời về trạng thái slug | true (chỉ 2 tệp docs + comment issue) |
| SLUG-13 | P3 | 102 nhánh remote liên quan slug đã hết vai trò (23 nằm trọn trong main, 79 lệch do squash-merge; gồm 2 nhánh `ops/diagnose-slug-d-two-20261028`, `ops/revise-migrate-00485-20261028` không có thay đổi ròng) | false |

## 13. Tệp bằng chứng tạm

Thư mục `<scratchpad>/audit/slug77/`:
- `analyze.py` — script đo registry/baseline/stub/chuỗi/liên kết.
- `plan-remaining2.json` — `migrate-slug-urls.py plan` cho BLG-00485, BLG-00576.
- `sync-plan-858-859.json` — `sync-matrix-urls.py plan` (2 ELIGIBLE).
- `links-plan.json` — `links-plan` toàn site (3 ELIGIBLE, 1 FRESH_QA_NOT_ELIGIBLE).
- `retire-plan.json`, `retire-plan.stdout` — `retire-slug-stubs.py plan` (1.405 ELIGIBLE, 3 BLOCKED_STILL_LINKED).
- `branches.txt` — phân loại 102 nhánh slug (CONTAINED 23 / CONFLICT 77 / ADDS_CHANGES 2).
- `pr200-files.txt` — 175 tệp của PR #200.
- `pr83/` — 7 tệp trích từ nhánh PR #83 để mô phỏng.

## 14. Giới hạn của lần kiểm này

- Không xác minh HTTP live (host production bị chặn) — mọi kết luận "200/404" lấy từ bản build cục bộ của HEAD và từ lượt workflow cũ.
- Không chạy `migrate-slug-urls.py verify` cho 33 sao lưu di trú và 50 sao lưu links (chấm lại nặng); thay vào đó dựa trên `slug_redirects.source_errors` = 0 (registry ↔ matrix ↔ bài ↔ evidence ↔ trang chuyển hướng) và suite `test_migrate_slug_urls` PASS ở baseline.
- Phân loại nhánh dùng `git merge-tree` (PR squash nên không dùng được `--merged`); "CONFLICT" không có nghĩa nội dung chưa vào main. Tôi chỉ xác minh từng tệp cho PR #200; các nhánh lô khác suy ra từ việc registry có đủ batch id và có đủ sao lưu.
- GSC: chỉ gọi `get_capabilities` của một connector; chưa kiểm các connector SEO khác.
