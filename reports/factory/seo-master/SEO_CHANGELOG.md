# SEO CHANGELOG — chương trình SEO Autopilot (đợt 5 từ 17/11/2026, đợt 6 ngày 29/11/2026)

Nhật ký mọi thay đổi do chương trình Autopilot thực hiện, mới nhất ở trên. Mỗi mục: commit, phạm vi, bằng chứng QA,
trạng thái deploy. "Đã deploy" chỉ ghi khi commit đã vào `main`, Pages deploy SUCCESS và URL live đã kiểm.
Lịch sử đợt 1–4: `fix-log.csv`, `deployment-verification.md`, `checkpoint.json`.

## 2026-11-29

### chốt sổ — BLOG FINAL CHECKPOINT CLOSURE (PR #228 → `18617b10`; refill `e628bd2b`)
- `revise-published.py --owner-rewrite` (danh sách đóng `data/factory/owner-rewrite-approved.json`); lô `revise-20261129-owner-rewrite`:
  BLG-00484, 00485, 00493, 01478, 01479 viết lại có chủ duyệt, 100/100 PASS, giữ title/permalink/liên kết/heading. `_data/price-notices.json` 13 → 9.
- `refill-2026-11-29-INFO`: 10 chủ đề thông tin → BLG-06414…06423 PLANNED (run `46276948041`).
- `docs/SLUG-URL-POLICY.md`: BLG-00485, BLG-00576 giữ nguyên URL (ngoại lệ đã duyệt).
- `functional_qa.cjs --engine`; Firefox 155 và WebKit 26.6 133/133; gitleaks toàn lịch sử 0 phát hiện.
- Quality gate: PR run `46274227155`, push run `46276948063` xanh; Pages run `46277001056` SUCCESS; production 5/5 URL khớp bản build.
- Master Matrix, Excel, SEO_CHECKPOINT, SEO_ISSUES (ISS-14/15/20 DONE, ISS-19 BLOCKED_EXTERNAL, ISS-21), fix-log TC-16…TC-19, batch-log TC-REWRITE.
  Báo cáo: `total-cleanup-2026-11-29/FINAL-CHECKPOINT-CLOSURE.md`.


Đợt 6 — BLOG TOTAL CLEANUP & PRODUCTION SYNC. Báo cáo: `total-cleanup-2026-11-29/TOTAL-CLEANUP-FINAL-REPORT.md`. Bảng thay đổi từng mục: `fix-log.csv` (TC-01…TC-15).

### hồ sơ — tái tạo Master Matrix và đồng bộ sổ sách (PR sau #226)
- `url-inventory.csv`, `MASTER_SEO_MATRIX.csv`, `Master-SEO-Matrix.xlsx` và các bảng phụ sinh lại trên bản build của `main` `1c1c0b38` (8.527 hàng; 1.408 trang chuyển hướng).
- `build-master-xlsx.py`: sheet "GSC PERFORMANCE" và bảng điều khiển đọc `gsc/gsc-snapshot.json` (trước đây in N/A).
- `build-seo-master-matrix.py`: nhãn URL cũ theo trạng thái registry (`OLD_URL_STUB_STILL_IN_GOOGLE` khi trang chuyển hướng đang sống); evidence đối chiếu cả
  `content_sha256` lẫn `matrix_row_sha256` như `validate.py` (5 ID lệch); hàng `content-fix-blocked.csv` có lý do evidence lệch mà nay đã nguyên vẹn
  không còn bị xếp BLOCKED (BLOCKED 87 → 22, thêm 74 bài `CONTENT_FIX_UNBLOCKED`).
- `_data/seo-leads.yml` giữ nguyên; lệch so với `build-leads.py` ở 3 hub được ghi ở `total-cleanup-2026-11-29/leads-drift.md` (ISS-17).
- Deploy: không áp dụng (không đổi tệp nào Jekyll xuất bản).

### 1c1c0b38 — PR #226: sửa gốc 7 bài pháp lý, lành evidence BLG-00872
- `revise-published.py`: BLG-00614, 00615, 00621, 01480, 01548, 00870 (lô thường) và BLG-00639, BLG-00872 (`--domain-drift`). Sao lưu `reports/qa-audit/revise/revise-20261129-legal-*.json`.
- Nội dung sửa theo Luật 36/2024/QH15: A1, A, B1 từ đủ 18 tuổi; B1 gồm xe của hạng A1; A1/A/B1 không thời hạn; xe gắn máy không lớn hơn 50 cm³ hoặc 4 kW không cần giấy phép, người lái đủ 16 tuổi; A1 đến 125 cm³.
- `_data/legal-notices.json`: gỡ mục ở bài đã sửa gốc; gắn `CLASS_B1_TERM` cho BLG-01561, BLG-01687, BLG-01427.
- Lưu ý: phần thân thông điệp commit trên `main` ghi nhầm "BLG-00615, 01548, 01561, 01687"; nhóm bài sửa đúng là BLG-00615, 00621, 01480, 01548 (01561 và 01687 chỉ được gắn lớp đính chính).
- QA: Quality gate run 46246134653 xanh cả 2 job trên `c50c65f73`.
- Đã deploy: Pages run 46248509393 (#5882); production 29/11 09:45 UTC có thân bài của 5/5 bài kiểm trùng bản build cuối.

### 487b21f1 — PR #225: gộp đợt 5, re-attest 294 evidence, a11y, khóa quyết định slug, công cụ phục hồi
- Gộp toàn bộ PR #212 (B01, L1, 404, snapshot GSC, MASTER_SEO_MATRIX).
- `reattest-legacy-qa.py`: lô R18 (291 ID) và R19 (3 ID); `validate.py --scope full` 596 → 11 lỗi (→ 7 sau #226).
- `retire-slug-stubs.py apply` bị khóa bằng `data/factory/slug-stub-policy.json`; `sync-matrix-urls.py` lô s02; `links-apply` lô p48 (ratchet 4 → 1).
- Viền focus bàn phím, focus menu mobile, menu thả xuống trên cảm ứng, 4 lỗi axe-core; `factory-extract-rows.yml` theo `max_slots`; `repair-agent.py` không ghi đè lock đang sống.
- QA: Quality gate run 46243836439 (PR) và 46246051549 (push) xanh; 46/46 suite CI.
- Đã deploy: Pages run 46246051137 (#5881); kiểm production 29/11 09:16 UTC.

### xác minh production sau cả hai PR
- `factory-liveness.yml` (chỉ đọc, `live_audit=true`, `stub_check=all`) run 46249429339 trên `1c1c0b38`: 7.118/7.118 URL sitemap HTTP 200; 0 liên kết nội bộ hỏng trên 7.120 đích;
  0 lỗi canonical, 0 soft-404, 0 noindex trong sitemap, 0 trang chuyển hướng trong sitemap; 78 tài nguyên, 0 lỗi; 1.408/1.408 trang chuyển hướng đạt (HTTP 200 + meta refresh + canonical, không phải 301).

## 2026-11-18

### 068599c5 — B01: sửa nội dung 18 bài vị trí Google 5–20
- 92/115 edit qua phản biện độc lập (nguồn chính thức), áp dụng bằng `revise-published.py` (backup `reports/qa-audit/revise/revise-20261118-seo-b01.json`).
- Ví dụ: vị trí Công viên Thống Nhất, đường Võ Nguyên Giáp ở cầu Nhật Tân, giới hạn chở hàng xe máy (khoản 5 Điều 33 Luật 36/2024), mã biển QCVN 41:2024, bỏ cấp quận/huyện đã bãi bỏ.
- QA: verify 18/18; chấm lại 100/100 trước/sau; check-regressions 10/10; check-built-links, check-slug-redirects, check-site-urls PASS; 5 bộ test OK.
- BLG-00614, BLG-00870: bản vá đã phản biện lưu ở `autopilot/prepared-patches/`, chờ chủ duyệt reattest.
- Deploy: CHƯA (nhánh chưa vào main).

### b689bb61 — L1: 76 liên kết nội bộ cho 30 bài legacy
- 90 đề xuất → 76 giữ sau phản biện; `check-link-patch.py` PASS (mỗi đoạn ≤ 1 liên kết, đích tồn tại, không URL RETIRED).
- QA: 76 dòng đổi chỉ khác cú pháp liên kết; check-regressions 10/10; check-built-links PASS.
- Deploy: CHƯA.

### 99cd5a01 — đính chính pháp lý BLG-00614 (hạng B1, thời hạn GPLX A1/A/B1), đối chiếu VBHN 55/VBHN-VPQH.

## 2026-11-17

### ae13e058 — ux(404): gợi ý tìm bài cho người vào URL cũ đã gỡ
- `404.html`: hiện liên kết `/tim-kiem/?q=<các từ trong đường dẫn>` khi đoạn cuối URL có ≥ 2 từ. Trang vẫn trả HTTP 404, không bảng ánh xạ, không tự chuyển trang.
- Đo: mô phỏng bằng chính `assets/js/site-search.js` trên chỉ mục build → bài đúng đứng đầu ở 1.223/1.408 URL cũ (86,9%), top 3 ở 1.304 (92,6%).
- QA: build cục bộ chỉ đổi `/404.html`; `check-regressions.py` 10/10 PASS; `check-built-links.py` PASS.
- Deploy: CHƯA (nằm trên nhánh `claude/seo-autopilot-7000-articles-a4kjcy`).

### a5e5c241 — kiểm kê 7.121 URL + dữ liệu Search Console + MASTER_SEO_MATRIX
- Công cụ mới: `scripts/seo/import-gsc-snapshot.py`, `scripts/seo/build-seo-master-matrix.py` (chỉ đọc nguồn, đầu ra xác định).
- Dữ liệu: `gsc/*.csv` (08/10–15/11/2026), `MASTER_SEO_MATRIX.csv` (7.121 hàng), `autopilot/index-inspection.csv` (90 URL), `SEO_ISSUES.csv` (13 vấn đề).
- Không đổi bài, template, URL, title/meta. QA: `validate.py --scope chunk` PASS; 4 bộ test liên quan OK; chạy lại cho byte giống nhau.
- Deploy: không áp dụng (thư mục `reports/` không được Jekyll xuất bản).
