# Audit Issues #2, #3, #4 (Factory refill / test hồi quy refill / no-progress + failure recovery)

- Repo: `/home/user/blog` (thuexemayhanoi/blog), HEAD `2c1798039a7dea89bd976c2ab18887ce9a514543` (= origin/main).
- Thời điểm audit: 2026-11-29 ~02:00Z. Bước này READ-ONLY: không sửa/commit/push, không ghi gì lên GitHub.
- `git status --short` sau toàn bộ lệnh: **rỗng** (không tệp tracked nào bị đổi).
- Cả 3 issue: state `open`, **0 comment**, `closed_by_pull_requests.total_count = 0` (đọc qua GitHub MCP `issue_read get` + `get_comments`).

## 0. Kết luận ngắn

| Issue | Kết luận | Việc còn lại tối thiểu |
|---|---|---|
| **#2** Make refill materialize claimable work or fail explicitly | **ĐÓNG ĐƯỢC NGAY** với bằng chứng (9/9 tiêu chí đạt; 2 tiêu chí viết theo workflow đã retire, đã có tương đương) | Chỉ còn ghi run ID vào issue rồi đóng (không cần code) |
| **#3** Semantic end-to-end regression tests for refill lifecycle | **Gần xong — 9/11 đạt, 1 STALE, 1 PARTIAL** | 2 bổ sung test nhỏ (ISS-04, ISS-05) rồi đóng; hoặc đóng ngay kèm ghi chú 2 khoảng trống P3 |
| **#4** Continuous-factory no-progress detection + failure recovery | **CHƯA đóng được** — 5/9 đạt, 3 PARTIAL, 1 lệch hợp đồng | (a) tầng soak đang ĐỎ tại HEAD và chưa từng chạy trên CI (ISS-03); (b) Agent #4 xử lý lock sai hợp đồng (ISS-02); (c) tín hiệu no-progress/queue chỉ là cảnh báo trong run xanh, chưa có test (ISS-07, ISS-08) |

Việc vận hành đang chờ (không phải lỗi code): hàng đợi **PLANNED 92 < min_ready_queue 100**, ledger **0 candidate STAGED** → lần refill kế tiếp sẽ ra `NEEDS_TOPIC_EXPANSION` (ISS-01).

## 1. Phương pháp và lệnh đã chạy (tất cả chỉ đọc / fixture temp)

| Lệnh | Kết quả |
|---|---|
| GitHub MCP `issue_read` (get + get_comments) cho #2, #3, #4 | body đầy đủ, 0 comment |
| GitHub MCP `actions_list list_workflow_runs factory-refill.yml` | 190 run; #190 `46065954568` success (2026-11-27), #183 `39631547877` failure (2026-10-21) |
| GitHub MCP `get_job_logs` job `140731185890` (run 46065954568) và run `39631547877` | xem mục 3 |
| GitHub MCP `actions_list` quality-gate.yml / production-watchdog.yml / factory-liveness.yml / factory-soak.yml / factory-publish-verify.yml / factory-publish.yml (event=schedule) | xem mục 3, 6 |
| `python3 scripts/factory/validate.py --scope chunk` | `KẾT QUẢ: PASS (0 cảnh báo)`, errors 0 |
| `python3 scripts/factory/validate.py --scope batch` → `<scratchpad>/audit/iss-validate-batch.log` | **FAIL, errors 596**, RC=1 (301 ID lệch hash evidence) |
| `python3 scripts/factory/queue.py --needs-refill` | `NEEDS REFILL: claimable 92 < 100` (rc 0) |
| `python3 scripts/factory/refill-queue.py --plan` | claimable 92, min 100, target 300 |
| `python3 scripts/factory/watchdog.py` | `HEALTHY_IDLE` (rc 0) |
| `python3 scripts/factory/production-watchdog.py --dry-run` | `QUEUE_LOW planned=92`, `WOULD WAKE` inactivity 29.19h (rc 0) |
| `python3 scripts/factory/tests/test_refill_semantics.py` (fixture temp) → `.../audit/iss-t-semantics.log` | **13/13 PASS**, RC=0 |
| Mutation test hermetic `.../audit/iss_mutation_t7.py` (đổi `--refill --yes` thành `--plan` trong BẢN SAO fixture) | op trả rc=1 + thông điệp `semantic postcondition` → T1 sẽ FAIL đúng như thiết kế |
| Repro hermetic `.../audit/iss_repro_lock.py` (fixture của `test_repair_agent.fixture()`) | Agent #4 "nhả" metadata của lock TƯƠI, sentinel vẫn còn (ISS-02) |
| Đọc baseline `.../scratchpad/run-tests-all-baseline.log` | 50 suite: 48 PASS, 2 FAIL (`test_soak_recovery`, `test_qa_modes`) |

Baseline liên quan khu vực này (đều PASS): `test_refill_safety` 21.5s, `test_refill_semantics` 24.6s, `test_refill_drift` 36.5s, `test_refill_g9` 2.1s, `test_watchdog` 82.9s, `test_production_watchdog` 1.8s, `test_supervisor_agent`, `test_repair_agent`, `test_agent_integration`, `test_hardening` 131s, `test_reports_resume`, `test_operator`, `test_workflow_syntax`, `test_pause_enforcement`, `test_publisher_push`, `test_multiwriter_sim`.

## 2. Sự thật hiện tại (code + data/state, không tin prose)

- `data/state/checkpoint.json`: status `PARTIAL_BLOCKED`, counts planned 92 / published 5837 / existing 473 / review 10 / blocked 1, `next_claimable_id = BLG-06321`, `last_completed_article_id = BLG-06413`, `updated_at 2026-11-27T20:49:33+00:00`.
- `data/state/refill-candidates.json`: `_meta.status = MATERIALIZED`, `candidates = 0`, `materialized = 5471`, `materialized_at 2026-11-27T20:47:16+00:00`.
- `data/factory-capacity.json`: `min_ready_queue 100`, `refill_target 300`, `hard_capacity 10000`.
- `data/factory/production-control.json`: `enabled: true`, `chunk_size: 2`.
- `data/state/writer-lock.json` `locked: false`; `data/state/transaction.json` `active: false`.
- Workflow hiện có: `factory-extract-rows.yml`, `factory-liveness.yml`, `factory-publish-verify.yml`, `factory-publish.yml`, `factory-refill.yml`, `factory-soak.yml`, `production-watchdog.yml`, `quality-gate.yml`.
- **Đã retire** (bị test chặn quay lại — `scripts/factory/tests/test_hardening.py:556-568`): `factory-operator.yml`, `factory-validate.yml`, `factory-capacity-validate.yml`, `factory-watchdog.yml`, … và `scripts/factory/tests/test_push_rebase_overlap.py` (`test_hardening.py:604-606`). `data/factory/operator-command.json` không còn tồn tại.
  → Nhiều câu trong body 3 issue (viết 2026-09-30 theo mô hình "file lệnh operator") đã **STALE**; phần dưới ánh xạ sang cơ chế tương đương hiện tại.

## 3. Issue #2 — "Make refill materialize claimable work or fail explicitly"

### 3.1 Ánh xạ tiêu chí nghiệm thu

| # | Tiêu chí | Trạng thái | Bằng chứng |
|---|---|---|---|
| 1 | Đúng một writer-lock owner trong refill critical section, không nested/self lock | **DONE** | `scripts/factory/factory-operator.py:1581-1596` — `op_refill` gọi `refill-queue.py --refill --yes` KHÔNG bọc `with_lock`, chỉ acquire lại cho phần đuôi sau khi subprocess trả về. `scripts/factory/refill-queue.py:683-697, 793-796` tự acquire/release sentinel O_EXCL. Test: `test_refill_semantics.py` T1a/T1b (nếu nested lock quay lại, subprocess gặp `FileExistsError` → rc=1 → T1a FAIL); `test_refill_safety.py` nhóm 1+8, 2, 3+7, A1, A2. |
| 2 | Có candidate hợp lệ: PLANNED sau > trước; matrix tăng; seed tăng | **DONE** | `factory-operator.py:1641-1658` (postcondition); `refill-queue.py:752-769`. Test T1a (chạy tại HEAD: `planned=95 matrix=6413->6416 seed=5837->5840`), T1c (STAGED 3→0, MATERIALIZED 5471→5474), T1d. |
| 3 | `next_claimable_id != null` sau refill thành công | **DONE** (có khoảng trống test P3 — ISS-04) | `factory-operator.py:1633-1636, 1647`. Test T1b. Lưu ý: fixture copy state thật nên `next_claimable_id` đã là `BLG-06321` TRƯỚC khi chạy op → T1b không chứng minh được chuyển `null → ID`. |
| 4 | Transaction inactive sau completion; lock release đúng ownership | **DONE** | T1b (`txn_active=False`, `lock_clean`); `test_refill_safety.py` A2/A2b/A2c (token ownership); run thật 46065954568 bước cuối: watchdog `HEALTHY_IDLE`, `lock_held: false`, `transaction_active: false`. |
| 5 | Không có candidate mới: không SUCCESS giả, trả `NEEDS_TOPIC_EXPANSION` (exit 1) | **DONE** | `factory-operator.py:1564-1580`; `refill-queue.py:668-673`. Test T2, T3, `test_refill_drift.py` D3f. **Run thật**: `39631547877` (#183, 2026-10-21, head `9ea7814d`) log: `NEEDS REFILL: claimable 65 < 100` → `NEEDS_TOPIC_EXPANSION ...` → `Process completed with exit code 1` → conclusion `failure`. |
| 6 | Chạy lại không duplicate seed/matrix; không reset matrix/checkpoint | **DONE** | T3 (hash matrix/seed/ledger/checkpoint giống hệt sau lần 2), T1e (không trùng id/slug/canonical/kw/intent), T1f (mọi hàng cũ giữ `(id,title,status)`), D3d. `refill-queue.py:731-733` (idempotent theo title), `:774-787` (ledger lifecycle). |
| 7 | Không ảnh hưởng bài PUBLISHED | **DONE** | T1f (drift=0 trên toàn bộ 6413 hàng cũ); P (tree-hash `data/` production không đổi); refill không ghi `_posts/`. Run thật 46065954568: PUBLISHED 5836 giữ nguyên, PLANNED 92→93. |
| 8 | Không hạ quality/SEO/business/legal gate | **DONE** | `factory-operator.py:90-91` `QUALITY_MIN = 75`, `SEO_MIN = 70`; `publish-gate.py:39-40` cùng giá trị; đường refill không chạm ngưỡng. |
| 9 | Bằng chứng run thật trên HEAD cuối: op refill SUCCESS/FAIL rõ ràng + validate xanh cùng HEAD | **DONE** (phần "factory-validate + factory-capacity-validate" là **STALE** — hai workflow đã retire) | Xem 3.2. |

### 3.2 Bằng chứng run thật

- **Refill SUCCESS**: Factory refill run **#190 id `46065954568`** (push `76b12b68`, 2026-11-27T20:46:59Z), job `140731185890`: mọi step `success` — Recover → Stage batch → Refill canonical → Light validation (`validate.py --scope chunk` + `queue.py --stats`) → Commit/push → Xác nhận trạng thái sạch. Log: `FINAL_PUSHED_HEAD=16c356604a24ca4d5a26ad74be6d23f0652714ad`, `ORIGIN_HEAD_AFTER=16c35660…`, watchdog `HEALTHY_IDLE`, status `PLANNED: 93`, `next_claimable: BLG-06321`.
- **Chuỗi sau refill chạy được** (tiêu chí "coordinator tiếp tục"): `16c356604` (refill bot) → `0c29ddc28` writer-claim W1 BLG-06413 → `9c0d13c23` draft push → `68e0c0562` "factory: new publish (BLG-06413)" — trong 3 phút cùng ngày.
- **Refill FAIL rõ ràng**: run **#183 id `39631547877`** (xem tiêu chí 5).
- **CI trên HEAD cuối** `2c179803`: Quality gate run **`46067082621`** (#1781) success — job `140734900430` (FULL: validate chunk + Jekyll build + link integrity + …) và job `140738304884` "Engine unit + concurrency tests (offline)" (`run-tests.py --suites ci --jobs 3`, gồm `test_refill_safety`, `test_refill_semantics`, `test_refill_drift`, `test_refill_g9`) đều `success`.
- Commit bot `16c356604` dùng GITHUB_TOKEN nên không tự kích hoạt gate (đúng AGENTS.md quy tắc 10) — validate chunk đã chạy TRONG chính run refill trước khi commit.

### 3.3 Kết luận #2

**Đóng được ngay.** Không cần thêm code. Việc còn lại (phần "Docs follow-up" của issue): ghi run ID vào issue rồi đóng `state_reason: completed`. `docs/PROC-PUBLISH.md:97,118-121` đã mô tả hợp đồng semantic hiện hành. Nội dung comment đề xuất ở mục 8.

## 4. Issue #3 — "Add semantic end-to-end regression tests for the refill lifecycle"

### 4.1 Ánh xạ tiêu chí

| # | Tiêu chí | Trạng thái | Bằng chứng / khoảng trống |
|---|---|---|---|
| 1 | Fixture hermetic/temp; không mutate production (purity trong suite) | **DONE** | `test_refill_semantics.py:155-224` (`make_fixture` trong `tempfile.mkdtemp`), `:549-553` (P: tree-hash `data/`); `test_refill_safety.py` P5; `test_refill_drift.py` PU. |
| 2 | Case A: PLANNED=0 + candidate PASS → seed/matrix/PLANNED tăng, next_claimable != null, txn inactive, lock clean | **DONE (điều kiện đầu chưa đúng nguyên văn — ISS-04)** | T1a–T1d (`:318-361`). Fixture copy matrix thật ⇒ bắt đầu với PLANNED=92 và `next_claimable_id` đã có, KHÔNG phải PLANNED=0/null. Nhãn T1a in sai: `planned 0 -> 95, matrix 6416 -> 6413, seed 5840 -> 5837` (`:326-329` — hard-code "0 ->" và đảo before/after; chỉ là nhãn, phần assert đúng). |
| 3 | Case B: không còn candidate → NEEDS_TOPIC_EXPANSION, không SUCCESS giả, không corrupt | **DONE** | T2 (`:450-463`), D3f (`test_refill_drift.py:259-266`), run thật 39631547877. |
| 4 | Case C: refill hai lần idempotent | **DONE** | T3 (`:436-448`). |
| 5 | Case D: HEAD đổi giữa critical section → STOP, không partial mutation, lock release | **DONE** | T4 (`:465-495`); `test_refill_safety.py` nhóm 4, 4b. |
| 6 | Case E: gate G1-G8 (nay G1-G9) fail → STOP, state nhất quán | **DONE** | T5 (`:497-517`); `test_refill_safety.py` nhóm 5; `test_refill_g9.py`; `refill-queue.py --selftest`. |
| 7 | Case F: concurrent refill → chỉ một writer mutate | **DONE** | T6 (`:519-547`, tiến trình thật gặp sentinel của writer khác → rc=1, không force-unlock); `test_refill_safety.py` nhóm 2 (8 thread qua helper thật → đúng 1 thắng), 2b–2d. |
| 8 | Regression sentinel: test FAIL nếu operator quay lại chỉ gọi `--plan` | **DONE** (ngầm trong T1) | Đã kiểm chứng bằng mutation hermetic (`iss_mutation_t7.py`): `MUTANT(plan-mode) rc=1`, `planned 92->92 matrix 6413->6413 seed 5837->5837 staged 3->3`, có thông điệp `semantic postcondition` ⇒ T1a (`rc1 == 0`) FAIL. Chưa có test ÂM tường minh cho nhánh postcondition (`factory-operator.py:1649-1658`) — ISS-04. |
| 9 | Test chạy trong `factory-validate.yml` VÀ `factory-capacity-validate.yml` | **STALE** (2 workflow đã retire) → tương đương **DONE** | `quality-gate.yml:421-449` job `engine-tests` chạy `run-tests.py --suites ci`; `scripts/factory/run-tests.py:46-48` chứa 4 suite refill; `test_hardening.py:1049-1093` (`EngineTestRunner`) khoá: mọi `test_*.py` thuộc một nhóm + gate chạy nhóm `ci`; `test_operator.py:306-329` khoá `verify --scope full` chứa `test_refill_safety` + `test_refill_semantics`. Run thật: job `140738304884` success trên HEAD. Khoảng trống nhỏ: không có assert buộc 4 suite refill phải ở nhóm **CI** (chuyển sang HEAVY/DATA vẫn xanh) — ISS-05. |
| 10 | Có test cho semantic guard "op refill" trong `factory-operator.yml` | **PARTIAL** (nguyên văn STALE: workflow + guard inline đã retire) | Guard hiện nằm trong code (`op_refill` postcondition) + `set -eu` ở `factory-refill.yml:101-104`. Hành vi được T1/T2/T3/D3 phủ, nhưng KHÔNG có test hợp đồng tĩnh cho bước refill của `factory-refill.yml` (thứ tự recover → stage → refill → validate → commit, không `|| true`/`continue-on-error`). `test_hardening.py:635-641` chỉ kiểm `contents: write`/`git push`/không `publish-gate`; `test_refill_drift.py` D4 chỉ kiểm concurrency + trigger; `test_workflow_syntax.py` chỉ `bash -n`. — ISS-05. |
| 11 | Không sửa test để che production bug | **DONE** (theo rà soát) | Lịch sử `git log -- scripts/factory/tests/test_refill_semantics.py`: 6 commit, đều thêm/siết (hermetic hoá, T8, G9, slugkit); assert so hash byte + rc chính xác, không có skip/xfail. |

"Docs follow-up" của issue: bảng mapping Case A–F **chưa** được ghi (`grep "Case [A-F]"` trong `scripts/factory/tests/` và `docs/` = 0 kết quả); docstring `test_refill_semantics.py:14-37` liệt kê T1–T8 nhưng không gắn nhãn Case — gộp vào ISS-04.

### 4.2 Kết luận #3

Lớp test đã có và xanh trên HEAD (CI thật + chạy lại cục bộ 13/13). **Còn 2 việc nhỏ, chỉ thêm test, không đổi engine**:

1. `scripts/factory/tests/test_refill_semantics.py` (ISS-04): thêm kịch bản T1 với checkpoint `next_claimable_id = null` (và biến thể PLANNED=0) trong fixture; thêm T7 tường minh (mutant `--plan` trong bản sao fixture → rc=1 + `semantic postcondition`); sửa nhãn T1a; ghi mapping Case A–F vào docstring; assert số nhóm test tối thiểu.
2. `scripts/factory/tests/test_hardening.py` (hoặc `test_refill_drift.py` D4d) (ISS-05): hợp đồng tĩnh cho `factory-refill.yml` + khoá 4 suite refill trong `rt.CI`.

Có thể đóng #3 ngay sau khi 2 bổ sung này xanh trên gate; nếu chủ muốn đóng sớm, đóng kèm ghi chú 2 khoảng trống P3.

## 5. Issue #4 — "Add continuous-factory no-progress detection and failure-recovery coverage"

### 5.1 Ánh xạ tiêu chí

| # | Tiêu chí | Trạng thái | Bằng chứng / khoảng trống |
|---|---|---|---|
| 1 | Detect SUCCESS nhưng published/planned/claimable không tiến triển → không SUCCESS giả | **PARTIAL** | Có: `scripts/factory/production-watchdog.py:115-166` (`last_valid_progress`: checkpoint, txn PUBLISHED, writer-claims, QA evidence), ngưỡng 2h (`:51`), 27 test trong `test_production_watchdog.py`; `scripts/factory/watchdog.py` (STALE_TXN/STALE_LOCK/STALE_CHECKPOINT/STALLED_ACTIVE exit 1, `test_watchdog.py` 14 test); `production-watchdog.yml` cron `*/30`. Run thật `46200330811` (2026-11-28T23:10Z, HEAD `2c179803`): `WATCHDOG_QUEUE: QUEUE_LOW planned=92`, `WOULD WAKE … inactivity 26.36h`. **Thiếu**: (a) tín hiệu chỉ là dòng log + `::warning::` trong run **success** (script luôn exit 0, `:38`); (b) cron `*/30` thực tế chỉ chạy ~4,4 lần/ngày (249 run kể từ 2026-10-03; 3 run gần nhất 09:39Z, 17:52Z, 23:10Z ngày 11-28); (c) "wake" trỏ `factory-operator.py prepare-next` (`:70`) — entrypoint của mô hình cũ, workflow `contents: read` nên không bao giờ có hiệu lực. → ISS-08. |
| 2 | Queue thấp kích hoạt refill path; hết candidate → NEEDS_TOPIC_EXPANSION | **DONE** (kích hoạt là thủ công theo thiết kế) | `queue.py --needs-refill` → `op_refill` → `NEEDS_TOPIC_EXPANSION` (T2/T3/D3f, run 39631547877). Tín hiệu queue thấp: `production-watchdog.py:230-264` (QUEUE_LOW/QUEUE_EMPTY), `push-selection.py:687-750` (IDLE_NO_DRAFTS/QUEUE_LOW/QUEUE_EMPTY + step summary), `writer-loop.py:111` (`needs_refill`, có test `test_writer_loop.py:104`). `queue_health`/`idle_diagnosis` **không có test nào** — ISS-07. |
| 3 | Sau refill có work, coordinator tiếp prepare → write → QA → publish | **DONE** | Chuỗi thật 2026-11-27 (mục 3.2); `test_multiwriter_sim` (PASS 1283s), `test_publish_flow`. |
| 4 | Network/tool interruption không reset factory; stale HEAD phải fetch/resume | **DONE** (1 khoảng trống P3) | `refill-queue.py:692-697` + T4; `test_refill_drift.py` D3a–D3f (refill bị ngắt sau materialize, trước checkpoint → validate fail-closed → `repair-checkpoint` → resume, không mất work, không duplicate); `test_publisher_push.py` 05/07/08 (rebase ≤3, không force); `test_reports_resume.py`; `test_writer_session`. Khoảng trống: vòng rebase inline của `factory-refill.yml:112-151` chỉ được `bash -n`, chưa có test hành vi — gộp ISS-07. |
| 5 | Transaction treo recover theo contract; unknown lock ownership phải STOP, không force unlock | **PARTIAL — có lệch hợp đồng** | Đạt: `op_recover` fail-closed (`factory-operator.py:1306-1385`), test `test_hardening.py` S8/S8a/S8c; preflight từ chối khi lock held (`:237-241`), soak i=13, T6; guard trong `factory-publish.yml:147-156`. **Lệch**: Agent #4 `release-stale-writer-lock` (`scripts/factory/repair-agent.py:93-127`) coi lock canonical (luôn `expires_at: null`) là "stale" → ghi đè metadata của lock TƯƠI và báo SUCCESS, đồng thời không gỡ sentinel → ISS-02. Nhánh `recover` khi lock đang giữ (`:1315-1321`) chưa có test trực tiếp — gộp ISS-07. |
| 6 | Workflow fail giữa chuỗi không làm mất checkpoint | **DONE** | Refill: mọi step `set -eu`, FAIL trước step commit ⇒ không commit state dở; publisher: FATAL không commit, pair FAIL recoverable không rollback (`test_hardening.py:761-765`, `test_factory_queue`); `run_reports_checked` (`factory-operator.py:953-964`) + S8; `test_reports_resume.py`. |
| 7 | Có fixture/test interruption + resume (hermetic) | **PARTIAL** | Trong CI: D3, S8/S8a/S8c, test_publisher_push, test_reports_resume — xanh. Tầng 4 `test_soak_recovery.py` (20 vòng + failure injection) **ĐỎ tại HEAD** ở `final_postcheck` (`:341-342` `validate('batch')`) vì 596 lỗi evidence có sẵn trong dữ liệu production được copy vào fixture; suite thuộc nhóm `heavy` (`run-tests.py:63`) nên gate không chạy; `factory-soak.yml` và `factory-publish-verify.yml` **0 run** từ trước tới nay. → ISS-03. |
| 8 | Diagnostic đủ: published, planned, next claimable, active transaction, writer lock, last progress point | **DONE** | `factory-operator.py:984-1010` `op status` in head, checkpoint (status/last_completed/next_claimable/in_progress_chunk), transaction_active, lock_held + holder, production_control, matrix_counts. Chạy thật trong run 46065954568 và `factory-liveness.yml` (run `41173363657` success). Bổ sung: `watchdog.py` (tuổi checkpoint/txn/lock), `production-watchdog.py` (last_valid_progress_at, queue vs min_ready_queue), `queue.py --stats`. |
| 9 | Pending command không được tiêu thụ → có tín hiệu rõ | **PARTIAL** (nguyên văn STALE: `operator-command.json` đã retire) | Tương đương mới: draft chờ publish → `push-selection.py --backlog` + cron `17,47` + `writer-session.py confirm` nudge (đạt). **Chưa có** cho refill: GitHub chỉ giữ MỘT run chờ mỗi concurrency group và hủy run chờ cũ, kể cả chéo workflow (`factory-publish.yml:19-21`, `docs/MULTI-WRITER-ARCHITECTURE.md:73`); `factory-refill.yml:53-55` cùng group `factory-publish` nhưng không có drain/cron/nudge — run refill bị hủy khi đang chờ thì batch + refill-request nằm im, tín hiệu duy nhất là run "cancelled". → ISS-08. |

### 5.2 Kết luận #4

**Chưa đóng được.** Việc tối thiểu còn lại, theo thứ tự:

1. **ISS-03** — làm xanh tầng soak và chạy nó thật trên CI: xử lý 301 ID lệch hash evidence bằng công cụ chuẩn `reattest-legacy-qa.py` (chủ duyệt), rồi dispatch `factory-soak.yml` + `factory-publish-verify.yml` và ghi run ID vào issue.
2. **ISS-02** — sửa `release-stale-writer-lock` theo `docs/RECOVERY.md:24-26` + thêm test với lock dạng canonical.
3. **ISS-07** — thêm test: `queue_health` (OK/LOW/EMPTY), `idle_diagnosis`, `recover` khi lock đang giữ, đường rebase của refill.
4. **ISS-08** — quyết định của chủ: tín hiệu no-progress/queue cạn có cần làm ĐỎ run hay không; chẩn đoán "refill đang chờ"; bỏ/đổi entrypoint wake cũ.

## 6. Findings chi tiết

### ISS-01 (P2) — Hàng đợi dưới ngưỡng, ledger rỗng: lần refill kế tiếp sẽ NEEDS_TOPIC_EXPANSION
- Bằng chứng: `queue.py --needs-refill` → `NEEDS REFILL: claimable 92 < 100`; ledger `candidates = 0`; run watchdog `46200330811`: `QUEUE_LOW planned=92 min_ready_queue=100`, inactivity 26.36h (cục bộ lúc audit: 29.19h). Batch gần nhất `data/factory/refill-batches/refill-2026-11-27-APP.json` chỉ có 1 chủ đề.
- Hành động (flow chuẩn AGENTS.md): coordinator/writer nghiên cứu chủ đề THẬT khác intent (cần ≥ 8 để vượt ngưỡng 100; tới 208 để đạt `refill_target` 300, không ép đủ số), tạo `data/factory/refill-batches/<date>-<tag>.json`, kiểm G1–G9 trên bản sao (`stage-refill-batch.py` + `refill-queue.py --verify`), push batch + bump `data/factory/refill-request.json` → `factory-refill.yml`; sau run xanh mới fetch main và `writer-session.py begin --slot auto`.
- Không autofix: cần nghiên cứu biên tập thật, cấm filler.

### ISS-02 (P2) — Agent #4 `release-stale-writer-lock` sai với lock canonical
- `scripts/factory/repair-agent.py:101-103`: `broken = (not exp or not lk.get('holder') or parse_iso(exp) <= now)`.
- Hai helper lock chuẩn LUÔN ghi `expires_at: None`: `scripts/factory/publish-gate.py:121-125`, `scripts/factory/refill-queue.py:584-589`. ⇒ mọi lock thật đều bị coi là "hết hạn/thiếu metadata", kể cả lock vừa acquire.
- Action chỉ sửa `writer-lock.json`, KHÔNG đụng sentinel `data/state/writer-lock.active` — trong khi `factory-operator.py:191-201` và `watchdog.py:117-120` coi sentinel là lock thật.
- `scripts/factory/supervisor-agent.py:109-112` verify `writer-lock-unlocked` chỉ đọc `wl.get('locked')` ⇒ Agent #5 có thể kết luận HEALTHY và nhả maintenance-lock trong khi operator vẫn bị sentinel chặn.
- Hợp đồng bị lệch: `docs/RECOVERY.md:24-26` ("Ghi đè lock chỉ khi sentinel không tồn tại…", "Không xóa sentinel còn sống của writer khác", "chỉ can thiệp khi `expires_at` đã quá hạn" — nhưng code không bao giờ đặt `expires_at`).
- Repro hermetic (fixture temp, script `iss_repro_lock.py`):
  ```
  BEFORE meta: {'locked': True, 'holder': 'publisher-live-run', 'expires_at': None, 'acquired_at': '2026-11-29T02:03:38+00:00'}
  BEFORE sentinel exists: True
  AGENT4_RESULT: SUCCESS
  AFTER meta: {'locked': False, 'holder': None, ... 'note': 'nhả bởi Agent #4 repair (release-stale-writer-lock): lock hết hạn/thiếu metadata; ...'}
  AFTER sentinel exists: True
  watchdog rc=0 ['Trạng thái: HEALTHY_ACTIVE', ...lock=True]
  operator lock_held_by_other -> True
  ```
- Vì sao test không bắt: `test_repair_agent.py:106-114` (`set_writer_lock`) luôn dựng lock có `expires_at` PAST/FUTURE và không tạo sentinel — không giống lock engine sinh ra.
- Mức ảnh hưởng thực tế: loại trừ lẫn nhau KHÔNG bị phá (sentinel còn), runner CI là ephemeral nên lock mồ côi hiếm khi được commit; nhưng công cụ phục hồi báo SUCCESS sai và ghi đè metadata của chủ lock đang sống.
- Đề xuất: (1) action đọc cả sentinel; sentinel còn + tuổi (`acquired_at`/`updated_at`) < ngưỡng 2h của watchdog → ESCALATE `refused-fresh-lock`; sentinel không còn + metadata `locked:true` → nhả metadata (đúng RECOVERY.md); sentinel mồ côi quá ngưỡng → chỉ gỡ khi token sentinel == token metadata, ngược lại ESCALATE; (2) verify của Agent #5 kiểm thêm sentinel; (3) test mới dùng `publish-gate.acquire_lock` thật để dựng fixture (fresh / stale / orphan-metadata); (4) cập nhật `docs/RECOVERY.md` về `expires_at`.

### ISS-03 (P1) — Tầng soak + verify deep/full ĐỎ tại HEAD; hai workflow audit chưa từng chạy
- `validate.py --scope batch` tại HEAD: `errors: 596` = 298 `content_sha256` + 298 `matrix_row_sha256`, **301 ID** khác nhau (295 ID dính cả hai). `--scope chunk`: 0 lỗi (nên Quality gate vẫn xanh).
- Mẫu nguyên nhân: BLG-01454 — evidence từ `5880d644b` (2026-10-06), bài bị đổi bởi `04d46bef1` "migrate: blog.thuexemaynguyentu.com as canonical site" (2026-10-07) ⇒ lớp "lệch hash do đổi domain" đã biết (AGENTS.md mục QA modes / `docs/LEGACY-QA-RE-ATTESTATION-PLAN.md`).
- Hệ quả trong khu vực này: `test_soak_recovery` FAIL (590s, hỏng ở `final_postcheck` `validate('batch')`, `test_soak_recovery.py:341-342`); `test_qa_modes` FAIL; ⇒ `factory-operator.py verify --scope deep|full` (`factory-operator.py:1401-1414`) không thể xanh; `factory-soak.yml` và `factory-publish-verify.yml` có `total_count: 0` run.
- Hành động: `reattest-legacy-qa.py plan` → chủ duyệt `--approval-ref` → `apply` (lô ≤ 300) → `verify`; ca chấm lại rớt đi `revise-published.py --domain-drift`. Writer/Routine KHÔNG tự `apply`. Sau đó dispatch `factory-soak.yml` + `factory-publish-verify.yml`, ghi run ID vào #4.
- Ghi chú: phần dữ liệu thuộc khu vực audit QA evidence; ở đây chỉ nêu vì nó chặn bằng chứng đóng #4. Không nới assert của soak để lấy xanh.

### ISS-04 (P3) — Khoảng trống nhỏ trong `test_refill_semantics.py`
- T1 không tái hiện điều kiện Case A (PLANNED=0, `next_claimable_id=null`): chạy tại HEAD `T1b … (BLG-06321)` — đúng bằng giá trị checkpoint trước khi chạy.
- Nhánh `REFILL FAIL: semantic postcondition` (`factory-operator.py:1649-1658`) không có test âm tường minh (`grep "semantic postcondition" scripts/factory/tests/` chỉ ra 2 dòng comment).
- Nhãn T1a sai (`test_refill_semantics.py:326-329`).
- Không có mapping Case A–F; không assert số nhóm test tối thiểu (xoá một nhóm T vẫn "N/N PASS").

### ISS-05 (P3) — Thiếu test hợp đồng tĩnh cho `factory-refill.yml` và khoá nhóm CI
- Không test nào assert: bước `factory-operator.py recover` (`:90`) → `stage-refill-batch.py --all` (`:96`) → `factory-operator.py refill` (`:104`) → `validate.py --scope chunk` (`:109`) → `git commit`; mỗi run block có `set -eu`; không `continue-on-error`; lệnh refill không kèm `|| true`.
- `EngineTestRunner` (`test_hardening.py:1049-1093`) không buộc `test_refill_safety/semantics/drift/g9` nằm trong `rt.CI`.

### ISS-06 (P3) — `factory-refill.yml` dùng Python trôi `3.x`
- `.github/workflows/factory-refill.yml:75` `python-version: "3.x"`; log run thật: 3.15.0 (2026-10-21), 3.15.2 (2026-11-27). Mọi workflow khác ghim `3.12` (`quality-gate.yml:65,438`, `factory-publish.yml:100`, `factory-liveness.yml:49`, `factory-soak.yml:36`, `factory-publish-verify.yml:48`). Mutator production chạy trên interpreter mà bộ test CI không chạy.

### ISS-07 (P3) — Thiếu test cho các tín hiệu/nhánh phục hồi của #4
- `production-watchdog.py` `queue_health`/`report_queue` và `push-selection.py` `idle_diagnosis`/`report_idle`: `grep` trong `scripts/factory/tests/` = 0 kết quả.
- `op_recover` khi lock đang giữ (`factory-operator.py:1315-1321`): không test trực tiếp (chuỗi `writer-lock đang giữ` không xuất hiện trong tests).
- Vòng commit/rebase inline của `factory-refill.yml:112-151`: chỉ `bash -n` (publisher có `publisher-push.py` + 17 test).

### ISS-08 (P2) — No-progress/queue cạn chỉ là cảnh báo trong run xanh; refill đang chờ có thể bị hủy im lặng
- `production-watchdog.py` luôn exit 0; run `46200330811` conclusion `success` dù `QUEUE_LOW` + 26h không tiến triển.
- Cadence thật: production-watchdog 249 run / ~56 ngày (kỳ vọng ~2.700 với `*/30`); cron publisher `17,47` cũng vậy — 4 run schedule gần nhất: 11-27 23:44Z, 11-28 04:59Z, 14:14Z, 21:46Z (cách nhau 5–9 giờ). Tài liệu ghi "mỗi 30 phút".
- `ENTRYPOINT = prepare-next` (`production-watchdog.py:70`) claim PLANNED → WRITING không xét lease (`factory-operator.py:1061-1069`) — trái mô hình đa-writer push-driven; hiện vô hại vì workflow `--dry-run` + `contents: read`, nhưng mọi run nhàn rỗi đều in `WOULD WAKE` (nhiễu).
- Pending refill: xem tiêu chí 9 mục 5.1. Lịch sử có run refill nào bị hủy hay chưa: **NOT_VERIFIED** (chưa quét hết 190 run).
- Cần chủ quyết: (a) QUEUE_EMPTY (và/hoặc QUEUE_LOW kéo dài + ledger rỗng) có làm đỏ run watchdog không; (b) thêm mã chẩn đoán `REFILL_PENDING` (candidate_id trong `refill-batches/` chưa có trong ledger) và `NEEDS_TOPIC_EXPANSION` (PLANNED < min + STAGED = 0) vào `WATCHDOG_JSON` + step summary; (c) bỏ hoặc đổi entrypoint wake; (d) sửa mô tả cadence trong docs.

### ISS-09 (P3) — Tài liệu/docstring lỗi thời trong khu vực
- `docs/ENGINE-RUNBOOK.md:230` liệt kê `test_push_rebase_overlap.py` (đã retire, bị `test_hardening.py:604-606` cấm quay lại).
- `scripts/factory/watchdog.py:9-10` ghi factory-liveness "cron tuần" — workflow chỉ `workflow_dispatch`.
- `scripts/factory/supervisor-agent.py:62-64,107` "đủ 5 workflow" (hiện 8; thiếu `factory-refill.yml`, `production-watchdog.yml`, `factory-extract-rows.yml`).
- `.github/workflows/factory-refill.yml:5,34,83` nhắc `factory-production.yml` (đã retire).
- `scripts/factory/production-watchdog.py:13-14` nói heartbeat không phải progress, nhưng `:144-148` tính `lease.heartbeat_at` là progress.
- `data/factory/refill-request.json` note: "chỉ kích hoạt khi queue hết hàng PLANNED" — thực tế ngưỡng là `< min_ready_queue`.
- `AGENTS.md` "chỉ còn 2 hàng PLANNED" — hiện 92 (prose; AGENTS.md tự nói không tin số đếm prose; sửa cần chủ).
- Body Issue #2/#3/#4 tham chiếu `factory-operator.yml`, `factory-validate.yml`, `factory-capacity-validate.yml`, `operator-command.json`, `test_push_rebase_overlap.py` — đều đã retire.

### ISS-10 (P3) — Chưa ghi bằng chứng/đóng issue
- #2 đủ điều kiện đóng; #3 gần đủ; #4 cần cập nhật checklist. Cả ba 0 comment.

## 7. Những gì ĐÃ ổn (không cần làm)

- Root cause gốc của #2 (operator chạy `--plan` rồi báo SUCCESS) đã được sửa và có 3 lớp chặn: `refill-queue.py:763-769`, `factory-operator.py:1641-1658`, `set -eu` trong workflow.
- 190 run `factory-refill.yml`; 8 run gần nhất: 7 success, 1 failure đúng nghĩa (NEEDS_TOPIC_EXPANSION).
- Tạm dừng bảo trì: `op_refill` + `stage-refill-batch.py` no-op sạch khi `enabled:false` (`test_pause_enforcement.py:178-204`).
- Drift checkpoint/matrix: fail-closed + `repair-checkpoint` (`test_refill_drift.py` D1–D3).
- Concurrency refill/publish cùng group, `cancel-in-progress: false` (`test_refill_drift.py` D4a–D4c).

## 8. Nội dung comment đề xuất (để bước sau đăng, bước này KHÔNG ghi GitHub)

**#2 (đóng, completed):** Refill SUCCESS thật: run 46065954568 (#190) → commit 16c356604 (PLANNED 92→93, validate chunk PASS trong run, watchdog HEALTHY_IDLE). Refill FAIL rõ ràng: run 39631547877 (#183) `NEEDS_TOPIC_EXPANSION`, exit 1. CI trên HEAD 2c179803: Quality gate 46067082621 (gate FULL + engine tests gồm test_refill_safety/semantics/drift/g9) success. Ghi chú: `factory-operator.yml`, `factory-validate.yml`, `factory-capacity-validate.yml` đã retire; tương đương là `factory-refill.yml` + `quality-gate.yml`.

**#3:** mapping Case A→T1, B→T2, C→T3, D→T4, E→T5, F→T6 (+ safety nhóm 2), sentinel→T7 (ngầm trong T1, đã kiểm bằng mutation); CI: quality-gate job engine-tests 140738304884. Còn 2 bổ sung test (ISS-04, ISS-05).

**#4:** cập nhật checklist theo bảng 5.1; blocker: ISS-03, ISS-02, ISS-07, ISS-08.

## 9. Tệp bằng chứng (scratchpad)

- `<scratchpad>/audit/iss-validate-batch.log`
- `<scratchpad>/audit/iss-t-semantics.log`
- `<scratchpad>/audit/iss_mutation_t7.py`
- `<scratchpad>/audit/iss_repro_lock.py`
- `<scratchpad>/run-tests-all-baseline.log`
