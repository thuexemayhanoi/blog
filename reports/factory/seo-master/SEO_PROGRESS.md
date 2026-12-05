# SEO PROGRESS — SEO Autopilot (đợt 5, 6)

## Hiện hành — 03/12/2026: PARTIAL_BLOCKED

[PR nháp #233](https://github.com/thuexemayhanoi/blog/pull/233): 6 bài sửa, canonical QA 6/6. Production đã xác minh ở baseline `0a8c4c01` (PR #232), chưa có deploy mới. Xem `autopilot/final-backlog-2026-12-03.md` và `SEO_CHECKPOINT.json` để nối việc mà không làm lại. GSC finalized đã cập nhật đến 30/11; 39 quyết định phân biệt intent có bằng chứng. Các phần dưới giữ nguyên làm lịch sử.

Cập nhật: 29/11/2026 (mục 0). Các mục 1–6 là ảnh chụp 18/11/2026, giữ làm lịch sử. Nguồn số liệu: `SEO_CHECKPOINT.json`, `MASTER_SEO_MATRIX.csv`, `autopilot/batch-log.csv`, `gsc/`.
Nhãn: **ĐÃ THỰC HIỆN** (có commit), **ĐÃ XÁC MINH** (có kiểm tra chạy được), **MỚI ĐỀ XUẤT**, **CHỜ DUYỆT**, **KHÔNG THỂ THỰC HIỆN**.

## 0a. Chốt sổ — 29/11/2026 (BLOG — FINAL CHECKPOINT CLOSURE): COMPLETE

Báo cáo nghiệm thu: `total-cleanup-2026-11-29/FINAL-CHECKPOINT-CLOSURE.md`. Production đang chạy `e628bd2b` (refill của bot, chứa PR #228 = `18617b10`).

| Hạng mục | Kết quả |
|---|---|
| 5 bài evidence lệch hash (ISS-14) | ĐÃ THỰC HIỆN, ĐÃ XÁC MINH: viết lại có chủ duyệt, 5/5 bài 100/100 PASS; `validate.py --scope full` 0 lỗi; production 5/5 khớp bản build |
| Hàng đợi (ISS-15) | ĐÃ THỰC HIỆN: 10 chủ đề thông tin, PLANNED 92 → 102 (BLG-06414…06423) |
| Hai URL chưa di trú | Ngoại lệ đã duyệt, giữ nguyên URL (ISS-21) |
| Firefox, WebKit, quét secret (ISS-20) | ĐÃ XÁC MINH: 133/133 mỗi engine; gitleaks toàn lịch sử 0 phát hiện |
| Search Console mới (ISS-19) | KHÔNG THỂ THỰC HIỆN: BLOCKED_EXTERNAL, chưa connector nào đọc được property blog |

Phân loại sau chốt: KEEP 8030 · OPTIMIZE 169 · DUPLICATE_REVIEW 127 · LEGAL_REVIEW 111 · QA_PASS 64 · BLOCKED 18 · CONTENT_UPGRADE 8.

## 0. Trạng thái hiện hành — 29/11/2026 (đợt 6: BLOG TOTAL CLEANUP & PRODUCTION SYNC)

Báo cáo đầy đủ: `total-cleanup-2026-11-29/TOTAL-CLEANUP-FINAL-REPORT.md`. Production đang chạy `main` `1c1c0b38`.

| Hạng mục | Số liệu 29/11 | Nguồn |
|---|---|---|
| Tệp HTML của bản build | 8.528 = 7.120 trang thật + 1.408 trang chuyển hướng (meta refresh, không phải 301) | `inventory-summary.json` |
| Loại trang | 6.320 bài · 721 trang danh sách · 56 hub · 7 pillar · 14 trang · 1 trang chủ · 1 trang 404 | `MASTER_SEO_MATRIX.csv` |
| Sitemap | 7.118 URL; production trả 200 cho 7.118/7.118 | run `46249429339` |
| Hàng matrix | PUBLISHED 5.837 · EXISTING 473 · REVIEW 10 · PLANNED 92 · BLOCKED 1 | `data/content-matrix.csv` |
| Evidence bài PUBLISHED | nguyên vẹn 5.832 · lệch 5 (ISS-14) | `validate.py --scope full`: 7 lỗi của 5 ID |
| Lỗi kỹ thuật P0/P1 trên bản build | 0 | `total-cleanup-2026-11-29/seo-audit-summary.json` |
| Phân loại | KEEP 8031 · OPTIMIZE 169 · DUPLICATE_REVIEW 127 · LEGAL_REVIEW 111 · QA_PASS 59 · BLOCKED 22 · CONTENT_UPGRADE 8 | `autopilot/matrix-summary.json` |
| Search Console | vẫn là snapshot 08/10–15/11 (1.967 click · 105.973 lượt hiển thị); chưa có snapshot mới (ISS-19) | `gsc/gsc-snapshot.json` |

Đã vào `main` và deploy trong đợt 6 (ĐÃ XÁC MINH trên production):

- PR #225 → `487b21f1`: toàn bộ đợt 5 (lô B01 18 bài, lô L1 30 bài với 75 liên kết mới, 404 gợi ý tìm bài, snapshot GSC), re-attest 294 evidence
  (R18, R19), sửa a11y và giao diện, khóa `retire-slug-stubs.py apply`, sửa công cụ phục hồi, công cụ `scripts/qa/`.
- PR #226 → `1c1c0b38`: sửa gốc 7 bài pháp lý và lành evidence BLG-00872 qua `revise-published.py`.
- 59 bài đã sửa qua công cụ chuẩn đều ở trạng thái QA_PASS và đã deploy (`autopilot/batch-log.csv`).

Việc mở, theo thứ tự (chi tiết và cổng chủ ở `SEO_ISSUES.csv`):

1. ISS-14 — 5 bài evidence lệch hash không có đường công cụ chuẩn (chờ chủ).
2. ISS-19 — quyền Search Console để lấy snapshot mới; sau đó đo hợp nhất 756 URL cũ còn lượt hiển thị (ISS-01).
3. 74 bài `CONTENT_FIX_UNBLOCKED`: từng bị chặn sửa vì evidence lệch, nay evidence nguyên vẹn — rà lại phần cần sửa ghi trong `content-fix-blocked.csv`.
4. ISS-15 — hàng đợi 92 < 100, cần chủ đề mới thật ngoài vùng thương mại.
5. ISS-09 — 9 bài mã `TT_SAT_HACH` còn trích Thông tư 35/2024/TT-BGTVT trong thân bài (đang có lớp đính chính hiển thị).
6. ISS-17, ISS-16, ISS-18, ISS-20.

## 1. Kiểm kê (lịch sử: ĐÃ XÁC MINH trên build 17/11, main e3bf094c)

| Hạng mục | Số lượng |
|---|---|
| URL thật của site | 7.121 (6.319 bài, 721 trang danh sách, 56 hub, 7 pillar, 14 trang, 3 trang chuyển hướng, 1 trang chủ) |
| URL trong sitemap | 7.117 (không có noindex/404) |
| Bài nháp trong `_drafts/` | 5 (+1 mẫu) — thuộc nhà máy, không đụng |
| Hàng matrix | PUBLISHED 5.836 · EXISTING 473 · REVIEW 10 · PLANNED 92 · BLOCKED 1 |
| Evidence QA của bài PUBLISHED | nguyên vẹn 5.509 · lệch hash 327 (chỉ sửa được qua reattest có chủ duyệt) |
| Lỗi kỹ thuật đo được | 0 (canonical, noindex, H1, JSON-LD, liên kết nội bộ hỏng, sitemap) — `check-regressions.py` 10/10 |
| Hiệu năng trang chủ (Lighthouse, 17/11) | mobile LCP 1,2 s · CLS 0 · TBT 0 ms; CrUX: LCP/CLS FAST, FCP AVERAGE |

## 2. Search Console (ĐÃ XÁC MINH, 08/10–15/11/2026)

- 1.967 click · 105.973 lượt hiển thị · CTR 1,86% · vị trí TB 7,8. 3.273/7.121 URL có lượt hiển thị; 3.848 URL `NO_GSC_DATA`.
- Mobile chiếm 81% click (vị trí 6,7); desktop vị trí 11,9.
- 205 bài vị trí 5–20 với ≥ 100 lượt hiển thị (cộng URL cũ + mới).
- **Rủi ro lớn nhất (ISS-01):** URL cũ đ→d đã gỡ (404) vẫn nhận ~470–600 lượt hiển thị/ngày; URL mới mới ~80–110/ngày; mẫu 20 URL mới chủ lực chỉ 1 URL đã index.

## 3. Phân loại tự động (MASTER_SEO_MATRIX.csv)

| classification | URL | Ghi chú |
|---|---|---|
| KEEP | 6.594 | chưa có tín hiệu cần sửa (không có nghĩa là bài tốt hay kém) |
| OPTIMIZE | 179 | GSC vị trí 5–20, ≥ 100 lượt hiển thị, evidence nguyên vẹn |
| DUPLICATE_REVIEW | 124 | cùng khóa cannibalization hoặc chung ≥ 3 truy vấn GSC |
| LEGAL_REVIEW | 112 | pháp lý rủi ro cao, chưa đối chiếu văn bản |
| BLOCKED | 104 | content-fix-blocked hoặc evidence lệch hash |
| CONTENT_UPGRADE | 8 | ≥ 100 lượt hiển thị nhưng vị trí > 20, hoặc < 800 từ |
| TECHNICAL_FIX | 0 | |

## 4. Lô

| Lô | Phạm vi | Kết quả | Commit |
|---|---|---|---|
| L1 | 30 bài legacy chưa có liên kết trong thân bài | QA_PASS: 76 liên kết (90 đề xuất, loại 14) | b689bb61 |
| B01 | 20 bài GSC 5–20 + 5 chủ đề chủ chỉ định | QA_PASS 18 bài (92 edit); BLOCKED 2 (bản vá chuẩn bị sẵn) | 068599c5 |
| B02 | 30 bài OPTIMIZE kế tiếp + cụm 50cc | ĐANG CHẠY: audit 30/30, phản biện 8/29 | — |
| L2 | 30 bài legacy kế tiếp | TODO | — |

## 5. Đã thực hiện ở đợt 5 (lịch sử 18/11; từ 29/11 đã vào main qua `487b21f1` và đã deploy)

- 068599c5 — B01: 18 bài sửa nội dung qua revise-published (chấm lại độc lập).
- b689bb61 — L1: 76 liên kết nội bộ cho 30 bài legacy.
- 99cd5a01 — đính chính pháp lý BLG-00614.
- ae13e058 — trang 404 gợi ý tìm bài (86,9% đúng bài ở vị trí 1 theo mô phỏng).
- a5e5c241 — kiểm kê + GSC + MASTER_SEO_MATRIX + SEO_ISSUES + checkpoint.
- Tổng: 48 URL đã sửa và QA_PASS; 0 URL deploy.

## 6. Chờ chủ quyết định tại 18/11 (lịch sử; ISS-01 và ISS-02 đã xong, danh sách hiện hành ở mục 0)

1. ISS-01 — khôi phục trang chuyển hướng HTTP 200 + meta refresh + canonical cho URL cũ đã gỡ (dry-run rollback OK).
2. ISS-02 — duyệt reattest 28 bài ELIGIBLE (có BLG-00614, BLG-00870 — hai bài nhiều lượt hiển thị nhất, vị trí 16,7 và 21,9).
3. Đưa nhánh vào `main` để deploy (PR + Quality gate).
4. ISS-07 seo_title ngắn (quy tắc cấm đổi title), ISS-08 công cụ thêm liên kết cho bài có evidence, ISS-11 ảnh thật.

## P1 tiếp nối 02 (03/12/2026)

13 bài sửa và QA canonical; 10 mục đóng, còn 194 TODO và 14 BLOCKED. Xem [lô P1 tiếp nối 02](autopilot/p1-resume-02-2026-12-03.md). Chưa merge hoặc deploy.

## P1 tiếp nối 03 (03/12/2026)

3 bài QA canonical, 5 kết luận trùng; còn 187 TODO và 14 BLOCKED. Xem [báo cáo lô](autopilot/p1-resume-03-2026-12-03.md). Chưa deploy.

## P1 + bảng giá website chính (03/12/2026)

8 bài sửa, 5 TODO và 2 BLOCKED đóng. Còn 182 TODO và 12 BLOCKED. Xem [báo cáo](autopilot/p1-price-04-2026-12-03.md). Chưa deploy.

## Lô P1 an toàn và giấy tờ (03/12/2026)

5 bài qua đối soát; còn 177 TODO và 12 BLOCKED. Xem [báo cáo](autopilot/p1-safety-05-2026-12-03.md). Chưa deploy.

## Lô P1 an toàn tầm nhìn và đồng hồ Vision (03/12/2026)

3 bài qua đối soát; còn 174 TODO và 12 BLOCKED. Xem [báo cáo](autopilot/p1-health-vision-06-2026-12-03.md). Chưa deploy.

## Lô P1 pháp lý, điểm đến và thao tác xe (03/12/2026)

7 bài qua đối soát; còn 167 TODO và 12 BLOCKED. Xem [báo cáo](autopilot/p1-legal-travel-07-2026-12-03.md). Chưa deploy.

## Lô P1 đăng ký và bảo hiểm (03/12/2026)

Hai bài qua canonical QA. Còn 165 TODO (78 P1, 87 P2) và 12 BLOCKED. Xem [báo cáo lô](autopilot/p1-registration-insurance-08-2026-12-03.md). Chưa phát hành.

## Lô P1 hồ sơ, lệ phí và biển STOP (03/12/2026)

Ba bài qua canonical QA. Còn 162 TODO (75 P1, 87 P2) và 12 BLOCKED. Xem [báo cáo lô](autopilot/p1-law-road-09-2026-12-03.md). Chưa phát hành.

## Lô P1 đèn mũi tên và làn đi thẳng (03/12/2026 UTC)

Hai bài qua canonical QA; còn 160 TODO (73 P1, 87 P2), 12 BLOCKED. Đã rà lại từng blocker, xác định 3 ứng viên thử sửa thân. [Báo cáo và nguồn](autopilot/p1-road-10-2026-12-03.md). Chưa phát hành.

## Lô P1 B02: an toàn sạc xe điện (03/12/2026 UTC)

BLG-05025 sửa hồi quy thân bài, không cộng trùng. Mô tả gây hiểu lầm vẫn bị khóa. Còn 159 TODO (72 P1, 87 P2), 13 BLOCKED. [Báo cáo lô](autopilot/p1-b02-11-2026-12-03.md). Chưa phát hành.

## Lô P1 chứng từ thu hồi và xe thế chấp (03/12/2026 UTC)

Hai bài hồi quy đã qua QA, một bài xe đạp điện được đối chiếu pháp lý và giữ nguyên; không cộng trùng. Còn 156 TODO (69 P1, 87 P2), 13 BLOCKED. [Báo cáo lô](autopilot/p1-legal-transfer-12-2026-12-03.md). Chưa phát hành.

## Lô P1 đăng ký, tạm giữ và thiết bị âm thanh (03/12/2026 UTC)

Ba lỗi nội dung đã sửa và qua QA trong PR nháp; một bài tiêu chuẩn A1 đối chiếu nguồn chính, giữ nguyên. Còn 152 TODO (65 P1, 87 P2), 13 BLOCKED. [Báo cáo lô](autopilot/p1-legal-road-13-2026-12-03.md). Chưa phát hành.

## Lô P1 14: biển phụ và cầu Thăng Long (04/12/2026)

Sửa hai hồi quy, giữ nguyên metadata/URL. Còn 150 TODO (63 P1, 87 P2) và 13 BLOCKED. Xem [báo cáo lô](autopilot/p1-legal-road-14-2026-12-04.md). Chưa phát hành.

## Lô 15 (04/12/2026)

Đóng 3 mục, đối chiếu ISS-03/08/09. Còn 147 TODO và 13 BLOCKED trong hàng đợi; phát hiện ISS-03 ghi riêng. [Bằng chứng](autopilot/p1-legal-opt-15-2026-12-04.md). Chưa phát hành.

## Lô 16 (04/12/2026): pháp lý, xe 50cc và liên kết

Sửa 3 TODO P1, khắc phục hồi quy ISS-03 ngoài hàng gốc và xác minh 3 link bổ sung trong thân bài legacy. Còn 144 TODO (57 P1, 87 P2) và 13 BLOCKED. [Báo cáo và nguồn](autopilot/p1-legal-links-16-2026-12-04.md). Chưa phát hành.

## Lô 17 (04/12/2026): đường đi, giấy tờ và sát hạch

Đóng sáu TODO và chuyển hai mục ngoài quyền sang bảng chờ, trong đó một bài đã đính chính thân. Còn 136 TODO và 15 BLOCKED. Xem [nguồn và bằng chứng](autopilot/p1-p2-travel-papers-17-2026-12-04.md). Chưa phát hành.

## Lô 18 (04/12/2026): Honda, gửi xe và nồng độ cồn

Đóng 8 TODO, còn 128 (48 P1, 80 P2) và 15 BLOCKED. [Nguồn và QA](autopilot/p1-p2-honda-alcohol-18-2026-12-04.md). Chưa phát hành.

## Lô 19: VNeID, A1, phanh Vision và dừng đỗ (04/12/2026)

7 bài qua canonical và HTML; 129 bài riêng biệt thay đổi so với main. Còn **121 TODO (44 P1, 77 P2), 15 BLOCKED**. Full 0 lỗi, chờ Quality Gate đúng HEAD; chưa phát hành. [Bằng chứng](autopilot/p1-p2-vneid-road-19-2026-12-04.md).

## Lô 20: vận hành xe, cầu Thanh Trì, dừng đỗ và rượu bia

7 mục qua QA, 1 mục chuyển chờ duyệt riêng (không sửa). Còn **113 TODO (39 P1, 74 P2), 16 BLOCKED**, 136 bài khác main; chưa phát hành. [Bằng chứng](autopilot/p1-p2-traffic-alcohol-20-2026-12-04.md).

## Lô 21 (04/12/2026): hoàn tất hàng đợi 113 TODO, DUPLICATE_REVIEW, B02/L2

Tiếp PR #233 từ `f5c41f35`. Mỗi bài chỉ một backup `revise` trong PR; bài đã có backup lô khác không sửa lần hai (gate verify mọi backup).

- **OPTIMIZE 39 + CONTENT_UPGRADE 1 (P1)**: 33 bài sửa theo GSC 08/10–30/11 (`revise-20261204-seo-o4`), 3 bài trong lô DUP; BLG-06181 đạt sẵn; BLG-01703 mọi sửa bị phản biện loại; BLG-00648, BLG-01175 sai sự thật ở luận điểm chính, chờ chủ viết lại.
- **LEGAL_REVIEW 73 (P2)**: 56 bài sửa theo văn bản chính thức (`revise-20261204-seo-legal-a/b/c`), 15 bài đối chiếu khớp, 2 bài không thấy câu sai.
- **DUPLICATE_REVIEW 64**: 63 bài tách góc riêng (`revise-20261204-seo-dup-a/b/c/d`, 3 bài legacy sửa trực tiếp), BLG-03119 giữ nguyên; BLG-00714 (trùng hoàn toàn) và BLG-01046 (sai địa chỉ) chờ chủ.
- **B02**: 29/30 ID có QA_PASS trong batch-log; BLG-05025 chặn ở meta (chủ duyệt). **L2**: đóng theo ISS-08 (6.350/6.350 thân bài có liên kết).
- **Nối tiếp**: 22 bài có sửa đã phản biện nhưng đã có backup lô khác trong PR, lưu ở `autopilot/followup-after-pr233-2026-12-04.json` cho PR sau merge.
- **Chủ quyết định**: 44 mục trong `autopilot/owner-review-2026-12-04.csv` (16 BLOCKED, 5 bài sai sự thật, 13 cặp gần trùng, số liệu kinh doanh cần bổ sung, ISS-07/10/11/18).

Hàng đợi TODO trong phạm vi được phép: **0**. Phần còn lại là việc của chủ hoặc PR nối tiếp.

## Lô 22 (04/12/2026): nghiệm thu PR #233 và PR nối tiếp 22 bài

- **PR #233 trên production**: squash `daf27b24`; trên đúng SHA này Quality gate (push), Pages build/deploy, Factory soak, Factory publish verify và production watchdog đều SUCCESS. Kiểm lại 346/346 bài đổi trong PR trên production: status 200, canonical tự trỏ, một H1, title, thân bài, khối bài liên quan, tập liên kết trong `<main>` khớp bản dựng cục bộ; 0 khối đính chính pháp lý. ISS-08 không có regression -> DONE.
- **SEO-FOLLOWUP-233**: rà lại 51 sửa hoãn trên văn bản main (không mâu thuẫn với nội dung PR #233; dữ kiện cửa hàng khớp `data/business-facts.json`; trích điểm b/d khoản 2 Điều 18 NĐ 168 khớp `legal-verification.json`). Plan lần đầu 17/22; 5 bài REGRESSION (BLG-04563, 04587, 04588, 04637 vượt `word_count` ±15% `word_target`; BLG-05157 đoạn >160 từ). Không hạ chuẩn: rút gọn mệnh đề phụ, giữ ý pháp lý (bản áp `autopilot/followup-233-applied-2026-12-04.json`, 50 sửa). Plan 22/22, apply + verify chấm lại độc lập 22/22 sạch (`revise-20261204-seo-followup`).
- **ISS-03**: BLG-05587 thêm câu xác định góc riêng (người có bằng ô tô, chưa có bằng xe máy); theo dõi GSC 28 ngày sau deploy.
- **SEO_ISSUES**: 18 lô `PARTIAL_LOCAL_QA_PASS` của PR #233 chuyển `DONE_MONITORING` (3 lô còn phần chờ chủ: `PARTIAL_DEPLOYED_OWNER`); SEO-DUP/SEO-OPT 04/12 `DONE_MONITORING`.

## Đóng chiến dịch (04/12/2026): PR #234 trên production, đối chiếu ISS-08, hồ sơ chủ

- **PR #234** (22 bài nối tiếp, 50 sửa): squash `be1ff826`; Pages build/deploy 47319548594 SUCCESS, deployment github-pages trỏ đúng đầu `main`; Quality gate push 47319550105 SUCCESS (content FAST + Engine tests). Production 22/22 bài khớp bản dựng (200, canonical, một H1, title, thân bài, liên kết, 0 khối đính chính).
- **6.340 / 6.350**: chênh 10 bài là 10 hàng matrix REVIEW legacy mà bộ kiểm hồi quy lọc bỏ; 30.667 và 32.131 là hai đơn vị đếm khác nhau (đích khác nhau / thẻ `<a>`). Đếm lại cùng bản dựng khớp cả hai; 0 bài không có liên kết thân bài. [Đối chiếu](autopilot/iss08-reconcile-6340-6350-2026-12-04.json).
- **Hồ sơ**: batch-log +339 hàng DEPLOYED (317 PR #233, 22 PR #234); Master Matrix TODO 0, DEPLOYED 505, QA_PASS 328, BLOCKED 16, OWNER_REVIEW 4; SEO_ISSUES ISS-03 và SEO-FOLLOWUP-233 `DONE_MONITORING`.
- **44 mục chủ quyết định**: ghi riêng, chia 7 nhóm, có cột để chủ ghi quyết định: [owner-decisions-final-2026-12-04](autopilot/owner-decisions-final-2026-12-04.md).
- **Kết thúc Autopilot**: checkpoint khóa; không có lịch lặp nào của chiến dịch để hủy. [Báo cáo nghiệm thu cuối](autopilot/closeout-final-2026-12-04.md).

## Owner backlog sau PR #235 — 2026-12-04

Đã đối soát 44 mục + 10 bài REVIEW; 22 thân bài và 1 meta an toàn đã qua canonical QA; chỉ meta BLG-05025 được duyệt riêng thay đổi. Chi tiết: [sổ đối soát](autopilot/owner-closeout-235/dispositions.csv).

Checkpoint mở, chưa nghiệm thu production. Không tính nghiệm thu cũ cho SHA mới.

## Final SEO Closeout Ultra — 04/12/2026 UTC

Đối chiếu 31 mục còn lại. 11 bài sửa trên nhánh ứng viên, 1 đề mục hoàn cọc được giữ sau đối chiếu, 19 mục cần quyết định. Kiểm tra 49 URL Production, gồm 23 URL PR #236. Sitemap có đủ 6.350 bài và 7.153 URL tổng cộng. Checkpoint PARTIAL_BLOCKED, chờ nghiệm thu ứng viên và Production Watchdog. [Đối soát](autopilot/final-closeout-ultra/final-dispositions.csv) · [FINAL OWNER REVIEW](autopilot/final-closeout-ultra/FINAL_OWNER_REVIEW.csv).

## Nghiệm thu PR #237 — 2026-12-05 UTC

11/11 URL khớp bản dựng sau khi triển khai 957a300d767ccae3a0039a02658ebdf9d827fb6a. Quality Gate và Engine Tests đạt. Production Watchdog chạy chỉ đọc trên SHA phát hành đạt SYNC. Checkpoint CLOSED_WITH_OWNER_EXCEPTIONS, còn 19 quyết định đã ghi trong FINAL OWNER REVIEW.
