# Audit: factory-writer-pool (hệ đa-writer) — READ-ONLY

- Repo: `/home/user/blog` @ `2c1798039a7dea89bd976c2ab18887ce9a514543` (= `origin/main`, nhánh `claude/charming-feynman-8m7uq0`).
- Thời điểm audit (đồng hồ máy): 2026-11-29T02:0x Z.
- Phạm vi: `scripts/factory/writer-claim.py` (1460 dòng), `writer-session.py` (1184), `writer-loop.py` (272),
  `data/factory/writer-pool.json`, `data/state/writer-claims.json`, các consumer của registry
  (`push-selection.py`, `validate.py`, `revise-published.py`, `migrate-slug-urls.py`, `sync-matrix-urls.py`,
  `generate-matrix.py`, `scripts/seo/slug-d-audit.py`, `repair-agent.py`, `production-watchdog.py`),
  helper `.github/workflows/factory-extract-rows.yml`, test `test_writer_claim/_session/_loop/_pool_contract`,
  `test_dynamic_writer_pool`, `test_multiwriter_sim`, `test_pause_enforcement`, thư mục `_drafts/`.
- Khu vực này KHÔNG phụ thuộc Google Search Console (không có việc nào phải chờ GSC).

## 0. Tính read-only của lần audit này

- Không sửa/tạo/xóa file tracked, không commit/push, không fetch, không ghi GitHub. `git status --short` rỗng sau mọi lệnh;
  `git rev-parse origin/main HEAD` vẫn là `2c179803…`.
- `writer-session.py status` gốc có `git fetch` (dòng 649 → `Git.fetch`, dòng 143-159) nên KHÔNG chạy trực tiếp
  (quy tắc "do not fetch again"). Thay vào đó chạy qua wrapper ở scratch vô hiệu hóa fetch/commit/push:
  `…/scratchpad/audit/wp/ws_status_nofetch.py`, `…/wp/ws_safe.py` (make_commit/push_commit raise).
- Mô phỏng thuần bộ nhớ: `…/wp/sim1.py`, `…/wp/sim_revise.py`, `…/wp/drafts_cmp.py`; tái hiện offline bằng harness test của
  repo trong thư mục tạm (TMPDIR=scratch): `…/wp/repro_sim.py`. Bản sao registry để thử CLI: `…/wp/claims-copy.json`
  (`WRITER_CLAIMS` trỏ ra scratch).
- Tác dụng phụ duy nhất trong cây repo: thư mục bytecode `scripts/factory/__pycache__/` (bị `.gitignore:1 __pycache__/` bỏ qua,
  không phải file tracked) do các lệnh Python chỉ-đọc (của tôi và các auditor chạy song song) sinh ra; từ giữa phiên tôi đặt
  `PYTHONDONTWRITEBYTECODE=1`. Không xóa vì auditor khác đang dùng.

## 1. Kết luận nhanh

| Hạng mục | Kết luận |
|---|---|
| Lõi lease (slot W1..W12 từ writer-pool.json, một phiên một slot, một ID một chủ, TTL/heartbeat/hết hạn, fail-closed, CAS không force, PAUSED, --adopt, resume) | ĐÚNG theo code + 7 suite test đều PASS ở baseline |
| Registry hiện tại (W1 / `s-codex-seo-app-20261127` / BLG-06413 đã PUBLISHED, hết hạn) | Rác vô hại với lease/selector; có 1 tác dụng phụ thật: BLG-06413 bị các công cụ sửa bài coi là `LEASED`. Không lệnh confirm/release nào dọn; tự lành ở `begin` kế |
| 5 draft cũ trong `_drafts/` | Đều là bản thừa của hàng PUBLISHED (không phải REPAIR/orphan/cách ly). Publisher bỏ qua sạch mỗi run nhưng chúng chặn `revise-published`/`migrate-slug-urls`/`sync-matrix-urls` (`HAS_DRAFT`) cho 5 ID |
| `_drafts/2026-01-01-mau-nhap-bai-moi.md` | CỐ Ý (canary của draft-leak gate) — giữ |
| `_drafts/.nudge-W3` | Tàn dư nudge 2026-10-19, vô hại |
| Hard-code 3 slot | Logic lõi: KHÔNG có. Còn 1 chỗ trong logic workflow helper (`factory-extract-rows.yml:42` `W[1-3]`) + vài thông báo/docstring/doc cũ |

Baseline test (đọc `…/scratchpad/run-tests-all-baseline.log`): `test_writer_claim` PASS (180.4s), `test_writer_session` PASS (68.1s),
`test_multiwriter_sim` PASS (1283.0s), `test_writer_loop` PASS (27.3s), `test_writer_pool_contract` PASS (0.1s),
`test_dynamic_writer_pool` PASS (4.9s), `test_pause_enforcement` PASS (16.4s), `test_selector_ownership` PASS, `test_selector_drain` PASS.
(Hai suite FAIL của baseline — `test_soak_recovery`, `test_qa_modes` — là do evidence QA lệch hash, ngoài khu vực này.)

## 2. Xác minh thiết kế bằng đọc code

| Yêu cầu (AGENTS.md) | Code | Test khóa | Kết quả |
|---|---|---|---|
| Số slot = `max_slots` của `data/factory/writer-pool.json` (12), không hard-code 3 | `writer-claim.py:122-177` (`parse_pool`, `POOL_LIMITS`, `MAX_WRITERS`, `SLOTS`, `SLOT_RE` sinh từ pool); `_POOL_DEFAULTS max_slots:3` (dòng 123) chỉ là fallback khi THIẾU file; `BLOG_WRITER_SLOTS` chỉ được HẠ (dòng 168-173), chỉ test dùng | `test_writer_pool_contract`, `test_dynamic_writer_pool` | DONE. Chạy thật: `MAX_WRITERS 12`, W12 nhận, W13 → `BAD_SLOT` |
| ≤10 ID/slot, ≤10 draft/push, ≤30 ID/run từ cùng nguồn | `writer-claim.py:184-186`; `push-selection.py:125-134`; `factory-queue.py:74-93` | `test_all_modules_read_the_same_limits` | DONE, trừ `writer-session.py:68 MAX_PUSH_IDS = 10` hard-code (WP-06) |
| TTL / heartbeat / hết hạn | TTL mặc định 48h (`writer-claim.py:188-190`, kẹp 0.25..48 ở `_clamp_ttl` 268-275), `begin` tạo lease mới 12h (`writer-session.py:69, 474-476`); `expires_at = heartbeat + TTL` (`_expires_at` 278-280); sống khi `_epoch_of(expires_at) >= now` (UTC thuần, `calendar.timegm`, 233-265); heartbeat ở `apply_heartbeat` 898-935 và trong mọi `push` (`writer-session.py:801`) | T31 timezone, T65 malformed expiry, T68 renew | DONE. Registry thật khớp: heartbeat 20:48:58Z + 12h = hạn 2026-11-28T08:48:58Z |
| Một phiên một slot | `_session_slot_error` (633-642) trong claim/heartbeat/release một phần; `pick_slot` (`writer-session.py:394-439`) | T51, T03, `test_same_session_races_two_different_slots` | DONE. Sim: `SESSION_HOLDS_OTHER_SLOT`, `SLOT_HELD` |
| Một ID một chủ | `_live_leases`, `apply_claim` 810-815 (`ID_TAKEN`), `live_conflicts`/`require_live_ownership` 587-630 | T02, dynamic pool `ID_TAKEN` | DONE |
| CAS: fetch → tính lại → push, retry có giới hạn, không force | `Git.cas` (`writer-session.py:246-276`): mỗi vòng fetch + build lại từ `origin/main`, commit plumbing với index tạm, `git push <sha>:refs/heads/main` KHÔNG `--force`/`+` (215-232), tối đa `CAS_ATTEMPTS=8`; fetch dùng refspec không dấu `+` (149-151) nên origin bị viết lại lịch sử thì fail-closed | T10-T13, T63 | DONE |
| Registry mơ hồ → fail-closed, không chọn chủ bằng timestamp | `parse_registry` 321-422 (conflict thắng lỗi hình dạng), `OwnershipConflict` → `REGISTRY_CONFLICT` ở CLI (1444-1446), writer-session (289-302), selector (`push-selection.py:185-221`), validate (`validate.py:426-454`) | T72-T82 | DONE. Thử trực tiếp: 2 lease sống cùng ID → CONFLICT; 1 session 2 slot → CONFLICT; W13 sống / 11 ID / `expires_at` hỏng / JSON hỏng → CORRUPT; W13 đã hết hạn → bỏ qua |
| Resume sau hết quota / đổi container | `default_session` (514-545: env `FACTORY_WRITER_SESSION` > file git-dir > ngẫu nhiên), `apply_claim` 800-808 (`resumed_after_lapse`), `pick_slot` 423-426 (quay lại đúng slot cũ) | T20, T34, T55, T71 | DONE |
| Orphan chỉ nhận qua `--adopt` | `apply_claim` 820-827 (`NOT_PLANNED … dung --adopt`), 841-844; selector `ownership_problem` (`push-selection.py:379-420`) | T28, `test_selector_drain` T13 | DONE |
| PAUSED (`enabled:false`) | `control_enabled` 731-743; `apply_claim(paused=…)` 816-818, 848-854; `writer-session.py:496-497` đọc control từ `origin/main` mới nhất; `cmd_claim` 1062 | `test_pause_enforcement` (13 test) | DONE. Hiện `enabled:true, chunk_size:2` |
| Chủ lease mà ID đã PUBLISHED | `prune_registry` 665-680 bỏ ID không còn leasable và xóa lease rỗng (không giữ chỗ slot) — nhưng CHỈ ghi xuống khi có lệnh ghi thành công | T37, T67 | PARTIAL — xem WP-02 |

## 3. Registry hiện tại — lease W1 tồn

`data/state/writer-claims.json` (HEAD): `W1 = {ids:[BLG-06413], session:s-codex-seo-app-20261127, epoch:1, claimed_at 2026-11-27T20:47:59Z, heartbeat_at 20:48:58Z, ttl 12h, expires_at 2026-11-28T08:48:58Z, label codex-seo-app}`.

Nguồn gốc (đúng quy trình): `0c29ddc28 writer-claim(W1): lease BLG-06413,BLG-06413` → `9c0d13c23 draft(BLG-06413..BLG-06413): push batch 1 draft` →
run Factory Publish #1261 (push, success) → `68e0c0562 factory: new publish (BLG-06413)`. Draft đã được tiêu thụ, evidence `data/qa/BLG-06413.json` khớp sha256 bài.

**Có hại không?**
- Với lease/selector/validate: KHÔNG. Mọi nơi đọc đều prune trong bộ nhớ: `writer-claim.py show` → `slots: {}`, 12 slot trống;
  `check-registry` → `{"ok": true, "problems": []}`; `validate.py --scope chunk` → PASS 0 cảnh báo (mục `writer_registry`);
  `push-selection.py --backlog` → `multi_writer:true`, không refuse; `writer-loop.py status` → `expired_leases:["W1"]`.
- Tác dụng phụ THẬT: các công cụ đọc registry THÔ (kể cả lease hết hạn) coi BLG-06413 là đang bị giữ:
  - `revise-published.py:421-433 lease_ids()` ("kể cả đã hết hạn") → `derive()` dòng 469 → `REFUSE LEASED` (đã gọi thật: `BLG-06413 REFUSE LEASED`);
    dùng lại ở `migrate-slug-urls.py:207, 932` và `sync-matrix-urls.py:143`.
  - `generate-matrix.py:192-223 reslug_guard` tính lease này là "busy" → ranh giới `--reslug-planned-after` phải ≥ BLG-06453.
  - `scripts/seo/slug-d-audit.py:53-60 active_leases()` đếm vào "Bài thuộc lease writer đang giữ".

**Công cụ nào tự dọn?** (đã chạy thật qua wrapper chặn commit/push, và tái hiện offline)
- `writer-session.py confirm`: KHÔNG ghi registry (dòng 942-947 chỉ trả kết quả).
- `writer-session.py release --all --slot W1 --session s-codex-seo-app-20261127` → `{"released": [], "ended": false, "note": "khong co lease song de release"}`, không commit
  (`my_slot_and_session` prune trước, dòng 631-645 → không còn slot → dòng 1028-1030 trả `{}`).
- `writer-session.py heartbeat` → `LEASE_LOST` (exit 5). `writer-session.py repair-registry` → `registry hop le — khong can sua`.
- `writer-claim.py release --writer W1 --all` (thử trên BẢN SAO): rc=0, file được ghi lại với `updated_at` mới nhưng lease W1 VẪN CÒN
  (`apply_release` 949-952 trả sớm trước `reg.update(work)`; `cmd_release` 1092 vẫn `save_registry(reg)`).
- CHỈ các lệnh ghi thành công mới dọn: `begin` có claim (mô phỏng: phiên khác `begin --slot auto --count 2` → `WOULD_COMMIT data/state/writer-claims.json`,
  W1 mới epoch 2, `takeover.previous_session = s-codex-seo-app-20261127`; cùng phiên → epoch 1, `resumed_after_lapse: []`), `push` của writer khác (heartbeat),
  hoặc cục bộ `writer-claim.py prune` (thử trên bản sao: `expired: ["W1"]`, `leases: {}`), hoặc `repair-agent.py … --action prune-writer-claims` (cần incident + maintenance lock).

**Cách xử lý chuẩn:** không sửa tay. Mục này tự biến mất trong commit CAS của lần `python3 scripts/factory/writer-session.py begin --slot auto …` kế tiếp
(`docs/TURBO-WRITER-RUNBOOK.md:46`, `docs/MULTI-WRITER-ARCHITECTURE.md:40`). Chỉ khi cần sửa/đồng bộ BLG-06413 TRƯỚC khi có writer nào `begin` thì mới dùng
`writer-claim.py prune` cục bộ + PR chỉ chứa `data/state/writer-claims.json` (ngoại lệ được AGENTS.md cho phép vì đi qua tool); nếu PR xung đột với một `begin` mới trên main thì BỎ thay đổi của PR, lấy bản main.

## 4. Thư mục `_drafts/`

`push-selection.py --backlog` (chạy thật, chỉ đọc): `published_edits: [BLG-01294, BLG-01295, BLG-01464, BLG-02059, BLG-02348]`, `quarantine: []`, `mode: skip`
→ "push trùng đã superseded — toàn bộ ID PUBLISHED, no-op sạch (run GREEN)". Tức 5 draft KHÔNG bị cách ly, KHÔNG phải REPAIR, KHÔNG phải orphan in-flight:
chúng là bản thừa của hàng đã PUBLISHED (nhánh `push-selection.py:593-597`), lặp lại ở MỖI run publisher.

| File trong `_drafts/` | ID → trạng thái matrix | Bài đã xuất bản | Vì sao còn kẹt | So với bài đã publish |
|---|---|---|---|---|
| `2026-10-04-nguoi-bo-hanh-cheo-ngang-khong-vach-cach-xu-ly.md` (`writer: W1`, không session) | BLG-01294 → PUBLISHED | `_posts/2026-10-04-nguoi-bo-hanh-cheo-ngang-khong-vach-cach-xu-ly.md` (publish `141c1183d` 2026-10-04T14:37:35Z từ draft của W2 `dc9b0d345`) | W1 push LẠI bản của mình SAU khi đã publish (`ae351e1f1` 14:54:29Z, "lease W1 2 ID, giữ W2") | Bản viết KHÁC (độ giống thân bài 0.09) |
| `2026-10-04-chay-xe-may-trong-suong-mu-buoi-som-o-ha-noi.md` (W1) | BLG-01295 → PUBLISHED | `_posts/2026-10-04-chay-xe-may-trong-suong-mu-buoi-som-o-ha-noi.md` (cùng commit trên) | như trên | Bản viết KHÁC (0.07) |
| `2026-10-06-thue-xe-may-cho-hai-nguoi-cho-nhau-gia-co-khac-khong.md` (W1) | BLG-01464 → PUBLISHED | `_posts/2026-10-05-thue-xe-may-cho-hai-nguoi-cho-nhau-gia-co-khac-khong.md` (publish `77439ae43` 2026-10-06T22:19:42Z từ `ed832533f`) | Commit thứ hai `563992d92` (22:19:58Z, 16 giây SAU publish) thêm bản ngày 10-06; permalink draft `/thue-xe/2026/10/06/…` ≠ URL thật `/thue-xe/2026/10/05/…` | Bản viết KHÁC (0.10) |
| `2026-10-11-nhan-biet-xe-so-sap-het-xang-au-hieu-va-xu-ly.md` (W1) | BLG-02059 → PUBLISHED | `_posts/2026-10-11-nhan-biet-xe-so-sap-het-xang-dau-hieu-va-xu-ly.md` (`b9e8b8d95`) | Tên file SAI slug (`au-hieu`, mất chữ d) ở `547e152a8`; W1 sửa bằng file mới đúng slug (`c33462cec`), file sai slug không bị xóa vì engine/`origin_drafts_of` chỉ tìm theo slug matrix (`factory-operator.py:561-571`, `writer-session.py:340-350`) | Thân bài giống hệt (1.000); evidence khớp bài |
| `2026-10-11-ung-chan-chong-giua-xe-may-cach-lam-cho-nguoi-nho-con-khong-can-gong-suc.md` (W1) | BLG-02348 → PUBLISHED | `_posts/2026-10-11-dung-chan-chong-giua-xe-may-cach-lam-cho-nguoi-nho-con-khong-can-gong-suc.md` (`2cd3e30a3`) | Tên file SAI slug (`ung-chan-chong`) ở `bc93a78da`; sửa bằng file mới `bd40428cf`/`9aeec567b`, file cũ còn lại | Gần giống hệt (0.989) |
| `2026-01-01-mau-nhap-bai-moi.md` | không có `article_id` (mẫu, `date: 2099-01-01`) | — | CỐ Ý: canary của draft-leak gate (`quality-gate.yml:328`, `factory-publish-verify.yml:123` grep `mau-nhap-bai-moi` trong `_site`), selector bỏ qua (`push-selection.py:141, 358, 560`), fixture test (`sim_engine.py:41`) | GIỮ NGUYÊN |
| `.nudge-W3` (nội dung `2026-10-19T21:36:15Z`) | không phải draft | — | File kích publisher do `writer-session.py confirm` ghi (`nudge()` 982-996; commit `cb517341f` 10-17, `deb83f725` 10-19). Không có bước dọn | Vô hại (không phải `.md`, Jekyll không build `_drafts`) |

Tác hại thật của 5 draft: `revise-published.py:436-451 draft_exists()` → `derive()` dòng 471 → `HAS_DRAFT`. Đã gọi thật:
`BLG-01294/01295/01464/02059/02348 → REFUSE HAS_DRAFT`. Cùng guard ở `migrate-slug-urls.py:209, 934` và `sync-matrix-urls.py:145`.
Riêng BLG-01464 đang có evidence lệch hash (baseline log dòng 68-69: `QA BLG-01464 content_sha256 không khớp…`); `reattest-legacy-qa.py` không kiểm draft nên không bị chặn,
nhưng nếu reattest từ chối và phải dùng `revise-published.py --domain-drift` thì sẽ bị `HAS_DRAFT` chặn.
Bản build baseline (`…/scratchpad/site-baseline`, BUILD_EXIT=0): không rò draft (không có `mau-nhap-bai-moi`, không có URL `/thue-xe/2026/10/06/…hai-nguoi…`, không có `…au-hieu…`).

**Cách xử lý chuẩn (tiền lệ, không có tool riêng):** PR #190 / commit `2ccc76688` (nhánh `chore/archive-stale-drafts-20261027`, đã squash-merge) —
`git mv` NGUYÊN BYTE sang `reports/factory/draft-archive/<YYYYMMDD>/` (`reports/` bị `_config.yml:41` loại khỏi build) + `index.json` schema `draft-archive/1`
(mỗi ID: `original_path`, `archived_path`, `draft_sha256`, `draft_writer`, `draft_last_commit`, `published_path`, `published_sha256`, `published_added_in`,
`matrix_status`, `body_identical_to_published`, `body_similarity_to_published`, kèm `approval_ref`). 5 draft này không nằm trong lô 17 file ngày 27/10 vì khi đó chúng không chặn lô di trú/links-plan.
KHÔNG xóa (3 file là bản viết khác, giữ cho chủ xem), KHÔNG đụng `_posts/`, evidence, matrix, lease.

## 5. Findings

### WP-03 (P2) — 5 draft thừa của hàng PUBLISHED chặn công cụ sửa bài chuẩn
Bằng chứng: mục 4. Đề xuất: PR lưu trữ theo đúng tiền lệ #190 (thư mục mới `reports/factory/draft-archive/20261129/` + `index.json`), `approval_ref` = lệnh dọn dẹp của chủ website;
sau merge chạy `python3 scripts/factory/validate.py --scope chunk` và kiểm `push-selection.py --backlog` trả `published_edits: []`. An toàn tự sửa: CÓ (đổi chỗ nguyên byte, hoàn tác bằng `git mv` ngược).

### WP-02 (P2) — `confirm`/`release` không ghi kết quả prune; lease của ID đã PUBLISHED nằm lại trên origin và chặn công cụ sửa bài
- `writer-session.py:1027-1030` (release → no-op), `writer-session.py:942-947` (confirm không ghi), `writer-claim.py:949-952` + `1092` (release ghi lại file nhưng không prune).
- Tài liệu nói ngược: `docs/TURBO-WRITER-RUNBOOK.md:46` "muốn nhả sớm: `release --ids …`/`release --all`"; `docs/AI-WRITER-QUICKSTART.md:107`.
- Tái hiện offline (`repro_sim.py` R1): sau `confirm` PUBLISHED, registry origin vẫn `W1:{ids:[BLG-00001]}`; `release --all` rc=0 `released: []`, lease vẫn còn; chỉ `begin` của phiên khác thay nó (epoch 2).
- Hệ quả: tới 10 ID/slot vừa xuất bản bị `revise-published`/`migrate-slug-urls`/`sync-matrix-urls` từ chối `LEASED`, `generate-matrix --reslug-planned-after` bị nâng ranh giới — cho tới khi có ai đó `begin`.
- Đề xuất (đổi engine, cần test): trong `cmd_release` khi phiên gọi không còn slot sống nhưng registry thô còn lease của CHÍNH session đó (đã hết hạn hoặc rỗng sau prune) thì CAS-commit bản đã prune;
  `apply_release` cập nhật `reg` cả ở nhánh `not mine`; cân nhắc `confirm` tự prune khi mọi ID PUBLISHED hoặc thêm lệnh `writer-session.py prune`. Thêm test vào `test_writer_session.py`/`test_writer_claim.py`, sửa 2 dòng doc. Chạy FULL suite (`run-tests.py --suites ci`) trước khi merge.

### WP-04 (P2) — `factory-extract-rows.yml` hard-code slot W1..W3
- `.github/workflows/factory-extract-rows.yml:42`: `re.match(r'^data/factory/extract-request(-W[1-3])?\.json$', req_path)` → `continue` với W4..W12; path filter dòng 16 (`extract-request-W*.json`) vẫn kích workflow nên run XANH mà không sinh `reports/factory/extracted-rows-W4.json`. Chú thích dòng 6 cũng ghi `W1..W3`.
- Bằng chứng thực tế: `4ad909523` (2026-10-16) "writer(W4): extract rows request…" phải ghi vào file legacy dùng chung `data/factory/extract-request.json` (112 ID), đúng kiểu đè nhau mà file theo slot sinh ra để tránh.
- AGENTS.md: "push `data/factory/extract-request[-Wn].json` … mỗi slot dùng file RIÊNG". Không test nào khóa regex này (`test_hardening.py:626-631` chỉ kiểm path filter và `git add`).
- Liên quan nhỏ: `push-selection.py:155-156 WRITER_PATH_FILES` chỉ có `extract-request.json` (file theo slot gây cảnh báo "path ngoài phạm vi writer").
- Đề xuất: regex nhận `-W<n>` và kiểm `1 <= n <= max_slots` đọc từ `data/factory/writer-pool.json` ngay trong step; thêm assert vào `test_hardening.py`/`test_writer_pool_contract.py`; bổ sung prefix `data/factory/extract-request-W` vào whitelist cảnh báo.

### WP-01 (P3) — Lease W1 tồn trong registry (dữ liệu)
Bằng chứng và cách xử lý: mục 3. Không sửa tay; tự lành ở `begin` kế.

### WP-05 (P3) — `confirm` không `--ids` sau push MỘT PHẦN chờ cả ID chưa hề push và nudge publisher vô ích
- `writer-session.py:922-923` lấy `ids` = toàn bộ ID của lease; `940-941` xếp ID PLANNED chưa push vào `waiting`; `969-973` nudge mà không kiểm ID đang chờ có draft trên origin.
- Tái hiện offline (`repro_sim.py` R2): lease 4 ID, push 2, cả 2 đã PUBLISHED → `confirm` (không `--ids`) rc=4 `PENDING`, `status {BLG-00003: PLANNED, BLG-00004: PLANNED}`, `nudged=3`,
  3 commit `draft-nudge(W1)` thừa trên origin (mỗi commit ở production kích một run Factory Publish no-op); `confirm --ids <2 ID đã push>` → rc=0.
- Docs đã khuyên dùng `--ids` (`AI-WRITER-QUICKSTART.md:95`), nên đây là bẫy mặc định, không phải lỗi dữ liệu.
- Đề xuất: mặc định chỉ theo dõi ID in-flight hoặc có draft trên origin (`origin_drafts_of`) hoặc `_recall_pushed()`; chỉ nudge khi còn ít nhất một ID như vậy; thêm test.

### WP-06 (P3) — Giới hạn hard-code ngoài writer-pool.json
- `writer-session.py:68 MAX_PUSH_IDS = 10` (dùng ở dòng 785-788) không đọc `WC.MAX_QUEUE_PER_PUSH`; `test_writer_pool_contract.py:42-49` không kiểm writer-session. Hiện 10 == 10 nên chưa sai; hạ `max_queue_per_push` thì client vẫn push 10 và selector refuse cả push.
- `writer-loop.py:51 MIN_READY_QUEUE = 100` lặp `data/factory-capacity.json thresholds.min_ready_queue` (các tool khác đọc file).
- `push-selection.py:487` thông báo ghi cứng "toi da 10 moi push".
- Đề xuất: dùng `WC.MAX_QUEUE_PER_PUSH`, đọc capacity json, format thông báo bằng biến; mở rộng contract test.

### WP-07 (P3) — Chuỗi/tài liệu còn nói 3 slot hoặc trạng thái cũ
- Code: `writer-session.py:21` (docstring `--slot W1|W2|W3|auto`), `:407-408`, `:445-446`, `:640` (thông báo `BAD_SLOT` "chi W1, W2, W3 …" — gõ `--slot W13` sẽ được bảo chỉ có W1..W3); `writer-loop.py:32`; `repair-agent.py:189` ("TTL (48h)", trong khi `begin` mặc định 12h).
- Docs coi `W4` là khóa slot HỎNG (sai từ khi pool = 12): `docs/MULTI-WRITER-ARCHITECTURE.md:41`, `docs/AI-WRITER-QUICKSTART.md:144`, `docs/RECOVERY.md:118`.
- `docs/AI-WRITER-QUICKSTART.md:58-59` ghi W1 `s-mistral-w1`/W2 `s-claude-w2` "đang dùng" — hiện không có lease sống nào; phiên gần nhất của W1 là `s-codex-seo-app-20261127` (không theo mẫu `s-<ai>-w<N>`, không có trong danh sách "đã dùng" ở `AGENTS.md:89`).
- `AGENTS.md:7` "chỉ còn 2 hàng PLANNED" — sự thật hiện tại 92 (BLG-06321..BLG-06412). (Đây là ghi chú quyết định có ngày; nên thêm ghi chú mới thay vì viết lại. Giữ nguyên chuỗi `max_slots=12` vì `test_agents_md_states_current_slot_limit` khóa.)

### WP-08 (P3) — `_drafts/.nudge-W3` tồn; file nudge không bao giờ được dọn
Bằng chứng: mục 4. Đề xuất: xóa trong cùng PR dọn dẹp (hoặc để nguyên — vô hại, mỗi slot tối đa 1 file, bị ghi đè ở lần nudge kế).

### WP-09 (P3) — Nhánh và artefact writer cũ
- Nhánh remote đã gộp/hết giá trị: `feat/dynamic-writer-pool-20261016` (0 commit riêng), `chore/archive-stale-drafts-20261027` (= #190 `2ccc76688`), `claude/multi-writer-factory-v2` (= #7 `2f3f20a1e`),
  `claude/docs-writer-slots` (= #11 `285e6c12e`), `staging/writer-1|2|3` (draft BLG-01094..01099, đều PUBLISHED), `w1-drafts-staging` (BLG-02463..02470, đều PUBLISHED).
- `data/factory/extract-request.json` (2026-10-16, 112 ID BLG-04679..04790, đều PUBLISHED), `data/factory/extract-request-W1.json` (2026-10-15, 20 ID, đều PUBLISHED) và `reports/factory/extracted-rows*.json` (`ca82883b7`, 2026-10-16) — cũ, vô hại, sẽ bị ghi đè ở request kế.
- Đề xuất: chủ repo quyết định xóa nhánh (ghi GitHub, không tự làm); artefact extract để nguyên.

## 6. Ghi nhận ngoài phạm vi (không lập finding WP)

- Hàng đợi: 92 PLANNED (BLG-06321..BLG-06412) < `min_ready_queue` 100 → `push-selection` in `IDLE QUEUE_LOW`, `production-watchdog.py --dry-run` in `WOULD WAKE` (không hoạt động 29.27h) + `QUEUE_LOW`. Cần refill chủ đề thật theo AGENTS.md (khu vực refill).
- BLG-06321..06330 từng được W6 (`a3a675b87`, 2026-11-01) lease nhưng không push; lease đã hết hạn và bị thay ở `0c29ddc28`; các hàng vẫn PLANNED tự do, không có draft trên main.
- Cron phục hồi backlog `17,47 * * * *`: 4 run schedule gần nhất của Factory Publish cách nhau 5–9 giờ (#1262 11-27T23:44Z, #1263 11-28T04:59Z, #1264 14:14Z, #1265 21:46Z, đều success trên `2c179803`) — GitHub trì hoãn schedule; nudge/push mới là trigger đáng tin.
- `data/state/writer-lock.json` `locked:false`; `transaction.json` `active:false`; không có hàng WRITING/QA/PASS/REPAIR → không có orphan.
- PR mở (#212, #200, #83, #38, #36, #35, #27, #26, #25) và issue mở (#211, #77, #20, #4, #3, #2): không cái nào thuộc hệ writer-pool.

## 7. Phụ lục — lệnh đã chạy (đều chỉ đọc)

```
python3 scripts/factory/writer-claim.py show | check-registry | status --writer W1 --session s-codex-seo-app-20261127
python3 scripts/factory/writer-loop.py status
python3 scripts/factory/validate.py --scope chunk            # PASS (0 cảnh báo)
python3 scripts/factory/push-selection.py --backlog          # published_edits 5 ID, mode skip
python3 scripts/factory/production-watchdog.py --dry-run
python3 …/audit/wp/ws_status_nofetch.py status               # writer-session status, không fetch
python3 …/audit/wp/ws_safe.py release|heartbeat|repair-registry|begin …   # commit/push bị chặn
python3 …/audit/wp/sim1.py ; sim_revise.py ; drafts_cmp.py ; repro_sim.py (TMPDIR=scratch)
WRITER_CLAIMS=…/audit/wp/claims-copy.json python3 scripts/factory/writer-claim.py release --writer W1 --all … ; … prune
```
`writer-session.py status` (không fetch) trả: `head 2c1798039a, slots {}, free_slots W1..W12, legacy_slots [], orphan_inflight [], planned_left 92, me null, next_action "begin --slot auto de nhan slot"`.
