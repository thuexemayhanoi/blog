# Audit PR #212 và Issue #211 (khu vực `pr-212-issue-211`)

Bước READ-ONLY. HEAD kiểm: `origin/main` = `2c1798039a7dea89bd976c2ab18887ce9a514543`; nhánh PR `origin/claude/seo-autopilot-7000-articles-a4kjcy` = `6509741eeef2e0895e2957d02c43337b2118fd88`; merge-base = `150966be5740f48a189674e92ab2fc742316f0f4` (PR #210, 2026-11-17).
Không sửa/commit/push gì trong `/home/user/blog` (`git status --short` rỗng sau mọi lệnh; chỉ có `__pycache__` bị git-ignore do Python import sinh ra). Không ghi gì lên GitHub.

---

## 0. Tóm tắt điều hành

| Hạng mục | Kết luận |
|---|---|
| PR #212 | Mở từ 2026-11-18, Quality gate #1750 XANH trên đúng head `6509741e`, 2 thread review Codex đã resolved, nhưng **chưa bao giờ merge**. Hiện chậm 22 commit so với main. |
| Đã vào main chưa | **0/97 tệp** của PR trùng nội dung với main. Không phần nào đã được commit sau này đưa vào main. 92 tệp áp sạch, 5 tệp cả hai bên cùng sửa. |
| Xung đột | Đúng **1** xung đột văn bản: `_data/post-modified.json` (tệp sinh máy, giải bằng `scripts/seo/build-post-modified.py`, kết quả 307 bài). 4 tệp tự gộp (3 bài legacy + `docs/SEO-MASTER.md`). |
| B01 (18 bài PUBLISHED) | Đi đúng đường `scripts/factory/revise-published.py` (sao lưu `reports/qa-audit/revise/revise-20261118-seo-b01.json`, 18 entry, 92 edit, `base: INTACT`). Hash evidence **khớp sau merge**: `revise-published.py verify` (có chấm lại độc lập bằng business-facts/corpus hiện tại của main) → `ok: true, checked: 18, problems: []` trên cây đã merge. |
| L1 (30 bài legacy) | 30/30 hàng matrix `EXISTING`, không bài nào có `data/qa/<ID>.json` → được sửa trực tiếp theo AGENTS.md. 76 liên kết, mọi đích tồn tại trong bản build main và không phải trang chuyển hướng. Sau merge có **1 liên kết trùng đích** (bài Long Biên) do main #215 đã thêm cùng hub. |
| Dữ liệu Search Console | Chỉ tồn tại trên nhánh PR (không nhánh nào khác, không có trên main): property `https://blog.thuexemaynguyentu.com/`, kỳ 2026-10-08..2026-11-15, lấy ngày 2026-11-17, 6 CSV + `gsc-snapshot.json`, sha256 khớp. Main ngày 27/11 còn ghi rõ “Search Console của blog chưa xác minh” → dữ liệu này lấp đúng lỗ hổng đó. |
| Khuyến nghị chung | **REBASE_AND_MERGE** (thực hiện bằng `git merge origin/main` vào nhánh PR, KHÔNG force push), kèm 2 chỉnh nhỏ (sinh lại `post-modified.json`, bỏ 1 liên kết trùng), rồi làm mới các báo cáo đã lỗi thời. Không MERGE_AS_IS được (có xung đột). Không CLOSE (mất dữ liệu GSC + 48 bài đã QA). |
| Issue #211 | Spam quảng bá (tài khoản ngoài, liên kết rút gọn bên thứ ba, không liên quan repo). Không có việc gì để làm → đóng `not_planned`. |

---

## 1. Phương pháp và lệnh đã chạy

```
git merge-base origin/main origin/claude/seo-autopilot-7000-articles-a4kjcy          # 150966be
git log origin/main..origin/<branch>                                                # 10 commit
git rev-list --count origin/<branch>..origin/main                                   # 22
git diff --stat origin/main...origin/<branch>                                       # 97 files, +26996 −642
git merge-tree --write-tree --name-only origin/main origin/<branch>                 # tree e1a9023d…, 1 CONFLICT
git archive e1a9023d… | tar -x -C <scratch>/audit/pr212/merged                      # bản sao cây đã merge, CHỈ trong scratch
```
GitHub MCP: `pull_request_read` (get, get_comments, get_reviews, get_review_comments, get_check_runs), `actions_get` run 44248214639, `issue_read` #211, `list_pull_requests`.

Kiểm trên bản sao cây đã merge (scratch, không phải repo):
```
python3 scripts/seo/build-post-modified.py && python3 scripts/seo/build-post-modified.py --check   # OK 307 bài
python3 scripts/factory/revise-published.py verify --backup reports/qa-audit/revise/revise-20261118-seo-b01.json   # ok:true, 18, []
python3 scripts/factory/validate.py --scope chunk     # PASS, 0 cảnh báo
python3 scripts/factory/validate.py --scope full      # FAIL 596 lỗi — GIỐNG HỆT từng dòng với origin/main (diff rỗng)
python3 scripts/faq/validate_faq.py                   # errors: 0
python3 scripts/factory/check-slug-redirects.py --from-source   # registry=1408, liên kết tới trang chuyển hướng=4 (ratchet 4), đã gỡ=0
python3 scripts/seo/build-price-notices.py --check ; build-topic-links.py --check ; build-taxonomy-overrides.py --check   # OK cả 3
python3 scripts/factory/run-tests.py --suites all --jobs 3 --only <17 suite nhanh>   # 17 PASS, 0 FAIL, 154s
python3 scripts/seo/build-seo-master-matrix.py --site <scratch>/site-baseline        # chạy được, exit 0
```
17 suite đã chạy trên cây merge: test_gate_scope, test_workflow_syntax, test_publish_gate, test_price_phrases, test_operator, test_faq, test_slug_policy, test_live_url_audit, test_legal_notices, test_site_urls, test_related_cluster_data, test_price_notices, test_writer_pool_contract, test_topic_links, test_cannibalization_leads, test_slugify_vi, test_revise_published (log: `<scratch>/audit/pr212/targeted-tests-merged.log`).

Script kiểm riêng (scratch): `audit/pr212/hashcheck.py`, `audit/pr212/l1check.py`.

---

## 2. Sự thật về PR #212

- Tiêu đề: “seo(autopilot-w5): B01 sửa 18 bài vị trí 5–20 + L1 76 liên kết nội bộ + 404 gợi ý tìm bài + Master SEO Matrix có dữ liệu Search Console”.
- Tác giả/tài khoản: `thuexemayhanoi` (OWNER); tạo 2026-11-18T05:55:43Z, cập nhật cuối 06:00:52Z; `state: open`, `draft: false`, `mergeable_state: unknown`; base ghi nhận `150966be`.
- Thân PR ghi: “chủ website ủy quyền 17/11/2026; chủ duyệt mở PR và tự merge khi Quality gate xanh 18/11/2026”. (Lời khai trong PR, không kiểm chứng độc lập được.)
- 10 commit (17–18/11/2026, tác giả `Claude <noreply@anthropic.com>`):
  `a5e5c2413` kiểm kê + GSC + MASTER_SEO_MATRIX · `ae13e0584` 404 gợi ý · `ed7b6fe72` check-link-patch.py · `99cd5a01f` legal-notice BLG-00614 · `b689bb615` L1 76 liên kết · `1d2e421b0` batch-log L1 · `91bd5082b` merge origin/main vào nhánh · `068599c51` B01 18 bài · `dff8d2083` batch-log B01 · `6509741ee` sửa theo review Codex.
- Check runs trên head `6509741e` (run **Quality gate #1750**, id 44248214639, event `pull_request`, conclusion `success`):
  - “Quality gate (content FAST / engine FULL)” — success, 06:15:40→06:21:30Z.
  - “Engine unit + concurrency tests (offline)” — success, 06:21:33→06:38:25Z.
- Review Codex (commit `dff8d2083`), 2 thread, cả hai `is_resolved: true`:
  - P1 `scripts/seo/check-link-patch.py`: công cụ có thể ghi vào bài có evidence QA → đã sửa ở `6509741e` (quy tắc R0: từ chối bài có `data/qa/<ID>.json`). Đã xác nhận trong mã nhánh (docstring + `check_one`, khối R0).
  - P2 `scripts/seo/build-seo-master-matrix.py`: ô `=TITLE` bị Excel hiểu là công thức → đổi `SAME_AS_TITLE` (dòng 455). Đã xác nhận: `MASTER_SEO_MATRIX.csv` 7.122 hàng × 46 cột, 0 ô giống công thức.
- Vì sao chưa merge: gate xong lúc 06:38Z, 38 phút sau lần push cuối; không có hoạt động nào trên PR sau 06:00:52Z. Main tiếp tục nhận #213…#224 và các commit Codex 27/11 mà không gộp PR này.

---

## 3. Diff so với main hiện tại (`git diff --stat origin/main...<branch>`): 97 tệp, +26.996 / −642

| Nhóm | Tệp | Ghi chú |
|---|---|---|
| `_posts/` | 48 | 18 bài PUBLISHED (B01, qua revise-published) + 30 bài legacy EXISTING (L1, chỉ bọc liên kết) |
| `data/qa/BLG-*.json` | 18 | evidence mới của B01 (do tool ghi, có khối `revision`) |
| `reports/qa-audit/revise/revise-20261118-seo-b01.json` | 1 | sao lưu byte-exact B01 (689 dòng) |
| `_data/post-modified.json` | 1 | sinh máy; **XUNG ĐỘT** với main |
| `_data/legal-notices.json` | 1 | thêm mã `CLASS_B1_TERM` cho BLG-00614 |
| `404.html` | 1 | khối gợi ý tìm bài (+33 dòng) |
| `docs/SEO-MASTER.md` | 1 | mục “Đợt 5” (+22 dòng); tự gộp với sửa 1 dòng của main |
| `reports/factory/seo-master/gsc/` | 7 | **dữ liệu Search Console thật** (mục 9) |
| `reports/factory/seo-master/autopilot/` | 6 | `batch-log.csv`, `B01-findings.json`, `index-inspection.csv` (90 URL), `matrix-summary.json`, `prepared-patches/BLG-00614.json`, `prepared-patches/BLG-00870.json` |
| `reports/factory/seo-master/` khác | 10 | mới: `MASTER_SEO_MATRIX.csv` (7.122 hàng), `SEO_CHECKPOINT.json`, `SEO_PROGRESS.md`, `SEO_ISSUES.csv`, `SEO_CHANGELOG.md`; sinh lại: `url-inventory.csv`, `inventory-summary.json`, `internal-link-candidates.csv`, `internal-link-recommendations.csv`, `keyword-intent-map.csv` |
| `scripts/seo/` | 3 | mới: `import-gsc-snapshot.py` (177 dòng), `build-seo-master-matrix.py` (608), `check-link-patch.py` (179) |

Quét bí mật/PII trên diff (api key, token, password, email, số điện thoại trong CSV GSC): 0 kết quả. `reports/` nằm trong `exclude:` của `_config.yml` (dòng 41) và không có trong `site-baseline` → dữ liệu GSC không bị xuất bản lên site.

---

## 4. Xung đột và mô phỏng merge

`git merge-tree --write-tree origin/main origin/<branch>` → tree `e1a9023d0e4c19598e7001551135123c5f96c191`:
```
CONFLICT (content): Merge conflict in _data/post-modified.json
Auto-merging _posts/2026-09-18-cau-long-bien-va-khu-long-bien-bang-xe-may.md
Auto-merging _posts/2026-09-18-kham-pha-khu-ba-dinh-bang-xe-may.md
Auto-merging _posts/2026-09-20-thue-xe-may-quan-hoan-kiem-gan-pho-co.md
Auto-merging docs/SEO-MASTER.md
```
- `_data/post-modified.json`: 4 khối xung đột (dòng 18, 148, 210, 362 của tệp có marker). Nguyên nhân: main thêm 3 lô `revise-20261121-price-01`, `-price-02`, `revise-20261122-refund-01` (count 289); nhánh thêm `revise-20261118-seo-b01` (count 272). Tệp là đầu ra xác định của `scripts/seo/build-post-modified.py` → **không giải tay**, chạy lại generator: kết quả 307 bài (= 289 + 18, hai tập ID không giao nhau), `--check` OK. Bản đã giải lưu ở `<scratch>/audit/pr212/post-modified.resolved.json` (sha256 `0f3c7bf1ba63da0290b905ccda41852767121803adc07a4cce8f07a23e40b0e1`).
- 22 commit main sau merge-base: #213 (khôi phục 1.404 stub), #214, #215, #216, #217, #218, #219, #220, #221, #222, #223, #224 và 10 commit ngày 27/11 (Codex + bot). Tệp cả hai bên cùng sửa chỉ có 5 (liệt kê trên).
- Kết quả kiểm trên cây đã merge (sau khi sinh lại `post-modified.json`): xem mục 1 — tất cả PASS; `validate --scope full` có 596 lỗi **trùng từng dòng** với main (lỗi evidence lệch hash có sẵn, gồm BLG-00614 và BLG-00870; PR không thêm, không bớt).
- CHƯA kiểm được trên cây đã merge (cấm chạy Jekyll ở bước này): `check-built-links.py`, `check-regressions.py` (H7c lastmod == dateModified), `check-slug-redirects.py --site`, `check-site-urls.py --site`, FAQ parity, kết xuất `404.html`. Các kiểm này đã xanh trên head cũ ngày 18/11 (gate #1750) nhưng chưa chạy lại trên main mới (layout bài đã đổi ở #223/#224).
- Gate của PR sau khi gộp main không bị chặn bởi 2 suite đang FAIL ở baseline (`test_soak_recovery`, `test_qa_modes`: thuộc nhóm `heavy`/`data`, không nằm trong `--suites ci` mà job engine-tests chạy — `.github/workflows/quality-gate.yml` dòng 448–451, `scripts/factory/run-tests.py` dòng 39–67).

---

## 5. Thành phần nào đã vào main?

So blob từng tệp (nhánh vs main vs merge-base): `LANDED_IDENTICAL_ON_MAIN = 0`, `MAIN_UNCHANGED_SINCE_BASE = 92`, `BOTH_CHANGED = 5`.
- `scripts/seo/build-seo-master-matrix.py`, `check-link-patch.py`, `import-gsc-snapshot.py`, `reports/qa-audit/revise/revise-20261118-seo-b01.json`, thư mục `gsc/`, `autopilot/`, `MASTER_SEO_MATRIX.csv`, `SEO_*`: **không có** trên main.
- `git grep` trên main không có tham chiếu nào tới các tệp này. Tệp GSC duy nhất trên main là `reports/seo-aeo/data/gsc-main-site-queries-90d.json` (website chính, không phải blog).
- Hai việc PR ghi “không thuộc PR này”:
  - Khôi phục trang chuyển hướng URL cũ → **ĐÃ XONG trên main** (#213 `2164b6758`, 2026-11-21; registry 1.408 `MIGRATED`, 0 `RETIRED`).
  - Reattest 28 bài ELIGIBLE → **CHƯA** (lô reattest mới nhất trên main là R17 ngày 27/10; BLG-00614/00870 vẫn lệch hash).
- Chồng lấn một phần với main: #215 “one contextual hub link in 10 legacy area posts” và #214 (bài Hoàn Kiếm) đã sửa 3 bài mà L1 cũng sửa (mục 7).

---

## 6. B01 — 18 bài PUBLISHED có đi qua `revise-published.py` không? Hash evidence sau merge?

Sao lưu `reports/qa-audit/revise/revise-20261118-seo-b01.json`: `schema revise-backup/1`, `batch_id revise-20261118-seo-b01`, `created_at 2026-11-18T05:44:54+00:00`, 18 entry, `head_at_apply`/`tool_commit` `91bd5082`, `approval_ref` “OWNER-SEO-AUTOPILOT-2026-11-17: … không cần duyệt từng bài …”, `purpose seo-autopilot B01`. Lô 18 ≤ 50 (đúng giới hạn AGENTS.md).

ID: BLG-00999, 01173, 01246, 01248, 01688, 01999, 02181, 03429, 04344, 04559, 04570, 04573, 04684, 04686, 04725, 05172, 05259, 05997. Tổng 92 edit.

Kiểm bằng `audit/pr212/hashcheck.py` (đọc thẳng object git), cho CẢ 18 ID → `ALL OK`:

| Phép kiểm | Kết quả 18/18 |
|---|---|
| byte bài trên nhánh == `new_post_sha256` trong sao lưu | khớp |
| evidence trên nhánh == `new_evidence_sha256`; `content_sha256` trong evidence == sha256 bài trên nhánh | khớp |
| bài trên main == `old_post_sha256`; evidence trên main == `old_evidence_sha256` (main chưa đụng 18 bài này từ merge-base) | khớp |
| bài/evidence trong cây đã merge == bản của nhánh | khớp |
| vân tay hàng matrix của main hiện tại (title,intent,primary_keyword,expected_url,output_path,canonical_url) == `matrix_row_sha256` trong evidence nhánh | khớp |
| hàng matrix `PUBLISHED`, `output_path` == path, `source_path` đúng | khớp |
| điểm: quality 100 / seo 100, business_fact PASS, legal PASS hoặc NOT_REQUIRED, `revision.base = INTACT` | đúng |

`revise-published.py verify --backup …` trên cây đã merge (rescore độc lập với `data/business-facts.json` đã đổi ở #217/#219 và corpus mới): `{"ok": true, "checked": 18, "problems": []}` (4,2 s). Đây chính là bước “Content-revision backups touched by this change must verify” của Quality gate (`quality-gate.yml` dòng 146–164).

Không bài nào trong 18 bài còn lớp đính chính (`_data/legal-notices.json`, `_data/price-notices.json`) hay nằm trong `content-fix-blocked.csv` → không có mục nào phải gỡ theo quy tắc “bài đã sửa gốc thì gỡ mục tương ứng”.

Nội dung edit (xem `audit/pr212/b01-edits.txt`): sửa địa danh/đường đi (Công viên Thống Nhất, Ga Hà Nội, cầu Nhật Tân, cầu Đông Trù), bỏ cấp quận/huyện, trích dẫn pháp lý (khoản 5 Điều 33 và Điều 57 Luật 36/2024/QH15, QCVN 41:2024 mã biển R.302/W.233/W.245, TCVN 13592:2022, khoản 4 Điều 21 BLDS, 41/VBHN-BCA), thêm câu trả lời thẳng truy vấn GSC. Không có giá thuê, cọc, phí trễ hay chính sách cửa hàng mới (chỉ nhắc tên dòng xe: Wave, Air Blade 160). Tính đúng của từng dữ kiện bên thứ ba (giờ mở cửa Lotte Mall, ngày thu phí 19/01/2026 ở 50 Đào Duy Từ, phường mới sau 01/7/2025…) **chưa được kiểm chứng độc lập trong bước này**; PR khai đã phản biện độc lập (92/115 edit giữ lại), nguồn ghi ở `autopilot/B01-findings.json`.

Lưu ý nhỏ (không phải lỗi): `dateModified`/`<lastmod>` của 18 bài sẽ là 2026-11-18 (thời điểm `apply`, đúng thiết kế của `build-post-modified.py`) dù nội dung lên site sau ngày đó.

---

## 7. L1 — 76 liên kết nội bộ cho 30 bài legacy (commit `b689bb615`)

Kiểm bằng `audit/pr212/l1check.py`:
- 30/30 tệp có hàng matrix `status = EXISTING`; không tệp nào có `data/qa/<ID>.json` → hợp lệ theo AGENTS.md (“Bài legacy (không có evidence) sửa trực tiếp được”).
- Front matter 30 bài không đổi; thân bài nhánh == thân bài gốc + đúng các cặp `[chữ](đích)` bọc quanh chữ có sẵn (bỏ cú pháp liên kết ra là giống hệt bản gốc).
- 76 liên kết / 67 đích khác nhau. Mọi đích: là đường dẫn nội bộ, **tồn tại trong bản build main** (`site-baseline`), không phải trang meta-refresh, không nằm trong cột `old_url` của `slug-redirect-registry.csv`. Ratchet liên kết tới trang chuyển hướng giữ nguyên 4 (`check-slug-redirects.py --from-source` trên cây merge).
- Chồng lấn với main (3 tệp tự gộp, nội dung main + nhánh đều còn):
  - `_posts/2026-09-18-cau-long-bien-va-khu-long-bien-bang-xe-may.md`: main #215 thêm ở dòng 14 `[cầu Long Biên cùng khu vực quanh nó]({{ '/du-lich/long-bien/' | relative_url }})`; L1 thêm ở dòng 46 `[quận Long Biên](/du-lich/long-bien/)` → **cùng một đích xuất hiện 2 lần** sau merge, trái quy tắc R4 của chính `check-link-patch.py` (“không đích nào xuất hiện 2 lần trong bài”). Thử trong scratch: bỏ lớp bọc ở dòng 46 → còn 1 lần, `validate --scope chunk` PASS, `validate_faq` 0 lỗi.
  - `_posts/2026-09-18-kham-pha-khu-ba-dinh-bang-xe-may.md` và `_posts/2026-09-20-thue-xe-may-quan-hoan-kiem-gan-pho-co.md`: không trùng đích, không đoạn nào có >1 liên kết do merge tạo ra.
- Bản vá `link-patches/1` gốc không được commit; vết kiểm toán nằm ở `autopilot/batch-log.csv` (30 hàng L1, ghi từng anchor → đích).

---

## 8. Lớp đính chính BLG-00614 và `404.html`

**`_data/legal-notices.json`**: thêm mã `CLASS_B1_TERM` (B1 gồm xe hạng A1; A1/A/B1 không thời hạn — Điều 57 khoản 1 điểm c, khoản 5 điểm a Luật 36/2024/QH15) và gắn vào bài BLG-00614. Nguồn `Văn bản hợp nhất 55/VBHN-VPQH`, URL `https://vanban.chinhphu.vn/?docid=217295&pageid=27160` — **trùng nguồn** với hai mã `A1_AGE`, `CLASS_A1_A` đã có trên main. Main không đổi tệp này từ merge-base → áp sạch. `test_legal_notices` PASS trên cây merge. BLG-00614 vẫn lệch hash trên main (`validate --scope full`: `QA BLG-00614 content_sha256 không khớp…`) nên lớp đính chính vẫn là biện pháp đúng quy trình (AGENTS.md, mục QA modes).

**`404.html`** (+33 dòng): đoạn `<p id="nf-suggest" hidden>` + script đọc đoạn cuối của đường dẫn, tạo liên kết `/tim-kiem/?q=<các từ>`; không chuyển trang, trang vẫn 404. `tim-kiem.html` và `assets/js/site-search.js` (đọc `?q=`, dòng 168) có trên main; main không đổi `404.html` từ merge-base → áp sạch.
Điểm đã lỗi thời: tính năng được viết cho “URL cũ đã gỡ (404)” và câu chữ hiển thị là “Một số bài đã đổi địa chỉ (đường dẫn được sửa lại chữ “đ”)”. Từ #213 (21/11) toàn bộ 1.404 URL cũ đã có lại trang chuyển hướng nên người vào URL cũ không còn rơi vào 404; số đo “1.223/1.408 (86,9%)” trong PR không còn áp dụng. Tính năng vẫn vô hại và hữu ích cho URL gõ sai, nhưng câu giải thích nên trung tính.

---

## 9. Dữ liệu Google Search Console trong PR (giá trị cao, chỉ có ở nhánh này)

Thư mục `reports/factory/seo-master/gsc/` — metadata từ `gsc-snapshot.json` (`schema gsc-snapshot/1`):
- **Property**: `https://blog.thuexemaynguyentu.com/` (URL-prefix; `SEO_CHECKPOINT.json` ghi quyền siteOwner).
- **Connector**: “Seo_key MCP (Google Search Console Performance report)”; **fetched_on** 2026-11-17; `data_state: final`; type `web`.
- **Kỳ chính**: 2026-10-08 → 2026-11-15 (39 ngày; property có dữ liệu từ 08/10). Tổng: 1.967 click · 105.973 lượt hiển thị · CTR 1,86% · vị trí TB 7,8.

| Tệp | Chiều | Kỳ | Hàng | Bytes | sha256 (đã đối chiếu với snapshot — KHỚP) |
|---|---|---|---|---|---|
| `gsc-pages-2026-10-08_2026-11-15.csv` | page | 08/10–15/11 | 4.100 | 421.822 | `0f2eb789…9fcb1b` |
| `gsc-queries-2026-10-08_2026-11-15.csv` | query | 08/10–15/11 | 2.178 | 98.968 | `0fe6d5b1…e18b59` |
| `gsc-page-query-2026-10-08_2026-11-15.csv` | page×query | 08/10–15/11 | 2.617 | 354.776 | `cd3d5202…0c725f` |
| `gsc-daily-url-groups-2026-10-08_2026-11-15.csv` | date×nhóm URL | 08/10–15/11 | 114 | 3.778 | `b66cc3d8…00eeb6` |
| `gsc-pages-2026-10-19_2026-11-15.csv` | page | 28 ngày | 4.040 | 417.007 | `0e32079f…116629` (1.791 click / 97.432 hiển thị) |
| `gsc-pages-2026-11-09_2026-11-15-vs-prev.csv` | page, so tuần trước | 09–15/11 vs 02–08/11 | 2.610 | 288.676 | `93eb9f9a…3322de` (375 vs 478 click) |
| `gsc-snapshot.json` | metadata | — | 183 dòng | — | — |

Kèm theo: `autopilot/index-inspection.csv` (90 URL, URL Inspection API ngày 17/11). JSON thô của connector **không** được commit (chỉ có CSV đã đổi định dạng + tên `raw_file`).
Đối chiếu nội bộ: tổng theo trang 1.986 click / 111.080 hiển thị (cao hơn tổng property — bình thường với GSC); nhóm ngày: `other` 1.427 click, `old-retired` 519 click / 24.249 hiển thị, `new-migrated` 38, `old-migrated` 2; hàng theo truy vấn chỉ cộng được 101 click (Google ẩn truy vấn hiếm, đã ghi chú trong snapshot).

Vì sao quan trọng: `reports/factory/seo-master/batch-2026-11-27.md`, `recommendations-2026-11-27.md`, `long-tail-2026-11-27.md` và `deployment-verification.md` trên main đều ghi Search Console của blog “chưa xác minh / UNKNOWN”; `restore-slug-stubs-20261121.md` trích số GSC 22/8–19/11 nhưng không commit tệp dữ liệu. Nếu nhánh PR bị xóa mà chưa gộp thì snapshot này mất (không nhánh `origin/*` nào khác chứa `gsc/gsc-snapshot.json`).

---

## 10. Công cụ và báo cáo: còn dùng được không, lỗi thời chỗ nào

- `scripts/seo/import-gsc-snapshot.py`: chỉ đổi định dạng JSON thô → CSV, không gọi mạng, đầu ra xác định. Dùng lại được cho snapshot mới.
- `scripts/seo/build-seo-master-matrix.py`: chạy thử trên cây merge + `site-baseline` → exit 0, 7.122 hàng. So `autopilot/matrix-summary.json` đã commit với bản vừa sinh: `NO_CONTENT_IMAGE` 6.319 → **5.033** (do #223 thêm ảnh thật vào 1.286 bài), `HAS_PRICE_NOTICE_LAYER` 45 → **13** (do #216/#218 đồng bộ giá). Tức `MASTER_SEO_MATRIX.csv` đã commit **lỗi thời** so với main.
- `url-inventory.csv` / `inventory-summary.json` trong PR (7.122 hàng, 6.319 bài, RedirectStub 4): mới hơn bản trên main (01/11) nhưng thiếu BLG-06413 (main có 6.320 tệp `_posts`) và 1.404 stub vừa khôi phục; đồng thời main đã đổi `scripts/seo/enrich-inventory.py` ngày 27/11 (`fbfd2849b`) sau khi cả hai bản được sinh.
- `scripts/seo/check-link-patch.py`: đã có R0 (từ chối bài có evidence). Dùng lại được cho lô L2.
- Tài liệu trạng thái trong PR đã lỗi thời so với main:
  - `SEO_ISSUES.csv` ISS-01 (P0, `BLOCKED_OWNER_DECISION`, “URL cũ 404”) → đã giải quyết bởi #213.
  - ISS-11 (“bài không có ảnh”, `OWNER_REVIEW`) → đã xử lý phần lớn bởi #220/#223.
  - `SEO_PROGRESS.md` mục 1/5/6 (main `e3bf094c`, “0 URL deploy”, cổng chủ ISS-01), `SEO_CHECKPOINT.json` (`base_main_sha 150966be`, `owner_gates`).
  - `SEO_CHECKPOINT.json` lô **B02** `IN_PROGRESS` (“audit 30/30, phản biện 8/29”, `batch_file: scratchpad work/batch2.json`): dữ liệu nằm ở scratchpad của phiên cũ, **không có trong repo** → coi như mất, phải dựng lại từ matrix. Lô **L2** `TODO`.
  - PR body và checkpoint ghi 7.121 URL, tệp matrix/inventory thực có 7.122 hàng.
  - `docs/SEO-MASTER.md` (dòng 181 trên nhánh) nhắc `SEO_FINAL_REPORT.md` — tệp này không tồn tại trong PR.
- `autopilot/prepared-patches/BLG-00614.json` (8 edit) và `BLG-00870.json` (12 edit): bản vá `revise-patches/1` chuẩn bị sẵn, CHƯA áp dụng vì evidence hai bài lệch hash. Cả hai nằm trong 28 hàng `ELIGIBLE_PROPOSAL_AWAITING_OWNER_APPROVAL` của `content-fix-blocked.csv`. Bản vá BLG-00614 dẫn “Thông tư 108/2026/TT-BCA ngày 29/6/2026” (trùng mã `TT_SAT_HACH` đã có trong `_data/legal-notices.json`).

---

## 11. Khuyến nghị theo thành phần

| # | Thành phần | Khuyến nghị | Lý do |
|---|---|---|---|
| A | `reports/factory/seo-master/gsc/**` + `scripts/seo/import-gsc-snapshot.py` + `autopilot/index-inspection.csv` | **REBASE_AND_MERGE** (hoặc CHERRY_PICK các đường dẫn này nếu phần còn lại bị hoãn) | dữ liệu GSC duy nhất của blog trong repo; áp sạch; không xuất bản |
| B | B01: 18 `_posts` + 18 `data/qa` + `reports/qa-audit/revise/revise-20261118-seo-b01.json` | **REBASE_AND_MERGE** (ba nhóm tệp phải đi CÙNG nhau, không tách) | đúng công cụ, hash khớp, verify + rescore PASS trên cây merge |
| C | `_data/post-modified.json` | **Sinh lại sau khi gộp main** (`build-post-modified.py`), không lấy bản của bên nào | tệp sinh máy, xung đột duy nhất |
| D | L1: 30 bài legacy | **REBASE_AND_MERGE** + bỏ 1 liên kết trùng ở bài Long Biên (còn 75) | hợp lệ; 1 trùng đích do #215 |
| E | `_data/legal-notices.json` (`CLASS_B1_TERM`) | **REBASE_AND_MERGE** | áp sạch, cùng nguồn đã dùng |
| F | `404.html` | **REBASE_AND_MERGE**, nên sửa câu chữ cho trung tính | tiền đề “URL cũ 404” đã hết từ #213 |
| G | `scripts/seo/build-seo-master-matrix.py`, `check-link-patch.py` | **REBASE_AND_MERGE** | chạy được trên main mới |
| H | `MASTER_SEO_MATRIX.csv`, `autopilot/matrix-summary.json`, `url-inventory.csv`, `inventory-summary.json`, 3 CSV liên kết/từ khóa, `SEO_*`, `docs/SEO-MASTER.md` | **REBASE_AND_MERGE rồi làm mới** bằng commit tiếp theo | là ảnh chụp 17–18/11, lỗi thời so với main |
| I | `autopilot/prepared-patches/*.json`, `B01-findings.json`, `batch-log.csv` | **REBASE_AND_MERGE** (giữ làm hồ sơ; KHÔNG áp dụng bản vá) | chờ chủ duyệt reattest |

Không chọn **MERGE_AS_IS** (GitHub không gộp được khi còn xung đột; `mergeable_state: unknown`). Không chọn **CLOSE** (mất GSC + 48 bài đã QA + công cụ).

### Các bước chính xác (không force push, đúng AGENTS.md quy tắc 9 và 10)

Cách 1 — giữ PR #212 (ưu tiên, giữ lịch sử review):
```
git fetch origin
git switch claude/seo-autopilot-7000-articles-a4kjcy
git merge origin/main                       # nhánh từng làm đúng cách này ở 91bd5082; chỉ xung đột _data/post-modified.json
python3 scripts/seo/build-post-modified.py  # kỳ vọng "OK … 307 bài"
python3 scripts/seo/build-post-modified.py --check
# bài Long Biên, dòng 46: "là [quận Long Biên](/du-lich/long-bien/), nơi" -> "là quận Long Biên, nơi"
git add -A && git commit                     # commit merge
python3 scripts/factory/validate.py --scope chunk
python3 scripts/factory/revise-published.py verify --backup reports/qa-audit/revise/revise-20261118-seo-b01.json
python3 scripts/faq/validate_faq.py
python3 scripts/factory/check-slug-redirects.py --from-source
TZ=UTC jekyll build --destination <site>     # bước sau, khi được phép build
python3 scripts/seo/check-regressions.py … ; scripts/factory/check-built-links.py --site <site> ; check-slug-redirects.py --site <site> ; check-site-urls.py --site <site> --root .
git push origin claude/seo-autopilot-7000-articles-a4kjcy      # push thường
# chờ Quality gate XANH trên đúng HEAD mới -> squash-merge #212 -> Pages deploy SUCCESS -> kiểm URL live 200
```
Cách 2 — nếu phiên không được push vào nhánh PR: gộp `origin/claude/seo-autopilot-7000-articles-a4kjcy` vào nhánh chiến dịch với đúng cách giải như trên, mở PR mới, rồi đóng #212 với ghi chú “superseded by #…”. Không xóa nhánh PR trước khi nội dung đã ở main.

Sau merge (commit riêng): build → `scripts/seo/build-inventory.py` → `enrich-inventory.py` → `build-seo-master-matrix.py --site <site>`; cập nhật `SEO_ISSUES.csv` (ISS-01 → RESOLVED bởi #213; ISS-11), `SEO_PROGRESS.md`, `SEO_CHECKPOINT.json` (B01/L1 → deployed, B02 → phải dựng lại), `SEO_CHANGELOG.md` (“Deploy: …”), sửa tham chiếu `SEO_FINAL_REPORT.md`.

Hoàn tác nếu cần: `python3 scripts/factory/revise-published.py rollback --backup reports/qa-audit/revise/revise-20261118-seo-b01.json` rồi `build-post-modified.py`; hoặc `git revert <squash commit>`.

---

## 12. Issue #211 — “A typical workflow with blog”

- Tác giả `guerrerojordan250` (`author_association: NONE`), tạo 2026-11-17T16:01:39Z, 0 bình luận, 0 nhãn, 0 PR liên kết.
- Toàn bộ nội dung: lời cảm ơn chung chung + lời mời “join through the community registration page” trỏ tới một liên kết rút gọn bên thứ ba (`go.compile7.org/…`). Không mô tả lỗi, không yêu cầu, không liên quan tới repo.
- Kết luận: **nhiễu/spam quảng bá**, không hành động được. Không mở liên kết. Có thể đóng với `state_reason: not_planned` (tùy chủ: báo spam/khóa issue). Không cần sửa gì trong repo.

---

## 13. Bảng trạng thái

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| PR #212 Quality gate trên head `6509741e` | DONE | run #1750 (id 44248214639) success, 2 job success |
| Review Codex P1/P2 | DONE | 2 thread `is_resolved: true`; R0 và `SAME_AS_TITLE` có trong mã nhánh |
| PR #212 merge vào main / deploy | PENDING | `state: open`; 0/97 tệp trùng main; chậm 22 commit |
| Khả năng merge không xung đột | FAILED | `git merge-tree`: CONFLICT `_data/post-modified.json` |
| B01 đi qua `revise-published.py` + sao lưu | DONE | `reports/qa-audit/revise/revise-20261118-seo-b01.json`, 18 entry, `hashcheck.py` ALL OK |
| Hash evidence B01 sau merge | DONE | verify trên cây merge: ok true / 18 / []; `validate --scope chunk` PASS; full: 596 lỗi trùng main |
| L1 hợp lệ (legacy, không evidence, đích tồn tại) | DONE | `l1check.py`: 30 EXISTING, 76 liên kết, PROBLEMS [] |
| L1 sau merge không trùng đích | PARTIAL | 1 trùng `/du-lich/long-bien/` ở bài Long Biên |
| Lớp đính chính `CLASS_B1_TERM` (BLG-00614) | PENDING | chỉ có trên nhánh; `test_legal_notices` PASS trên cây merge |
| `404.html` gợi ý tìm bài | PENDING | chỉ có trên nhánh; câu chữ lỗi thời sau #213 |
| Dữ liệu GSC 08/10–15/11 | PENDING | chỉ có trên nhánh PR; sha256 6 CSV khớp snapshot |
| `MASTER_SEO_MATRIX.csv`, inventory, `SEO_*` | STALE | summary lệch (6319→5033, 45→13); ISS-01/ISS-11 đã xử lý trên main |
| Lô B02 (30 bài) | STALE | chỉ còn dòng `IN_PROGRESS` trong checkpoint; dữ liệu ở scratchpad phiên cũ |
| Lô L2 | PENDING | `SEO_CHECKPOINT.json`: TODO |
| Khôi phục trang chuyển hướng URL cũ (“không thuộc PR”) | DONE | #213 `2164b6758`; registry 1.408 MIGRATED / 0 RETIRED |
| Reattest 28 bài ELIGIBLE + bản vá BLG-00614/00870 | BLOCKED | cần chủ duyệt `reattest-legacy-qa.py apply`; hai bài vẫn lệch hash |
| Kiểm bản build của cây đã merge | NOT_VERIFIED | không được chạy Jekyll ở bước này |
| Tính đúng dữ kiện bên thứ ba trong 92 edit B01 | NOT_VERIFIED | chỉ kiểm cấu trúc/QA; nguồn do PR khai ở `B01-findings.json` |
| URL live / trạng thái index hiện tại | NOT_VERIFIED | host production không truy cập được từ container |
| Lời khai chủ duyệt trong PR | NOT_VERIFIED | chỉ có văn bản PR + `approval_ref` trong sao lưu |
| Issue #211 | STALE | spam, không có việc để làm; đóng `not_planned` |

---

## 14. Findings (chi tiết ở đầu ra có cấu trúc)

- **PR212-01 (P1)** B01 + L1 + lớp đính chính đã QA xong từ 18/11 nhưng chưa vào production.
- **PR212-02 (P1)** Snapshot Search Console của blog và công cụ nhập chỉ nằm trên nhánh PR chưa gộp.
- **PR212-03 (P2)** Xung đột `_data/post-modified.json` (tệp sinh máy).
- **PR212-04 (P3)** Liên kết trùng đích ở bài Long Biên sau merge.
- **PR212-05 (P2)** Báo cáo/ma trận SEO trong PR lỗi thời so với main.
- **PR212-06 (P3)** Câu chữ `404.html` dựa trên tiền đề đã hết.
- **PR212-07 (P2)** BLG-00614 / BLG-00870: bản vá sẵn nhưng bị chặn bởi reattest chờ chủ duyệt.
- **PR212-08 (P3)** Lô B02 dở dang không còn dữ liệu; L2 chưa làm.
- **PR212-09 (P3)** Issue #211 là spam, còn mở.
- **PR212-10 (P2)** Bản build của cây đã merge chưa được kiểm (cần build trước khi merge).

---

## 15. Tệp scratch để bước sau dùng lại

Thư mục `<scratchpad>/audit/pr212/`:
- `merged/` — bản sao cây đã merge (tree `e1a9023d…`), đã sinh lại `post-modified.json` và đã thử bỏ liên kết trùng ở bài Long Biên; `MASTER_SEO_MATRIX.csv` + `autopilot/matrix-summary.json` trong đó đã bị chạy thử sinh lại (không dùng làm nguồn).
- `post-modified.resolved.json` — bản giải xung đột (307 bài).
- `post-modified.conflicted.json` — bản có marker để đối chiếu.
- `hashcheck.py`, `l1check.py`, `b01-edits.txt` (92 edit), `validate-chunk-merged.log`, `validate-full-merged.log`, `validate-full-main.log`, `targeted-tests-merged.log`, `MASTER_SEO_MATRIX.committed.csv`, `matrix-summary.committed.json`.
