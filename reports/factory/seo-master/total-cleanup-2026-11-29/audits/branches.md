# Audit nhánh remote — thuexemayhanoi/blog (khu vực: branches)

- Thời điểm audit: 2026-11-28/29 (UTC). HEAD kiểm tra: `origin/main` = `2c1798039a7dea89bd976c2ab18887ce9a514543`.
- Chế độ: CHỈ ĐỌC. Không sửa/tạo/xóa tệp tracked, không commit/push/checkout, không ghi gì lên GitHub. `git status --short` sau khi xong: 0 dòng.
- Tệp kết quả:
  - Bảng đầy đủ 240 dòng: `<scratchpad>/audit/branches.csv` (cột: branch,last_commit_date,pr,pr_state,contained_in_main,class,note)
  - Tập xóa được (227 nhánh, kèm tip SHA để khôi phục): `<scratchpad>/audit/branches-deletable.txt`
  - Tip SHA của mọi nhánh: `<scratchpad>/audit/branches-tips.tsv`
  - Dữ liệu trung gian: `br_analysis.json`, `br_deep.json`, `br_pullrefs.txt`, `br_remote_heads.txt`, `br_pr2commit.json`, `sync-matrix-plan.json` (cùng thư mục audit)

## 1. Tóm tắt

| Lớp | Số nhánh | Ý nghĩa |
|---|---:|---|
| MERGED_SQUASH | 195 | PR đã merge (squash), tip nhánh == head PR (riêng #196: tip = head PR + merge main, không thêm gì) |
| MERGED_ANCESTOR | 14 | tip là tổ tiên của main: 10 nhánh PR (#1,#5,#14,#15,#17,#19,#37,#39,#40,#41) + 3 nhánh không PR + nhánh làm việc hiện tại |
| OPEN_PR | 9 | #212, #200, #83 (không draft); #38, #36, #35, #27, #26, #25 (draft) |
| CLOSED_UNMERGED_PR | 4 | #133, #88, #81, #16 — không mất việc có giá trị |
| NO_PR_UNIQUE_WORK | 2 | `claude/seo-matrix-apply`, `audit/topical-authority-2026-10-13` |
| NO_PR_OBSOLETE | 15 | chẩn đoán/staging/backup/WIP đã có trong main hoặc vô giá trị |
| MAIN | 1 | `main` |
| **Tổng** | **240** | 239 nhánh trên GitHub + 1 ref theo dõi chỉ có ở local |

- Tập xóa được: **227 nhánh** (195 + 13 + 4 + 15). 212 nhánh khôi phục được (PR ref `refs/pull/N/head` hoặc tip nằm trên main); **15 nhánh không PR sẽ mất commit sau khi GitHub GC** (đã ghi tip SHA).
- Việc chưa merge còn giá trị: **PR #212** (lớn nhất), gốc pháp lý **BLG-00614** (PR #26 không merge thẳng được), 2 quy tắc focus của **PR #35**, 2 hàng matrix lệch còn sót từ phạm vi **PR #83**, WIP 217 bài legacy `claude/seo-matrix-apply`.
- Theo yêu cầu chủ website ("nếu không có GSC thì để cuối làm GSC"): phần làm mới dữ liệu Search Console của PR #212 (`import-gsc-snapshot.py`, `MASTER_SEO_MATRIX.csv`) xếp CUỐI; phần không phụ thuộc GSC (B01, L1, đính chính pháp lý, 404) không bị chặn bởi GSC vì snapshot 08/10–15/11 đã nằm sẵn trong nhánh.

## 2. Phương pháp và lệnh (tái lập được)

1. Kiểm kê ref: `git for-each-ref refs/remotes/origin` → 240 ref; `git ls-remote --heads origin` → 239 head. Khác biệt duy nhất: `origin/claude/charming-feynman-8m7uq0` chỉ tồn tại ở local (nhánh phiên làm việc, == main). Không ref nào lệch SHA giữa local và GitHub.
2. Map PR: `git ls-remote origin 'refs/pull/*'` → 218 `refs/pull/N/head` + 9 `refs/pull/N/merge` (9 PR mở). Trạng thái PR lấy từ GitHub MCP `list_pull_requests state=all` (3 trang, 100+100+18 = 218 PR): 205 merged, 9 open, 4 closed chưa merge (#133, #88, #81, #16). Khớp tip nhánh với head PR theo SHA: 217/218 khớp chính xác; #196 khớp theo tên (`fix/revise-price-groupA-20261027`, tip `69dcbf72d` = head PR `996a3e952` + merge main). Không PR nào có nhánh head đã bị xóa; không nhánh nào thuộc 2 PR.
3. Đối chiếu commit trên main: 189 PR có commit squash đuôi `(#N)`, 7 PR có merge commit `Merge pull request #N`, 9 PR squash/merge với tiêu đề riêng (#5 → `51e19f933`; #28 → `e0751b6bc`; #29 → `9266de402`; #30 → `062ab4379`; #31 → `57464eb9e`; #32 → `a7ecdc79c`; #33 → `62c92100b`; #34 → `15a24a758`; #42 → `b96f69f73`).
4. Kiểm tra "đã nằm trong main" ba tầng (script `br_analyze.py`, `br_deep.py`):
   - tầng 1: `git merge-base --is-ancestor` (15 ref là tổ tiên, gồm main);
   - tầng 2: `git merge-tree --write-tree origin/main origin/<b>` → cây kết quả == cây main (53 nhánh: merge là no-op);
   - tầng 3 (cho 172 nhánh còn lại, vì squash + main sửa tiếp nên merge-tree báo conflict): với từng đường dẫn nhánh đổi so với merge-base, so blob nhánh với (a) blob hiện tại của main, (b) mọi blob từng có ở đường dẫn đó trong lịch sử first-parent của main (`git log --raw --no-abbrev --first-parent`, 160.645 dòng), (c) `git merge-file` 3 chiều. 139 nhánh PR đã merge đạt 100% đường dẫn "đã có trong main"; 8 nhánh PR đã merge còn dư do main sửa tiếp (5 nhánh) hoặc do main cố ý đảo lại (3 nhánh retire, xem mục 6).
5. Với nhánh chưa merge: đọc commit, diff, PR (get / comments / review threads / check runs) và đối chiếu trạng thái hiện tại của main; ID bài trong draft đối chiếu `data/content-matrix.csv`.

Giới hạn: host production không truy cập được từ container → mọi nhận định "live" là NOT_VERIFIED; bản build Jekyll baseline (`BUILD_EXIT=0`) được dùng thay cho live khi cần xem HTML render.

## 3. Nhánh có việc chưa merge còn giá trị

### 3.1 PR #212 — `claude/seo-autopilot-7000-articles-a4kjcy` (OPEN, không draft, `mergeable_state=dirty`)
- 10 commit, 97 tệp, +26.996/−642; merge-base `150966be5` (17/11); main đã đi thêm 22 commit.
- Quality gate trên head `6509741e` ngày 18/11: cả 2 job SUCCESS (run 44248214639). 2 thread review của Codex (P1 check-link-patch, P2 `=TITLE`) đều `is_resolved=true`, sửa ở `6509741e`.
- Việc độc nhất, CHƯA có trên main:
  - **B01**: sửa nội dung 18 bài PUBLISHED qua `revise-published.py` (92 edit; backup `reports/qa-audit/revise/revise-20261118-seo-b01.json`, approval_ref `OWNER-SEO-AUTOPILOT-2026-11-17`; 18 tệp `data/qa/BLG-*.json` chấm lại). ID: BLG-00999, 01173, 01246, 01248, 01688, 01999, 02181, 03429, 04344, 04559, 04570, 04573, 04684, 04686, 04725, 05172, 05259, 05997. Đã kiểm: cả 18 bài và 18 evidence **không bị main đổi** từ merge-base (blob main == blob merge-base) → lô còn áp được nguyên vẹn. 0/92 edit chạm giá/cọc/phí trễ/bảo hiểm.
  - **L1**: 76 liên kết nội bộ trong 30 bài legacy (không evidence).
  - `_data/legal-notices.json`: thêm mã `CLASS_B1_TERM` cho BLG-00614 (xem 3.2).
  - `404.html`: gợi ý tìm bài theo từ trong đường dẫn.
  - Dữ liệu Search Console thật 08/10–15/11 (`reports/factory/seo-master/gsc/*`, 7 tệp) — **main hiện không có thư mục `gsc/` nào**; công cụ `scripts/seo/import-gsc-snapshot.py`, `build-seo-master-matrix.py`, `check-link-patch.py`; `MASTER_SEO_MATRIX.csv`, `SEO_CHECKPOINT.json`, `SEO_ISSUES.csv`, `autopilot/prepared-patches/BLG-00614.json`, `BLG-00870.json`.
- Xung đột thật khi merge (`git merge-tree`): **chỉ 1 tệp** `_data/post-modified.json` — là đầu ra xác định của `scripts/seo/build-post-modified.py` (sinh lại được). 3 bài legacy đổi ở cả hai phía (#215 trên main) và `docs/SEO-MASTER.md` tự merge sạch.
- Lưu ý: các báo cáo sinh máy trong PR (`url-inventory.csv`, `inventory-summary.json`, `MASTER_SEO_MATRIX.csv`) đã cũ so với main 27/11 → sinh lại sau khi merge; phần làm mới GSC để cuối chiến dịch.
- Không tự merge: AGENTS.md (mục 2026-10-29) nói rõ ủy quyền mở lại sản xuất không phải ủy quyền "cưỡng ép merge PR cũ".

### 3.2 BLG-00614 — PR #26 `fix/p0-license-facts-2026-10-14` (OPEN draft) và bằng chứng ở `audit/topical-authority-2026-10-13`
- Bài `_posts/2026-09-27-cac-hang-bang-lai-xe-may-tai-viet-nam.md` trên main vẫn là blob `1328f3a1…` (đúng blob được audit 13/10; main chưa đổi byte nào):
  - dòng 25: "Độ tuổi tối thiểu để được cấp bằng A1 là 16" (đúng: 18 — Điều 59 khoản 1 Luật 36/2024/QH15);
  - dòng 33: B1 "không bao gồm mô tô hai bánh…" (đúng: B1 gồm cả xe hạng A1 — Điều 57 khoản 1);
  - dòng 37: giấy phép "có thời hạn theo quy định, đến hạn phải đổi" (đúng: A1/A/B1 không thời hạn — Điều 57 khoản 5).
- Lớp đính chính trên main (`_data/legal-notices.json`): BLG-00614 chỉ có mã `A1_AGE`, `TT_SAT_HACH`. Kiểm trên bản build baseline (`site-baseline/an-toan-phap-ly/2026/09/27/cac-hang-bang-lai-xe-may-tai-viet-nam/index.html`): khối "Lưu ý cập nhật pháp lý" có hiển thị tuổi A1 = 18, nhưng **không có** đính chính phạm vi B1 và thời hạn; câu sai B1 và "A1 là 16" vẫn nằm trong thân bài.
- PR #26 sửa tay `_posts/` của bài PUBLISHED có evidence (`data/qa/BLG-00614.json`) → trái AGENTS.md ("Không sửa tay `_posts/` của bài PUBLISHED"; evidence lệch hash phải qua `reattest-legacy-qa.py` trước, hoặc `revise-published.py --domain-drift`, chủ duyệt). Không merge thẳng được. Bản vá chuẩn đã soạn sẵn trong PR #212: `reports/factory/seo-master/autopilot/prepared-patches/BLG-00614.json` (schema `revise-patches/1`).
- Trạng thái: sai pháp lý còn sống trong thân bài; giảm nhẹ một phần bằng notice A1_AGE; đính chính B1/thời hạn (`CLASS_B1_TERM`) chỉ có trong PR #212 chưa merge.

### 3.3 PR #35 — `fix/premium-theme-wcag-contrast-2026-10-14` (OPEN draft)
- Phần tương phản chữ mờ: main đã sửa bằng giá trị khác (`assets/css/tokens.css:34` `#6b6b6b`, `:114` `#9a9a9a`, wave4 31/10) → phần này của PR lỗi thời và conflict.
- Phần còn thiếu trên main: `assets/css/base.css:90-92` có `button:focus { outline: none; }` (độ đặc hiệu 0,1,1) đè lên quy tắc chung `:focus-visible` ở `base.css:127-130` (0,1,0) → thẻ `<button>` không có quy tắc riêng sẽ mất vòng focus bàn phím. PR #35 thêm `button:focus-visible { outline: 3px solid var(--color-primary); outline-offset: 3px; }` và `.form-select:focus-visible, .form-input:focus-visible { outline: 2px …; }` (main ở `components.css:1073-1078` chỉ có box-shadow). Hai quy tắc này vẫn áp sạch (merge-file: `would_add_change`).
- Đề xuất: PR mới chỉ gồm 2 quy tắc focus (engine push → Quality gate mode full), rồi đóng #35.

### 3.4 PR #83 — `fix/cloudflare-slug-redirect-staging-20261024` (OPEN, `mergeable_state=unstable`)
- 17 commit, 9 tệp (+2.263): runbook Cloudflare 301, 2 CSV Cloudflare `DO-NOT-ACTIVATE` (1.410 dòng và 50 dòng), `scripts/seo/export-cloudflare-301.py`, `scripts/seo/repair-matrix-50-urls.py`, 3 báo cáo CSV, thêm test vào `test_slugify_vi.py`.
- Lỗi thời về chính sách: repo đã chọn `slugkit.py` + `migrate-slug-urls.py` (trang HTTP 200 + meta refresh + canonical; AGENTS.md: "KHÔNG phải HTTP 301"), matrix lệch sửa bằng `sync-matrix-urls.py` (#103, #141); runbook của PR ghi "không dùng meta-refresh" — ngược chính sách hiện hành; `repair-matrix-50-urls.py` là công cụ thứ hai cho cùng việc (trái "một quy tắc, một công cụ").
- Việc thật còn sót trong phạm vi "50 URL matrix" của PR: kiểm 50 hàng BLG-00820…00869 trên main → **48 khớp, 2 còn lệch**: BLG-00858 (`expected_url`/`canonical_url` = `/hoi-dap/2026/09/29/thue-xe-may-o-ha-noi-gia-bao-nhieu-mot-ngay/`, permalink thật `/hoi-dap/2026-09-29-thue-xe-may-o-ha-noi-gia-bao-nhieu-mot-ngay/`) và BLG-00859 (`…/2026/09/29/thue-xe-tuan-co-re-hon-thue-ngay-khong/` so với `/hoi-dap/2026-09-29-thue-xe-tuan-co-re-hon-thue-ngay-khong/`). Công cụ chuẩn xác nhận: `python3 scripts/factory/sync-matrix-urls.py plan --ids BLG-00858,BLG-00859 --out <scratch>` → `planned 2, eligible 2, ELIGIBLE_PROPOSAL_AWAITING_OWNER_APPROVAL` (manifest: `sync-matrix-plan.json` trong thư mục audit; không ghi gì vào repo).

### 3.5 `claude/seo-matrix-apply` (không PR, 2 commit, 14/10)
- Commit cuối tự ghi: "wip(seo-matrix): bài legacy đã sửa theo matrix, CHƯA kiểm duyệt độc lập — không merge" (chủ website yêu cầu ngừng phiên).
- 217 tệp, +1.236/−1.174; cả 217 đều là bài legacy không có `data/qa/<ID>.json`. Nội dung: liên kết nội bộ theo matrix, mở bài trả lời thẳng, gỡ khẳng định/giá chưa kiểm chứng (ví dụ ở `_posts/2026-09-13-kinh-nghiem-thue-xe-may-ha-noi.md` main vẫn còn dòng 298 "Phí đỗ xe: Thường từ 2.000 - 5.000 VNĐ/giờ", dòng 333-334 "Tất cả xe được bảo dưỡng định kỳ", "Không phát sinh phí ẩn").
- Kiểm định lượng: 1.156/1.165 dòng mà WIP viết lại vẫn còn nguyên văn trên main → việc này CHƯA vào main. 27 tệp đã bị main sửa tiếp, 21 tệp trùng với PR #212 (L1).
- Rủi ro: chưa kiểm duyệt; chính sách kinh doanh đã đổi sau 14/10 (giá 23/10, cọc 27/10, phí trễ/không bảo hiểm/không hoàn tiền 21/11); liên kết thêm vào có thể trỏ URL cũ đã di trú (gate `check-slug-redirects.py` ngưỡng ratchet chỉ giảm). Không merge nguyên trạng; dùng làm nguồn đề xuất cho lô legacy sau khi rà lại.

### 3.6 `audit/topical-authority-2026-10-13` (không PR, 19 commit, 14/10)
- 15 tệp chưa từng có trên main: `reports/topical-authority/2026-10-13…14-*` (kiểm kê 3.039 URL, 483 bài legacy, ma trận phủ chủ đề, hàng đợi rà intent, 3 phát hiện pháp lý L01–L03 về BLG-00614) và `docs/AI-CONTENT-COLLISION-GUARD-V2.md` (ghi rõ "DESIGN ONLY… NOT INTEGRATED, NOT TESTED").
- Ảnh chụp lịch sử (matrix khi đó 2.962 hàng; nay 6.413). Phần thiết kế chống trùng đã được thay bằng gate G9 (#69). Giá trị còn lại: hồ sơ gốc của L01–L03 (vẫn chưa sửa gốc, xem 3.2). Không cần merge; giữ nhánh đến khi BLG-00614 sửa xong hoặc chủ quyết định lưu trữ/xóa.

## 4. PR mở khác — lỗi thời, nên đóng (cần quyền ghi GitHub, không làm ở bước này)

| PR | Nhánh | Kết luận | Bằng chứng |
|---|---|---|---|
| #200 | `ops/finish-slug-d-20261028` | Đã thay bằng #201 + #202 (merged) | 195/195 đường dẫn đổi trùng main hoặc blob trong lịch sử main |
| #38 (draft) | `webmcp/ask-site-pilot-20261017` | Đã thay bằng #39 (merged) | main có `assets/js/webmcp-ask-site.js`, `scripts/tests/test-webmcp.cjs`, `docs/WEBMCP-PILOT.md`; PR sẽ thêm workflow thứ 8 `webmcp-smoke.yml` ngoài 7 hợp đồng |
| #36 (draft) | `docs/premium-theme-matrix-2026-10-14` | Tài liệu số liệu 14/10 (baseline 3.100 trang) | chỉ 2 tệp prose; STALE |
| #27 (draft) | `feature/p1-rental-procedure-hub-2026-10-14` | Thân hub dài + FAQ, trái hợp đồng hub-intro hiện hành | `scripts/seo/validate-hub-intros.py`: hub con 80–190 từ, không chữ số; main đã viết lại intro (wave4), conflict `thue-xe/thu-tuc.md` |
| #25 (draft) | `feature/p1-gia-thue-hub-pilot-2026-10-13` | như #27 | conflict `thue-xe/gia-thue.md` |
| #83 | xem 3.4 | đóng sau khi xử lý 2 hàng matrix bằng công cụ chuẩn | |
| #26 (draft) | xem 3.2 | đóng sau khi BLG-00614 sửa gốc qua công cụ chuẩn | |
| #35 (draft) | xem 3.3 | đóng sau khi port 2 quy tắc focus | |

## 5. PR đóng chưa merge (4) — không mất việc

| PR | Nhánh | Việc "độc nhất" còn lại | Đánh giá |
|---|---|---|---|
| #133 | `fix/test-reslug-borrow-20261026` | không (merge-tree no-op: cây == main) | xóa được |
| #88 | `feat/slug-migration-pilot-20261024` | 155/209 đường dẫn trùng main; 53 tệp matrix/QA/registry đã tiến hóa; 1 tệp chưa từng lên main: `reports/qa-audit/migrate/migrate-20261024-pilot.json` (backup của lô pilot-50 không bao giờ áp trên main; thay bằng #89 + #90 + lô b01…d14) | xóa được |
| #81 | `fix/hermetic-paused-factory-tests-20261024` | 3 tệp test fixture, thay bằng #82 | xóa được |
| #16 | `claude/slugify-d-fix` | 4/5 tệp trùng lịch sử main; thay bằng #19 rồi slugkit (#87) | xóa được |

## 6. Ghi chú riêng cho một số nhánh đã merge

- `feat/slug-retire-r01-20261028` (#205), `-r02` (#207), `-r03` (#208): đã merge rồi bị main **cố ý đảo lại** bằng #213 (quyết định chủ 2026-11-21 khôi phục 1.404 stub). Merge/cherry-pick lại các nhánh này sẽ xóa lại 469/468/468 stub. Xóa nhánh thì an toàn; tuyệt đối không merge lại.
- 5 nhánh merged còn "conflict" ở tầng tệp chỉ vì main sửa tiếp cùng tệp: `claude/fix-blg-02021-matrix-route` (#6, `data/content-matrix.csv`), `feature/premium-theme-editorial-2026-10-14` (#33, `_layouts/default.html`), `fix/slug-review-findings-20261024` (#91, `migrate-slug-urls.py`), `seo/pr-b-template-20261023` (#50, `_layouts/post.html`, `run-tests.py`), `seo/pr-n-legal-notices-20261023` (#49, `run-tests.py`). GitHub xác nhận merged với head == tip.
- Provenance: 36 SHA trong `reports/qa-audit/**` trên main (trường `head_at_apply`/`tool_commit`) không là tổ tiên của main mà chỉ nằm trên 34 nhánh (`feat/slug-migration-b01…b15`, `…d01…d14`, `feat/matrix-url-sync-s01-20261026`, `feat/slug-links-c02b-20261028`, `feat/slug-retire-stubs-20261027`, `ops/finish-slug-d-20261028`, `seo/deposit-02-20261023`). Hai trường này chỉ được GHI (grep `scripts/factory/*.py`: không lệnh git nào đọc lại); 4 SHA khác đã không tồn tại trong object DB ngay từ bây giờ mà gate vẫn chạy. Mọi `baseline_commit` (19), `bound_commit` (3), `head` (1) — các trường công cụ có đọc bằng `merge-base --is-ancestor` — đều là tổ tiên của main. Sau khi xóa nhánh, commit provenance vẫn còn ở `refs/pull/N/head` trên GitHub.
- Không workflow/script nào tham chiếu tên nhánh cũ (grep `.github`, `scripts`, `_config.yml`: 0 kết quả); các workflow push-driven (`factory-publish`, `factory-refill`, `factory-extract-rows`, `quality-gate`) lọc `branches: [main]`.

## 7. Nhánh không PR — lỗi thời (15)

| Nhánh | Ngày | Nội dung | Vì sao bỏ được |
|---|---|---|---|
| `claude/factory-idle-diagnosis` | 29/10 | 1 commit ops watchdog | đã lên main thành `91b2c9d64`; merge-tree no-op |
| `ops/diagnose-slug-d-two-20261028` | 28/10 | workflow chẩn đoán 1 lần, thêm rồi gỡ | diff ròng rỗng |
| `ops/revise-migrate-00485-20261028` | 28/10 | workflow ops 1 lần, thêm rồi gỡ | diff ròng rỗng |
| `staging/csv-memtest` | 03/10 | thử bộ nhớ, đã revert | diff ròng rỗng |
| `claude/seo-content-factory-ops-o1qhvk` | 17/10 | backup draft W1 (185 commit) | ròng = 5 draft BLG-05196…05200, đều PUBLISHED; 5 blob từng có trên main |
| `service-images` | 18/09 | `migrate-service-images.yml` | blob từng có trên main rồi bị gỡ; việc 1 lần đã xong |
| `staging/writer-1`, `-2`, `-3` | 03/10 | draft BLG-01094…01099 + registry cũ | 6 ID đều PUBLISHED; mọi blob có trong lịch sử main |
| `w1-drafts-staging` | 12/10 | 8 draft BLG-02463…02470 (tên tệp mất chữ đ) | 8 ID đều PUBLISHED |
| `w1-verify-b1` | 13/10 | 2 draft BLG-02619, 02620 | 2 ID đều PUBLISHED |
| `claude/reattest-tool-wip` | 12/10 | WIP của #9/#10/#12 | công cụ cuối đã ở main; 10/22 tệp trùng, 12 tệp là bản cũ hơn |
| `diag-dump` | 03/10 | 63 tệp `dump/BLG-*.json` + `diag-dump.yml` | chẩn đoán |
| `diag/factory-verify` | 28/09 | `diag-factory-tests.yml` + log | chẩn đoán |
| `img-binary-test` | 18/09 | 2 tệp nhị phân thử API | thử nghiệm |

Nhánh không PR là tổ tiên của main (MERGED_ANCESTOR, xóa được): `codex/seo-matrix-unmeasured-20261127`, `feature/p1-deposit-hub-owner-policy-2026-10-14`, `seo/wave4-2026-10-31`.

## 8. Tập xóa được và rủi ro

- 227 nhánh trong `branches-deletable.txt` (mỗi dòng: nhánh, tip SHA, lớp, PR, cách khôi phục).
  - 209 nhánh PR (195 squash + 10 ancestor + 4 PR đóng chưa merge) → khôi phục bằng nút "Restore branch" hoặc `refs/pull/N/head`.
  - 3 nhánh không PR là tổ tiên main → tip nằm trên main.
  - 15 nhánh NO_PR_OBSOLETE → sau khi xóa và GitHub GC thì không lấy lại được trừ khi giữ SHA (đã ghi).
- KHÔNG nằm trong tập xóa: `main`; 9 nhánh PR mở (xóa nhánh sẽ tự đóng PR); 2 nhánh NO_PR_UNIQUE_WORK; `claude/charming-feynman-8m7uq0` (nhánh phiên hiện tại, không có trên GitHub).
- Giai đoạn 2 (sau khi chủ đồng ý đóng PR): #200, #38, #36, #27, #25 → thêm 5 nhánh; #83, #26, #35 sau khi xử lý phần còn sót; #212 sau khi merge.
- Chưa kiểm được: cài đặt branch protection / auto-delete head branch của repo (NOT_VERIFIED); không có công cụ MCP xóa nhánh — xóa cần `git push origin --delete` với quyền push.
- Bước này KHÔNG xóa nhánh nào.

## 9. Bảng trạng thái

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Kiểm kê toàn bộ nhánh remote | DONE | 239 head trên GitHub == local; 240 ref local (1 chỉ local) |
| Map head-ref → PR (218 PR) | DONE | 217 khớp SHA, #196 khớp tên; 205 merged / 9 open / 4 closed |
| Kiểm tra chứa trong main | DONE | 3 tầng; `br_analysis.json`, `br_deep.json` |
| 195 MERGED_SQUASH + 13 MERGED_ANCESTOR | DONE | xóa được |
| 4 CLOSED_UNMERGED_PR | DONE | không mất việc |
| 15 NO_PR_OBSOLETE | DONE | xóa được, SHA đã ghi |
| PR #212 | PENDING | dirty; 1 conflict sinh lại được; gate xanh 18/11 trên head cũ |
| BLG-00614 / PR #26 | BLOCKED | cần reattest/revise chuẩn + chủ duyệt |
| PR #35 | PARTIAL | tương phản đã có trên main; 2 quy tắc focus còn thiếu |
| PR #83 | STALE (+2 hàng matrix PENDING) | chính sách đã đổi; BLG-00858/00859 ELIGIBLE chờ duyệt |
| PR #200, #38, #36, #27, #25 | STALE | đã thay thế / trái hợp đồng hiện hành |
| `claude/seo-matrix-apply` | PENDING | WIP chưa rà, chưa vào main |
| `audit/topical-authority-2026-10-13` | STALE | hồ sơ lịch sử |
| Nhánh retire r01–r03 | DONE (đã đảo trên main) | #213 |
| Provenance SHA trong manifest | DONE | không công cụ nào đọc; còn ở refs/pull |
| Xóa nhánh | PENDING | ngoài phạm vi bước chỉ đọc |
| Branch protection / auto-delete | NOT_VERIFIED | không truy vấn cài đặt repo |
| Trạng thái live của các URL liên quan | NOT_VERIFIED | host production không truy cập được |

## 10. Ghi chú trung thực về thao tác trong lúc audit

- `git merge-tree --write-tree` ghi object rời vào `.git/objects` (không đụng tệp tracked, không đổi ref).
- `sync-matrix-urls.py plan` chạy với `--out` trỏ vào thư mục scratch; repo sạch sau khi chạy.
- Trong thư mục scratch dùng chung `…/scratchpad/audit/` tôi đã chạy `rm -rf <audit>/tmp*` để dọn thư mục tạm do `br_deep.py` tạo (`tempfile.mkdtemp`). Glob này có thể đã khớp cả mục tên bắt đầu bằng `tmp` của auditor khác nếu có; tôi không xác nhận được là không có. Các tệp không bắt đầu bằng `tmp` không bị ảnh hưởng.
- `git ls-remote` (2 lần) là thao tác mạng chỉ đọc; không fetch.
