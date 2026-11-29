# Audit PR nháp #38 / #36 / #35 — theme, WCAG, WebMCP

- Repo: `/home/user/blog` (thuexemayhanoi/blog), HEAD = origin/main = `2c1798039a7dea89bd976c2ab18887ce9a514543`.
- Ngày audit: 2026-11-29. Chế độ: CHỈ ĐỌC. `git status --short` sau audit: 0 dòng; HEAD không đổi.
- Không ghi gì lên GitHub. Không chạy jekyll, không chạy run-tests cả suite. Chỉ chạy 2 test Node chỉ-đọc
  (`scripts/tests/test-webmcp.cjs`, `scripts/tests/test-site-search.cjs`) và Chrome headless trên bản build baseline có sẵn.
- GSC: khu vực này không cần dữ liệu Search Console, không gọi công cụ GSC nào (theo yêu cầu "không có GSC thì để GSC làm cuối").
- Host production không truy cập được từ container: mọi sự kiện "live" đều ghi NOT_VERIFIED.

## 0. Kết luận nhanh

| PR | Nhánh | Khuyến nghị | Lý do chính |
|---|---|---|---|
| #38 | `webmcp/ask-site-pilot-20261017` | **CLOSE_SUPERSEDED** | PR #39 (cùng tính năng, bản đầy đủ hơn) đã merge 2026-10-17; #38 xung đột `_layouts/default.html`, thêm workflow thứ 9 (CI đã đỏ vì hợp đồng 8 workflow), không còn hunk nào đáng port |
| #36 | `docs/premium-theme-matrix-2026-10-14` | **PORT_MANUALLY** (chỉ bảng release ledger #28–#34) rồi đóng | Merge sạch nhưng nội dung đã cũ 6 tuần: 4 khẳng định nay SAI so với main; `THEME_UPGRADE_MATRIX.md` trên main cũng đang STALE nên cần viết lại theo sự thật hiện tại |
| #35 | `fix/premium-theme-wcag-contrast-2026-10-14` | **PORT_MANUALLY** (2 commit focus) rồi đóng | Phần tương phản chữ mờ ĐÃ được main sửa (commit `4948afae6`), hunk `tokens.css` xung đột và thừa; phần focus bàn phím VẪN LỖI trên main và 2 hunk của PR sửa đúng 10/11 điều khiển |

Việc còn tồn thật sự (không phải dọn PR): **focus bàn phím không hiển thị trên 11 loại điều khiển ở main** (PRT-01).

---

## 1. PR #38 — WebMCP read-only `ask_site` pilot

### 1.1 Siêu dữ liệu
- Draft, mở 2026-10-16T21:09Z, head `13970634123968154f54bb0c04eef9e51da1c722`, base lúc mở `1e868fdc`.
- 4 commit, +221/-0, 4 file. Không comment, không review.
- So với main: ahead 4 / behind 973 (`git rev-list --left-right --count origin/webmcp/ask-site-pilot-20261017...origin/main` → `4 973`).
- Check trên head:
  - `Quality gate (content FAST / engine FULL)` — success
  - `smoke` (workflow mới của chính PR) — success
  - `Engine unit + concurrency tests (offline)` — **failure** (job 117201945165)

Log job thất bại (trích):
```
FAIL: test_s7_workflow_contract (__main__.StaticContract.test_s7_workflow_contract)
AssertionError: Lists differ: [... 'quality-gate.yml', 'webmcp-smoke.yml'] != [... 'quality-gate.yml']
  ... hop dong CHINH XAC 8 workflow (7 hop dong + helper factory-extract-rows) — khong them, khong bot workflow ngoai danh sach
FAIL: test_all_workflows_exist (__main__.WorkflowShellSyntaxTest.test_all_workflows_exist)
AssertionError: 9 != 8 : thiếu workflow trong .github/workflows
TONG: 31 suite, 29 PASS, 2 FAIL, 721s
```

### 1.2 Diff so với main hiện tại (`git diff origin/main...origin/webmcp/ask-site-pilot-20261017`)
| File | Thay đổi |
|---|---|
| `.github/workflows/webmcp-smoke.yml` | MỚI, 29 dòng — workflow thứ 9 |
| `_layouts/default.html` | +1 dòng: `<script defer src="/assets/js/webmcp.js" data-index-url="/assets/data/search-recent.json">` |
| `assets/js/webmcp.js` | MỚI, 128 dòng |
| `scripts/tests/webmcp-smoke.cjs` | MỚI, 63 dòng |

### 1.3 Xung đột
`git merge-tree --write-tree origin/main origin/webmcp/ask-site-pilot-20261017` → `CONFLICT (content): Merge conflict in _layouts/default.html`:
```
<<<<<<< origin/main
  <script defer src="{{ '/assets/js/webmcp-ask-site.js' | relative_url }}" data-index-url="{{ '/assets/data/webmcp-index.json' | relative_url }}"></script>
=======
  <script defer src="{{ '/assets/js/webmcp.js' | relative_url }}" data-index-url="{{ '/assets/data/search-recent.json' | relative_url }}"></script>
>>>>>>> origin/webmcp/ask-site-pilot-20261017
```

### 1.4 Main đã có bản tương đương chưa — CÓ, đầy đủ hơn
PR #39 `feat(webmcp): safe read-only ask_site pilot for published blog articles` (nhánh `feat/webmcp-ask-site-pilot-20261017`) đã merge 2026-10-17T07:27:22Z, merge commit `6c7ce7add`. Nhánh đó hiện ahead 0 so với main.

Trên main hôm nay:
- `assets/js/webmcp-ask-site.js` (165 dòng)
- `assets/data/webmcp-index.json` (template Liquid, sinh từ `site.posts`)
- `docs/WEBMCP-PILOT.md`
- `scripts/tests/test-webmcp.cjs` (140 dòng)
- `_layouts/default.html:98` nạp script
- `.github/workflows/quality-gate.yml:440-446` chạy `node --check` + 2 test Node trong job engine-tests (không thêm workflow)
- `docs/WEBMCP-PILOT.md:83-84`: "Exactly EIGHT workflows remain mandatory; no additional GitHub Actions workflow may be created for WebMCP."

So sánh:
| Tiêu chí | PR #38 | main (PR #39) |
|---|---|---|
| Nguồn dữ liệu | `search-recent.json`, tối đa 300 bài | `webmcp-index.json`, toàn bộ bài đã xuất bản (trần 20.000) |
| Tham số tool | `query` | `question` |
| Số kết quả | 8 | 5 |
| Khớp từ | chuỗi con, phải khớp mọi từ | nguyên từ, bỏ từ đệm tiếng Việt, ngưỡng 75% |
| API | chỉ `document.modelContext` | `document.modelContext` + fallback `navigator.modelContext` |
| `registerTool` ném lỗi đồng bộ | không bắt | có `try/catch` |
| CI | workflow mới `webmcp-smoke.yml` (vi phạm hợp đồng) | bước trong `quality-gate.yml` |
| Tài liệu | không | `docs/WEBMCP-PILOT.md` |

Nếu nạp cả hai script, trang sẽ đăng ký HAI tool cùng tên `ask_site` với schema khác nhau. Không có hunk nào của #38 mà main còn thiếu.

### 1.5 Bản trên main còn đúng không — CÓ
- `node --check assets/js/webmcp-ask-site.js` + `node scripts/tests/test-webmcp.cjs` → `PASS WebMCP ask_site mock tests: registration, search, safety, cancellation, no-op.`
- `node scripts/tests/test-site-search.cjs` → `PASS iPhone-visible search tests ...`
- Bản build baseline (`scratchpad/site-baseline`, BUILD_EXIT=0): `assets/data/webmcp-index.json` parse được, **6.320 phần tử = 6.320 file `_posts`**, 0 URL sai luật `validPath()`, 0 URL trùng, 0 title/description không phải chuỗi. Kích thước 2.857.890 byte (gzip mức 6: 724.938 byte).
- `site-baseline/index.html:6451` có thẻ script WebMCP đúng đường dẫn.
- Baseline test: `test_hardening` PASS, `test_workflow_syntax` PASS trên main (8 workflow).
- NOT_VERIFIED: chạy thật trong trình duyệt có `document.modelContext` (không có trong container); trạng thái trên production.

### 1.6 Khuyến nghị: CLOSE_SUPERSEDED
Đóng PR #38 với ghi chú "superseded by #39". Sau khi đóng có thể xóa nhánh `webmcp/ask-site-pilot-20261017` và nhánh đã merge `feat/webmcp-ask-site-pilot-20261017`.

---

## 2. PR #36 — Theme Matrix reconciliation (docs)

### 2.1 Siêu dữ liệu
- Draft, mở 2026-10-13T19:18Z, head `bae4f325398a9944ac2a1442becd49d9a80904a0`, base `15a24a758` (#34).
- 5 commit, +81/-17, 2 file: `THEME_UPGRADE_MATRIX.md`, `reports/theme-upgrade/CHECKPOINT.md`.
- Ahead 5 / behind 1826. Không comment, không review. **0 check run** — vì `quality-gate.yml:28,30` không có path nào khớp hai file này.
- `git merge-tree --write-tree origin/main origin/docs/premium-theme-matrix-2026-10-14` → sạch, không xung đột.
- Cả hai file nằm trong `exclude:` của `_config.yml` (`THEME_UPGRADE_MATRIX.md`, `reports/`) nên không ảnh hưởng site.

### 2.2 Main hiện tại
`git log origin/main -- THEME_UPGRADE_MATRIX.md` chỉ có 1 commit (`e0751b6bc`, 2026-10-14). File trên main đang STALE:
- `THEME_UPGRADE_MATRIX.md:25` TH-P0-01 "CODE PUSHED PR #28; FULL CI RUNNING"
- `:26` TH-P0-02 "VERIFIED; IMPLEMENTATION PENDING"
- `:30` TH-P1-02 Global search "MISSING"
- `:36` TH-P1-08 "CAPACITY NOT BENCHMARKED"
- `:58,59,65` ledger "IN PROGRESS", Production "UNCHANGED"
- `:15` liệt kê 4 stylesheet (nay có 7: thêm `editorial.css`, `pricing-table.css`, `post-ds.css`)
- `reports/theme-upgrade/CHECKPOINT.md:8` còn ghi matrix "only present on feature/premium-theme-p0-a11y-2026-10-14 until owner-approved merge".

### 2.3 Kiểm từng khẳng định của PR #36 với main hôm nay
| Khẳng định trong PR #36 | Kết quả trên main | Bằng chứng |
|---|---|---|
| #28–#34 đã merge, 7 SHA trong ledger | ĐÚNG | `git merge-base --is-ancestor <sha> origin/main` → cả 7 ON-MAIN (`e0751b6bc`, `9266de402`, `062ab4379`, `57464eb9e`, `a7ecdc79c`, `62c92100b`, `15a24a758`) |
| TH-P0-01 dropdown semantics đã sửa | ĐÚNG ở mức nguồn | `_includes/header.html` không còn `role="menubar|menu|menuitem"`, có 3 `aria-controls` |
| TH-P0-02 focus trap/inert menu mobile | ĐÚNG ở mức nguồn | `assets/js/main.js:119,157,166,208,220,237` |
| TH-P0-04 token 404 | ĐÚNG | `404.html` không còn `--bg-light`, `--space-3xl`, `--font-size-5xl`, `--primary` |
| TH-P1-06 calculator chỉ nạp nơi cần | ĐÚNG | `_layouts/default.html:94-96` |
| TH-P0-03 "focus-ring fix #35 FULL QA pending" | Vẫn chưa xong, nhưng trạng thái ghi sai | Lỗi còn trên main (mục 3.4); check của #35 thực ra đã success 2026-10-13 |
| TH-P1-02 / caveat "chỉ mục cục bộ giới hạn 300 bài gần nhất" | **SAI từ #39** | `tim-kiem.html:14` "toàn bộ bài viết đã xuất bản, không chỉ 300 bài gần nhất"; `tim-kiem.html:16` dùng `webmcp-index.json` |
| TH-P1-05 "hero now uses existing business vehicle image" | **SAI từ 2026-11-16** | `_layouts/home.html:13` `hero hero--text-only`; commit `e3bf094c0 fix(home): remove duplicate motorbike hero image` |
| TH-P2-04 "#35 contrast fix pending FULL CI" | **SAI** | Tương phản chữ mờ đã sửa ở `4948afae6` (2026-10-31), `assets/css/tokens.css:34,114` |
| "Next action: await full gate #35, publish if PASS" | Lỗi thời | Xem mục 3 |
| Build 226 s / 3.100 trang | Số liệu lịch sử | Baseline hôm nay: 443,7 s, 6.320 bài |
| Smoke live 2026-10-14 (Pages run 38453495400, 404, /tim-kiem/) | NOT_VERIFIED | Không truy cập được production; là ảnh chụp ngày 2026-10-14 |

Ngoài ra PR #36 không biết tới Global Post Design System (#224, `965b6e52e`, 2026-11-24) và SEO wave 4.

### 2.4 Khuyến nghị: PORT_MANUALLY rồi đóng
Không merge nguyên trạng (sẽ đưa 4 câu sai vào main). Viết một commit docs mới trên main:
1. Lấy NGUYÊN bảng "Release ledger refreshed — 2026-10-14" cho 7 dòng #28–#34 (hunk `@@ -63,3 +63,38 @@` của `THEME_UPGRADE_MATRIX.md`, chỉ phần bảng). Bỏ dòng #35.
2. Cột Status các dòng TH-P0-01, TH-P0-02, TH-P0-04, TH-P1-01, TH-P1-03, TH-P1-04, TH-P1-06, TH-P2-01, TH-P2-02: lấy theo PR #36 (đã đối chiếu nguồn).
3. Viết lại theo sự thật hôm nay: TH-P0-03 (còn mở, xem PRT-01), TH-P1-02 (tìm kiếm toàn bộ bài qua `webmcp-index.json`, #39), TH-P1-05 (hero text-only), TH-P1-07 (7 stylesheet), TH-P2-04 (chữ mờ đã đạt AA; focus còn mở), thêm dòng cho #224.
4. Bỏ các caveat "300 bài" và phần "Production LIVE smoke evidence" hoặc ghi rõ là lịch sử 2026-10-14.
5. `reports/theme-upgrade/CHECKPOINT.md`: thêm mục "superseded" trỏ về matrix, không chép "Updated safe release queue" (bước 1 của nó là chờ #35).
Sau đó đóng PR #36.

---

## 3. PR #35 — WCAG: tương phản chữ mờ + focus bàn phím

### 3.1 Siêu dữ liệu
- Draft, mở 2026-10-13T19:06Z, head `cb49de43cbda3d1db4fe67476796e6af87dacadd`, base `70bb5014`.
- 5 commit, mỗi commit đúng 1 file:
  - `3c057caca` `assets/css/tokens.css` (chữ mờ)
  - `c7375620b` `assets/css/base.css` (+4 dòng, `button:focus-visible`)
  - `ab49a8697` `assets/css/components.css` (+6 dòng, `.form-select/.form-input:focus-visible`)
  - `7068ed559` `reports/theme-upgrade/2026-10-14-wcag-focus-qa.md`
  - `cb49de43c` `reports/qa-audit/theme-wcag-contrast-full-gate-2026-10-14.md` (file mồi để kích FULL gate, vì `assets/**` không nằm trong `paths` của gate)
- Ahead 5 / behind 1830. Không comment, không review.
- Check trên head (run 38453206064, 2026-10-13): Quality gate success, Engine tests success — nhưng trên base cũ 6 tuần.

### 3.2 Xung đột
`git merge-tree --write-tree origin/main origin/fix/premium-theme-wcag-contrast-2026-10-14` → `CONFLICT (content): Merge conflict in assets/css/tokens.css` (2 hunk). `base.css` và `components.css` auto-merge sạch.
```
<<<<<<< origin/main
  --color-text-muted: #6b6b6b; /* WCAG 1.4.3: 4,89:1 trên #f5f5f5 (trước #a0a0a0 = 2,39:1) */
=======
  --color-text-muted: #686868;
>>>>>>> PR #35
<<<<<<< origin/main
  --color-text-muted: #9a9a9a; /* WCAG 1.4.3: 6,19:1 trên #1a1a1a (trước #606060 = 2,76:1) */
=======
  --color-text-muted: #a8a8a8;
>>>>>>> PR #35
```

### 3.3 Tương phản chữ mờ — vấn đề ĐÃ HẾT trên main
Main đã đổi token ở commit `4948afae6` (2026-10-31, SEO wave 4): `assets/css/tokens.css:34` `#6b6b6b`, `:114` `#9a9a9a`.

Tỉ lệ tính bằng công thức WCAG 2.x (script `scratchpad/audit/prt_contrast.py`):
| Cặp màu | Tỉ lệ | AA chữ thường (≥ 4,5) |
|---|---|---|
| CŨ sáng `#a0a0a0` / `#ffffff` | 2,61 | FAIL |
| CŨ sáng `#a0a0a0` / `#f5f5f5` | 2,40 | FAIL |
| CŨ tối `#606060` / `#1a1a1a` | 2,77 | FAIL |
| CŨ tối `#606060` / `#2a2a2a` | 2,28 | FAIL |
| PR #35 sáng `#686868` / `#ffffff` | 5,57 | PASS |
| PR #35 sáng `#686868` / `#f5f5f5` | 5,11 | PASS |
| PR #35 tối `#a8a8a8` / `#1a1a1a` | 7,32 | PASS |
| PR #35 tối `#a8a8a8` / `#2a2a2a` | 6,04 | PASS |
| **MAIN sáng `#6b6b6b` / `#ffffff`** | **5,33** | PASS |
| MAIN sáng `#6b6b6b` / `#f9f9f9` | 5,06 | PASS |
| **MAIN sáng `#6b6b6b` / `#f5f5f5`** | **4,89** | PASS |
| MAIN sáng `#6b6b6b` / `#f0f0f0` | 4,68 | PASS |
| MAIN sáng `#6b6b6b` / `#e6f0ff` | 4,64 | PASS |
| **MAIN tối `#9a9a9a` / `#1a1a1a`** | **6,19** | PASS |
| **MAIN tối `#9a9a9a` / `#2a2a2a`** | **5,10** | PASS |
| MAIN tối `#9a9a9a` / `#003366` (primary-light) | 4,48 | dưới 4,5 — không tìm thấy chữ mờ nào hiển thị trên nền này |
| MAIN `--color-text-secondary` sáng `#606060` / `#fff`, `#f5f5f5` | 6,29 / 5,77 | PASS |
| MAIN `--color-text-secondary` tối `#a0a0a0` / `#1a1a1a`, `#2a2a2a` | 6,66 / 5,49 | PASS |

Số ghi trong PR (2,61 / 2,77 → 5,57 / 7,32) và số ghi chú trong `tokens.css` của main (4,89 / 6,19) đều khớp với phép tính.

Đo trên trang đã render (Chrome 158 headless, bản build baseline, 6 trang × sáng/tối × desktop/mobile, 100 mẫu, `scratchpad/audit/prt_muted_rendered.json`): mọi phần tử tô bằng token chữ mờ đều đạt — thấp nhất 4,89 (sáng) và 5,10 (tối). `post-ds.css` không dùng `--color-text-muted` (0 lần), dùng `--pds-ink-2 = --color-text-secondary`.

Token chữ mờ được dùng 11 chỗ, đều trong `assets/css/components.css` (dòng 59, 104, 372, 981, 1010, 1178, 1346, 1378, 1587, 1664, 1669).

Kết luận: hunk `tokens.css` của PR #35 (commit `3c057caca`) **thừa và xung đột — KHÔNG port**.

Phát hiện phụ khi đo: ô tìm kiếm `/tim-kiem/` không khai báo màu placeholder (`tim-kiem.html:65`), Chrome dùng mặc định `rgb(117,117,117)`: 4,61:1 ở giao diện sáng nhưng **3,12:1 ở giao diện tối** (nền `--color-surface` `#2a2a2a`). Xem PRT-06.

### 3.4 Focus bàn phím — vấn đề VẪN CÒN trên main
Nguyên nhân trong cascade:
- `assets/css/base.css:90-92` `button:focus { outline: none; }` — độ đặc hiệu (0,1,1)
- `assets/css/base.css:127-130` `:focus-visible { outline: 2px solid var(--color-primary); outline-offset: 2px; }` — độ đặc hiệu (0,1,0), thua
- `assets/css/components.css:975-978` `.assistant-input-field { ... outline: none; }` — (0,1,0), nạp sau `base.css` nên thắng `:focus-visible`
- `assets/css/components.css:1073-1078` `.form-select:focus, .form-input:focus { outline: none; border-color: ...; box-shadow: 0 0 0 3px var(--color-primary-light); }`

Đo thật (Chrome 158 headless trên bản build baseline của main; `/`, `/tim-kiem/`, `/bang-gia/`, 1 bài viết; desktop 1280 + mobile 390; sáng + tối; 3 trạng thái: mặc định, mở trợ lý, mở menu mobile; 452 mẫu; `scratchpad/audit/prt_focus2_main.json`). Mỗi phần tử được focus sau khi nhấn Tab (mọi mẫu đều khớp `:focus-visible`), rồi so computed style trước/sau của chính nó và phần tử cha:

| Điều khiển | Mẫu | Có outline | Không có BẤT KỲ thay đổi hiển thị nào |
|---|---|---|---|
| `button.dropdown-toggle` (menu desktop) | 16 | 0 | **16** |
| `button.theme-toggle` | 40 | 0 | **40** |
| `button.day-btn` (+ `.selected`) (máy tính giá) | 40 | 0 | **40** |
| `button.assistant-close` | 16 | 0 | **16** |
| `button.assistant-question-btn` | 16 | 0 | **16** |
| `button.assistant-send` | 16 | 0 | **16** |
| `input.assistant-input-field` | 16 | 0 | **16** |
| `button.btn.btn-primary` (nút "Tìm bài" `/tim-kiem/`) | 10 | 0 | **10** |
| `button.mobile-menu-toggle` | 24 | 0 | **24** |
| `button.mobile-close` | 8 | 0 | **8** |
| `button.submenu-toggle` | 8 | 0 | **8** |
| `select.form-select`, `input.form-input` | 40 | 0 | 0 (viền đổi `#e0e0e0`→`#0066cc`, quầng `#e6f0ff` chỉ 1,15:1 với nền) |
| `button.assistant-toggle`, `a.btn*`, `summary.*`, `button.pds-acc__btn`, `button.phone-launcher__toggle`, ô tìm kiếm | 180 | 180 | 0 |

→ 11 loại điều khiển không có chỉ báo focus nào: vi phạm WCAG 2.4.7 Focus Visible (mức AA). Khớp với hạng mục TH-P0-03 của matrix. Ảnh đối chiếu trước/sau: `scratchpad/audit/prt-shots/sheet.png`.

Báo cáo QA Post Design System (`reports/theme-upgrade/2026-11-24-post-design-system-qa.md` mục 3) ghi axe-core 0 vi phạm; axe không kiểm `:focus-visible`, nên không mâu thuẫn. Thành phần của #224 (`.pds-acc__btn`, `.pds-table`, mục lục) có quy tắc focus riêng và đạt.

### 3.5 Hai hunk focus của PR #35 có sửa đúng không — CÓ (mô phỏng, không sửa repo)
Thay `base.css`/`components.css` bằng bản merge-tree của PR (chặn request trong Playwright, thư mục `scratchpad/audit/prt-pr35-merged/`), chạy lại đúng 452 mẫu (`prt_focus2_pr35.json`):
- 10/11 loại điều khiển có outline: nút dùng `solid 3px` màu `--color-primary` offset 3px (sáng `rgb(0,102,204)`, tối `rgb(77,153,255)`); `select/input` form `solid 2px` offset 3px.
- Tương phản viền focus với nền: sáng 5,57 (`#fff`) / 5,11 (`#f5f5f5`); tối 6,06 (`#1a1a1a`) / 5,00 (`#2a2a2a`) — đều vượt 3:1.
- Quy tắc đặc hiệu hơn sẵn có không bị đè: `.assistant-toggle` giữ `2px rgb(0,68,153)`, `.pds-acc__btn` giữ `2px` offset 2px, `.phone-launcher__toggle` giữ nguyên.
- Viền không bị cắt ở các ảnh đã chụp (theme toggle, dropdown, nút ngày, select, nút Tìm bài, hamburger).
- **Còn sót 1**: `input.assistant-input-field` (16/16 mẫu vẫn không có chỉ báo) — PR #35 không đụng tới.

Bổ sung 1 quy tắc (mô phỏng ở `scratchpad/audit/prt-port-proposed/`, `prt_focus2_port.json`) → **0/452 mẫu thiếu chỉ báo**; ảnh `prt-shots/port-assistant-input-small.png` cho thấy viền hiển thị đủ, không bị cắt:
```css
/* đặt ngay trước .assistant-input-field::placeholder (components.css ~dòng 980) */
.assistant-input-field:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}
```

### 3.6 Khuyến nghị: PORT_MANUALLY rồi đóng
Hunk cần port (đúng nguyên văn từ PR):
1. Commit `c7375620b` — `assets/css/base.css`, chèn sau khối `:focus-visible` (sau dòng 130 trên main):
```css
button:focus-visible {
  outline: 3px solid var(--color-primary);
  outline-offset: 3px;
}
```
2. Commit `ab49a8697` — `assets/css/components.css`, chèn sau khối `.form-select:focus, .form-input:focus` (sau dòng 1078 trên main):
```css
/* WCAG 2.2 AA: the subtle shadow alone is not sufficient keyboard focus. */
.form-select:focus-visible,
.form-input:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 3px;
}
```
3. Thêm quy tắc `.assistant-input-field:focus-visible` ở mục 3.5 (không có trong PR).

KHÔNG port: `3c057caca` (tokens — main đã sửa, xung đột), `7068ed559` (báo cáo ghi giá trị token không khớp main), `cb49de43c` (file mồi cũ).

Cách làm: nhánh mới từ main, `git cherry-pick c7375620b ab49a8697` (hai file này auto-merge sạch), thêm 1 commit cho quy tắc trợ lý và 1 file bằng chứng mới dưới `reports/qa-audit/` (tiền lệ: `reports/qa-audit/theme-404-p0-2026-10-14.md`) để PR khớp `paths` của `quality-gate.yml` và chạy FULL. Kiểm: `scripts/theme/seo-invariance.py <build main> <build mới>` phải thoát 0 (chỉ CSS đổi), chạy lại `prt_focus_probe2.cjs`. Sau khi merge và Pages deploy xong, đóng PR #35.

---

## 4. Vấn đề liên quan phát hiện trong lúc audit

- **Gate không kích theo `assets/**`**: `.github/workflows/quality-gate.yml:28,30` — danh sách `paths` không có `assets/**` hay trang gốc (`tim-kiem.html`, `404.html`). Hệ quả: push/PR chỉ đổi CSS/JS (kể cả `assets/js/webmcp-ask-site.js`, `assets/js/site-search.js` — hai file có test Node nằm trong chính gate ở dòng 440-446) không chạy gate. Bằng chứng: PR #36 có 0 check run; PR #35 và #29 phải thêm file mồi dưới `reports/qa-audit/`.
- **`assets/data/search-recent.json` mồ côi**: không còn nơi nào trên main dùng (`git grep search-recent` ngoài `_posts`/`reports` chỉ ra chính nó). Vẫn được build (134.298 byte, 300 phần tử). Chỉ PR #38 và tài liệu cũ (`reports/theme-upgrade/2026-10-14-search-qa.md:7`) nhắc tới.
- **Kích thước `webmcp-index.json`**: 2.857.890 byte thô / 724.938 byte gzip cho 6.320 bài (~452 byte/bài). Được tải khi người dùng tìm lần đầu ở `/tim-kiem/` và khi tool WebMCP được gọi. Ở mục tiêu 10.000 bài ước ~4,5 MB thô. Tiêu chí TH-P1-02 trong matrix từng ghi "không tải 10k–40k bài phía client".
- **Nhánh cũ**: `origin/feat/webmcp-ask-site-pilot-20261017` ahead 0 (đã merge qua #39).

---

## 5. Lệnh tái lập (chỉ đọc)
```bash
cd /home/user/blog
git diff origin/main...origin/webmcp/ask-site-pilot-20261017
git diff origin/main...origin/docs/premium-theme-matrix-2026-10-14
git diff origin/main...origin/fix/premium-theme-wcag-contrast-2026-10-14
git merge-tree --write-tree --name-only origin/main origin/<branch>
node --check assets/js/webmcp-ask-site.js && node scripts/tests/test-webmcp.cjs && node scripts/tests/test-site-search.cjs
A=<scratchpad>/audit
python3 $A/prt_contrast.py
# phục vụ bản build baseline rồi đo focus (server đã tắt sau audit):
(cd <scratchpad>/site-baseline && python3 -I -m http.server 4172 --bind 127.0.0.1) &
node $A/prt_focus_probe2.cjs http://127.0.0.1:4172 <post-path> [thư-mục-css-thay-thế] > out.json
python3 $A/prt_focus_summary.py out.json
```
Tệp bằng chứng trong `scratchpad/audit/`: `prt_contrast.py`, `prt_focus_probe2.cjs`, `prt_focus_summary.py`, `prt_focus2_main.json`, `prt_focus2_pr35.json`, `prt_focus2_port.json`, `prt_muted_rendered.cjs`, `prt_muted_rendered.json`, `prt-pr35-merged/`, `prt-port-proposed/`, `prt-shots/`.

## 6. Chưa xác minh được
- Trạng thái production (Pages deploy, URL live, CSS đang phục vụ): host không truy cập được.
- WebMCP chạy thật trong trình duyệt có `document.modelContext`.
- Focus/tương phản trên Safari, Firefox, VoiceOver, thiết bị thật: chỉ đo Chrome 158 headless.
- Trạng thái hiện tại của các PR SEO #25/#26/#27 mà PR #36 nhắc tới (ngoài phạm vi).
