# SEO MASTER — bộ dữ liệu và quy trình SEO toàn site

Tài liệu này mô tả bộ SEO Master (kiểm kê URL, ma trận từ khóa–intent, ánh xạ chủ đề, rủi ro cannibalization,
lỗi kỹ thuật, nhật ký sửa, checkpoint) nằm ở `reports/factory/seo-master/`. Đây là **bản chụp có ngày**, không phải nguồn
sự thật vận hành: số bài, trạng thái, QA vẫn đọc từ `data/content-matrix.csv`, `data/state/` và `data/qa/`
(xem `AGENTS.md`). Bộ SEO Master chỉ ĐỌC các nguồn đó, không ghi vào chúng.

## Quy tắc bất biến (chủ website duyệt)

- Trang chủ: giữ nguyên H1, SEO Title, Meta Description, mô tả hero đã duyệt ở commit `4f61156e`.
  Thứ tự từ khóa: (1) dịch vụ cho thuê xe máy 50cc–125cc tại Hà Nội, (2) thuê xe máy Hà Nội dùng tự nhiên.
- Không đổi URL, slug, permalink, canonical hàng loạt; không xóa bài; không noindex hàng loạt; không redirect về trang chủ.
- Không sửa dữ liệu kinh doanh (NAP, giá, cọc, chính sách): nguồn duy nhất `data/business-facts.json`, `_data/business.yml`, `_data/pricing.yml`.
- Không tạo hub/trang rỗng, doorway, nội dung AI trùng lặp. Không đụng workflow writer/QA/publisher.

## Nhãn bằng chứng

- **FACT** — đo được từ tệp, build cục bộ hoặc GitHub Actions (ghi rõ nguồn).
- **INFERRED** — suy luận có căn cứ (regex, heuristic, hành vi công cụ tìm kiếm).
- **UNKNOWN** — chưa có dữ liệu (ví dụ: chưa có Search Console cho `blog.thuexemaynguyentu.com`; môi trường chạy
  không truy cập được domain live nên xác minh live đi qua GitHub Actions/Pages API).

## Tệp trong `reports/factory/seo-master/`

| Tệp | Nội dung | Sinh bởi |
|---|---|---|
| `url-inventory.csv` | một hàng/URL: loại trang, intent, chủ đề, metadata, canonical, heading, JSON-LD, liên kết vào/ra, orphan risk; cuối hàng là 9 cột vai trò/hành động (xem dưới) | `build-inventory.py --site <_site>`, rồi `enrich-inventory.py` thêm 9 cột cuối |
| `technical-issues.csv` | mỗi lỗi: mã, ưu tiên, URL/tệp, bằng chứng, nguyên nhân, cách xử lý, trạng thái | cùng script |
| `inventory-summary.json` | số liệu tổng hợp của lần quét | cùng script |
| `keyword-intent-map.csv` | 12 nhóm từ khóa thương mại: URL chủ lực, bổ trợ, xung đột với website chính, ưu tiên | `scripts/seo/build-matrix.py` |
| `pillar-topic-mapping.csv` | 34 nhóm chủ đề → 7 pillar / hub con hiện có (không tạo hub mới) | cùng script |
| `cannibalization-risk.csv` | nhóm trùng khóa matrix + cặp tiêu đề gần trùng, URL chủ lực đề xuất | cùng script |
| `internal-link-recommendations.csv` | khoảng trống liên kết về URL chủ lực (từ đồ thị HTML đã render) | cùng script |
| `internal-link-candidates.csv` | tối đa 25 bài/nhóm khớp từ khóa nhưng chưa liên kết về URL chủ lực (danh sách bảo trì nhỏ, trạng thái OPEN) | cùng script |
| `cannibalization-plan.md` | kế hoạch đọc được cho chủ: nhóm trùng khóa, URL chủ lực đề xuất, cặp tiêu đề gần trùng (chưa thực hiện) | cùng script |
| `slug-d-migration-map.csv`, `slug-d-audit.md`, `slug-d-audit.json` | URL thiếu chữ đ: bản đồ OLD → NEW, va chạm, liên kết tới URL cũ, trạng thái BLOCKED (chưa đổi URL nào) | `scripts/seo/slug-d-audit.py` |
| `cannibalization-classification.csv` | 49 nhóm trùng khóa matrix: nhãn `SAME_INTENT_MONITOR` / `DISTINCT_ANGLE_KEEP` (INFERRED, đọc tiêu đề/mô tả/hub), URL chủ lực chọn theo intent kèm cơ sở chọn, hub từng bài, độ giống văn bản, việc đã làm và việc để sau | `scripts/seo/build-cannibalization-classification.py` đọc sổ `scripts/seo/cannibalization-leads.json` (tay, có lý do) + matrix |
| `content-fix-blocked.csv` | bài cần sửa nội dung nhưng chưa sửa được qua đường chính thức: lý do, quyết định của kế hoạch reattest, biện pháp tạm (lớp đính chính), điều kiện mở khóa | tay, đối chiếu kế hoạch `reattest-legacy-qa.py plan` |
| `content-fix-resolved.csv` | hàng đã rời `content-fix-blocked.csv` vì đã sửa xong hoặc rà lại thấy đúng hiện hành: giữ nguyên lý do cũ + `resolution` (`FIXED` / `VERIFIED_CURRENT`), lô/PR đã sửa, bằng chứng, ngày | tay, chỉ nhận hàng có lý do `EVIDENCE_NOT_INTACT` đã mở khóa |
| `legal-verification.json`, `legal-verification.csv` | 120 văn bản pháp luật được bài trích dẫn, đối chiếu với nguồn chính thức ngày 23/10/2026: hiệu lực, văn bản thay thế/sửa đổi, nguồn + câu trích ngắn, các khẳng định trong bài còn sai (`claim_issues`) và cách xử lý từng bài (`disposition`: sửa gốc / khối đính chính / chờ chủ duyệt) | tay, đối chiếu cổng chinhphu.vn / vanban.chinhphu.vn / congbao.chinhphu.vn / bocongan.gov.vn |
| `price-consistency.csv` | từng cụm giá tuần/tháng còn lệch `_data/pricing.yml` sau đợt 2, kèm `disposition` (`NOTICE_LAYER` / `REVIEWED_FALSE_POSITIVE`) | `scripts/seo/check-price-consistency.py` |
| `build-performance.md` | đo thời gian build Jekyll trước/sau và nguyên nhân | tay (có số đo) |
| `fix-log.csv`, `qa-results.md`, `deployment-verification.md` | nhật ký sửa, kết quả kiểm thử, xác minh deploy | tay, đối chiếu commit |
| `checkpoint.json` | trạng thái DONE / IN_PROGRESS / BLOCKED và điểm tiếp tục | tay |

Cấu hình duy nhất cho ma trận: `scripts/seo/seo-matrix-config.yml` (URL chủ lực, regex nhóm). Sửa ở đó rồi chạy lại.

## Công cụ và dữ liệu dùng chung (`scripts/seo/`)

| Tệp | Vai trò |
|---|---|
| `build-inventory.py` | kiểm kê + audit từ `_posts`, matrix, taxonomy và HTML đã render (đọc-only) |
| `build-matrix.py` | Keyword–Intent Map (12 nhóm), ánh xạ 34 nhóm, cannibalization, gợi ý liên kết |
| `enrich-inventory.py` | thêm vào `url-inventory.csv`: `seo_role`, `cannibalization_role`, `keyword_groups`, `secondary_keywords`, `needs_action`, `fix_priority`, `action_status`, `staleness_risk`, `stale_signals` |
| `slugs.py` | hàm slug dùng chung (slug đúng, slug cũ thiếu chữ đ, nhận diện khớp tuyệt đối); khóa bởi `TestSeoSlugForms` |
| `slug-d-audit.py` | audit slug thiếu chữ đ: bản đồ OLD → NEW, va chạm, liên kết nội bộ, ràng buộc phải đổi, lý do chặn (đọc-only) |
| `build-leads.py` | chọn bài chủ lực cho từng hub con → `_data/seo-leads.yml` (sinh tự động, không sửa tay) |
| `validate-hub-intros.py` | kiểm phần giới thiệu pillar/hub (không chữ số, không từ cấm, liên kết hợp lệ, không trùng) và ghi vào `.md` khi PASS |
| `seo-matrix-config.yml` | cấu hình duy nhất: URL chủ lực, regex nhóm từ khóa/chủ đề |
| `build-topic-links.py` | sinh `_data/seo-topic-links.json`: liên kết "Cùng chủ đề" hai chiều giữa các bài cùng `cannibalization_key` (khóa = URL thật; `--check` đối chiếu nguồn); `_includes/topic-siblings.html` đọc tệp này |
| `price_phrases.py`, `build-price-patches.py`, `check-price-consistency.py` | quét cụm giá tuần/tháng gắn một xe + một kỳ hạn, sinh danh sách sửa cho `revise-published.py`, báo cáo lệch so với `_data/pricing.yml` (đọc-only; câu có phép tính/so sánh không tự sửa) |
| `build-price-notices.py` | sinh `_data/price-notices.json`: bài PUBLISHED còn nêu giá tuần/tháng cũ mà chưa sửa được gốc (hiển thị bảng giá hiện hành, xem `docs/PRICE-NOTICES.md`) |
| `check-regressions.py` | kiểm tra hồi quy SEO trên `_site` đã build (10 bất biến: trang chủ đóng băng, canonical/H1, favicon, phân trang, hub không rỗng, khối bài chủ lực, breadcrumb, sitemap không noindex/404, `<lastmod>` sitemap == `dateModified`) |
| `frozen-homepage.json` | chuỗi H1/title/meta/hero/canonical trang chủ đã duyệt ở `4f61156e`; chỉ đổi khi chủ duyệt phiên bản mới |

Kiểm tra hồi quy sau mỗi build cục bộ: `python3 scripts/seo/check-regressions.py --site /tmp/site` (thoát 0 chỉ khi PASS).

`_data/seo-leads.yml` được `_layouts/topic.html` đọc để in khối "Bài nên đọc trước". Chạy lại `build-leads.py` (sau khi làm mới
`url-inventory.csv`) khi muốn cập nhật; script cho kết quả giống hệt nếu dữ liệu nguồn không đổi.

Báo cáo nằm dưới `reports/factory/` có chủ đích: đường dẫn này thuộc nhóm "content" của `scripts/factory/gate-scope.py`,
nên commit chỉ cập nhật báo cáo không kích hoạt build đầy đủ của Quality gate.

## Cột vai trò và hành động trong `url-inventory.csv`

Mỗi URL có đúng một `seo_role` và một `fix_priority`; URL không có lỗi đã biết mang `needs_action` rỗng, `fix_priority = P4`, `action_status = NONE`.

| Cột | Giá trị | Nhãn |
|---|---|---|
| `seo_role` | HOME, PILLAR, HUB, LISTING, PAGE, LEAD_POST (nằm trong `_data/seo-leads.yml`), CANNIBALIZATION_LEAD, SUPPORT_POST, TOPIC_POST | FACT |
| `cannibalization_role` | LEAD (URL chủ lực đề xuất của nhóm trùng khóa), SUPPORT (bài bổ trợ), NEAR_TITLE (tiêu đề gần trùng, Jaccard ≥ 0,7 trong cụm); ưu tiên LEAD > SUPPORT > NEAR_TITLE | FACT (tiêu đề) + INFERRED (intent) |
| `needs_action` | CANONICAL_OR_H1_BROKEN, NOT_IN_SITEMAP (P0); ORPHAN_NO_INBOUND (P1); H1_IN_BODY, CANNIBALIZATION_SUPPORT, SLUG_D_STRIPPED (P2); DESC_TOO_LONG, LOW_INBOUND, NEAR_TITLE_PAIR, FRESHNESS_REVIEW (P3); NOINDEX_INTENTIONAL (P4) | FACT, riêng FRESHNESS_REVIEW là INFERRED |
| `action_status` | OPEN; BLOCKED_URL_CONTRACT (đổi URL bị cấm); BLOCKED_EVIDENCE_SHA (sửa bài đã xuất bản làm lệch SHA bằng chứng QA); DEFERRED_OWNER_PLAN (chờ kế hoạch cannibalization); EXPECTED; NONE | FACT |
| `staleness_risk`, `stale_signals` | HIGH = nội dung có cả con số (tiền, %, km/h) lẫn từ ngữ pháp lý (nghị định, luật, mức phạt…); MEDIUM = có một trong ba tín hiệu AMOUNT/LEGAL/TIME; LOW = không có | INFERRED (regex trên nội dung bài, không kết luận sai/đúng) |

`SLUG_D_STRIPPED` là phép khớp tuyệt đối: slug URL thật bằng slug cũ (đ bị xóa) tính từ tiêu đề trong matrix và khác slug đúng. `FRESHNESS_REVIEW`
chỉ là gợi ý rà soát theo nguồn chính thức (`docs/SOURCE-RESEARCH.md`); không sửa số liệu kinh doanh/pháp lý ngoài `data/business-facts.json`.

## Chạy lại (cục bộ, không cần mạng ngoài)

```bash
# 1) build Jekyll ra thư mục ngoài repo (ví dụ /tmp/site)
TZ=UTC jekyll build --destination /tmp/site   # BẮT BUỘC TZ=UTC như GitHub Pages: bài legacy đăng 01:10 +0700 sẽ lệch ngày trong URL nếu build theo giờ máy (+07) → báo nhầm ~434 bài chưa render + ~123 link hỏng (TF1, 2026-11-21)
# 2) kiểm kê + audit (nguồn + HTML render)
python3 scripts/seo/build-inventory.py --site /tmp/site --graph-out /tmp/graph.json
# 3) ma trận từ khóa, ánh xạ 34 nhóm, cannibalization, gợi ý liên kết
python3 scripts/seo/build-matrix.py --graph /tmp/graph.json
# 4) thêm cột vai trò/hành động/ưu tiên vào url-inventory.csv (luôn chạy SAU hai bước trên, vì bước 2 ghi lại tệp)
python3 scripts/seo/enrich-inventory.py
```

## Giao thức tiếp tục sau gián đoạn

1. `git pull --ff-only origin main`, đối chiếu HEAD với `checkpoint.json` (`head_at_checkpoint`).
2. Đọc mục `items` trong checkpoint: chỉ làm tiếp hạng mục `IN_PROGRESS`/`OPEN`, không làm lại hạng mục `DONE`.
3. Trước khi push thay đổi engine (`_layouts`, `_includes`, `_data`, `scripts`): chạy `validate.py --scope chunk`,
   build cục bộ, `check-built-links.py`, và kiểm tra HTML khác biệt chỉ nằm ở khối dự kiến.
4. Không công bố hoàn thành khi Pages deploy chưa SUCCESS (đọc job `deploy` của run "pages build and deployment").

## Ghi chú vận hành quan trọng (FACT, 2026-10-22)

- Job `gate` của `quality-gate.yml` có `timeout-minutes: 20`; bước Jekyll build trên GitHub mất ~18 phút trước tối ưu
  template, nên mọi thay đổi engine có nguy cơ bị hủy. Xem `reports/factory/seo-master/build-performance.md`.
- Mỗi push của publisher kích hoạt một build Pages; các build bị hủy khi có push mới hơn. Giảm thời gian build
  là điều kiện để các lần deploy hoàn tất thay vì bị hủy hàng loạt.

## Sửa nội dung bài PUBLISHED, lớp đính chính và việc còn chặn (2026-10-23)

Ba đường, theo thứ tự ưu tiên; không đường nào sửa tay `_posts/`, `data/qa/` hay matrix:

1. **Bài legacy** (không có `data/qa/<ID>.json`: EXISTING/REVIEW): sửa trực tiếp trong PR (đã làm cho giá tuần/tháng, 4 meta quá dài, tham chiếu Thông tư 108/2026,
   văn bản hoàn cọc của chủ, phân biệt intent 5 cặp REVIEW).
2. **Bài factory có evidence nguyên vẹn**: `scripts/factory/revise-published.py` (`docs/REVISE-PUBLISHED.md`) — sửa nhẹ + chấm lại độc lập + evidence mới có provenance + sao lưu byte-exact; mỗi lô ≤ 50 bài là một PR riêng, Quality gate verify lại sao lưu.
   Đến hết đợt 3 (23/10/2026) đã áp dụng 10 lô cho 233 bài: 4 lô pháp lý (legal-01: 3 bài, legal-02: 10 bài, legal-03: 1 bài, legal-04: 3 bài ghi chính sách miễn/giảm lệ phí tạm thời), 5 lô giá tuần/tháng (213 bài, 464 cặp old→new) và 1 lô hoàn cọc (deposit-02: 3 bài);
   số liệu từng PR ở `reports/factory/seo-master/deployment-verification.md`. Nếu `plan` từ chối (vượt 20% thay đổi, tụt tiêu chí chấm như `word_count`), thu hẹp bản vá chứ không nới ngưỡng.
3. **Bài factory có evidence đã lệch hash do đổi domain**: chưa sửa được. Cần `reattest-legacy-qa.py apply` có chủ duyệt (AGENTS.md: writer không tự `apply`).
   Kế hoạch `plan` cho 81 bài lệch hash (2 bài trong đó, BLG-00872 và BLG-00874, chỉ bị gắn cờ nhầm vì 600.000/800.000 đ là mức phạt nên không cần sửa) cho thấy
   28 bài đủ điều kiện reattest ngay, 50 bài rớt QA hiện tại vì còn số tiền cũ nên `reattest` từ chối (`FRESH_QA_FAILED`) trong khi `revise` từ chối vì evidence
   không nguyên vẹn, 1 bài cần xem tay — cần chủ duyệt một đường gộp (reattest + sửa trong cùng giao dịch) hoặc duyệt reattest rồi sửa. Thêm 12 bài có title/luận điểm
   gắn giá cũ (title bất biến). Danh sách và điều kiện mở khóa: `content-fix-blocked.csv`.

Trong lúc chờ, hai **lớp đính chính hiển thị** (dữ liệu tách khỏi bài, không đổi byte bài, gỡ mục khi bài đã sửa gốc):
`_data/legal-notices.json` (pháp lý, nguồn văn bản chính thức; `docs/LEGAL-NOTICES.md`) và `_data/price-notices.json` (bảng giá hiện hành từ `_data/pricing.yml`; `docs/PRICE-NOTICES.md`).

Cannibalization: 49 nhóm / 107 bài đã có liên kết ngữ cảnh hai chiều (`_data/seo-topic-links.json`) và URL chủ lực chọn theo **intent** (sổ `scripts/seo/cannibalization-leads.json`, quy tắc Q/H/C/K,
không theo độ dài bài; 30 nhóm `SAME_INTENT_MONITOR`, 19 nhóm `DISTINCT_ANGLE_KEEP`, 16 nhóm đổi chủ lực so với "bài dài nhất"); gộp/xóa/redirect chưa làm (cần hạ tầng HTTP 301, dữ liệu Search Console và chủ duyệt;
độ giống văn bản thân bài giữa các bài trong cùng nhóm rất thấp — Jaccard 6-gram cao nhất 0,047 trên 70 cặp — nên đây là chồng lấn chủ đề/intent chứ không phải nội dung sao chép).
10 hàng legacy `REVIEW` (5 cặp) đã đọc từng bài: 1 cặp cùng head intent (BLG-00227/00228: chủ lực BLG-00228, bài kia đổi góc), 4 cặp intent hoặc đối tượng khác nhau (giữ nguyên, liên kết hai chiều). 82 cặp "tiêu đề gần trùng trong cụm" phần lớn là các thực thể khác nhau (bảo tàng, điểm đến) — không phải trùng intent.

Dữ liệu kinh doanh: hoàn cọc chỉ dùng văn bản chủ duyệt ("hoàn trả theo điều khoản hợp đồng sau khi bàn giao xe và hoàn thành các nghĩa vụ liên quan", cọc 2–5 triệu tùy từng loại xe); không viết "hoàn trả đầy đủ",
không gắn mức cọc với thời gian thuê, không cam kết hoàn "đủ/ngay tại chỗ" (`data/business-facts.json` cấm "cam kết hoàn tiền"); đợt 3 đồng bộ thêm 12 tệp (trang giá xe số, 8 bài legacy, 3 bài factory) và ghi 3 bài lệch hash còn khẳng định mạnh (BLG-00529, BLG-00533, BLG-01539) vào `content-fix-blocked.csv` chờ chủ duyệt reattest. Phí trễ 20.000đ/giờ (9 trang tĩnh + 14 bài legacy) không có trong `business-facts.json` và mâu thuẫn với FAQ website chính: chờ chủ xác nhận (`BLOCKED_OWNER_INPUT`), không tự đổi.

Chính sách miễn/giảm lệ phí có thời hạn: Thông tư 117/2026/TT-BTC (thực hiện Nghị quyết 66.22/2026/NQ-CP; hiệu lực 15/8/2026 đến hết 28/02/2027) đã được ghi, đúng điều kiện văn bản nêu,
vào BLG-05609 (đổi/cấp lại giấy phép lái xe), BLG-05175 (đăng ký, biển số) và BLG-05973 (lệ phí trước bạ). **Từ 01/3/2027 phải rà lại ba đoạn ghi chú** (chính sách hết hạn, trừ khi có văn bản kéo dài); sửa qua `revise-published.py`.

Quyết định ghi lại: JSON-LD LocalBusiness giữ nguyên trên mọi trang (`docs/SCHEMA-GEO.md` quy định rõ; đổi phạm vi không có bằng chứng cải thiện); 689 trang danh sách giữ nguyên (không noindex/xóa hàng loạt khi chưa có dữ liệu lập chỉ mục);
meta description 161–199 ký tự không phải lỗi (công cụ tìm kiếm có thể cắt hiển thị), chỉ 4 bài > 200 ký tự đã được rút gọn.

## Đợt 4 (31/10/2026) — audit A–Z có phản biện, Master SEO Matrix.xlsx, sửa template

Báo cáo: `reports/factory/seo-master/wave4-2026-10-31.md`; dữ liệu: `wave4-audit-findings.json` (82 phát hiện, verdict phản biện),
`wave4-changes.json` (W4-01…W4-15), `keyword-serp-2026-10-31.json` (volume + SERP thật), `Master-SEO-Matrix.xlsx` (23 sheet).

Công cụ mới (đọc-only với nguồn, đầu ra xác định, có `--check`):

| Tệp | Vai trò |
|---|---|
| `scripts/seo/build-master-xlsx.py` | sinh workbook 23 sheet từ dữ liệu SEO Master + matrix + `data/qa`; dashboard bằng công thức. Sau khi sinh phải tính lại bằng LibreOffice và kiểm 0 lỗi công thức |
| `scripts/seo/build-post-modified.py` | `_data/post-modified.json` (khóa `article_id`): ngày sửa nội dung thật từ sao lưu `revise-published.py` → `BlogPosting.dateModified` + dòng "Cập nhật" + `<lastmod>` trong `sitemap.xml` nguồn. **Chạy lại sau mỗi lô revise-published** |
| `scripts/seo/build-taxonomy-overrides.py` | `_data/taxonomy-overrides.yml`: bài PUBLISHED có `parent_id/child_id` front matter sai taxonomy → giá trị matrix, chỉ dùng cho breadcrumb |

Dữ liệu template mới: `_data/hub-related.yml` (khối "Chủ đề liên quan" ở hub), front matter `seo_title` (trang ngoài `_posts`), `image/image_alt/image_width/image_height`
(template đã hỗ trợ ảnh riêng cho og:image; hiện CHƯA trang nào bật — 11 trang xe/bảng giá chờ chủ xác nhận quyền dùng ảnh xe, phản biện IMG-03; mọi trang vẫn dùng logo).

Quy tắc mới rút ra từ đợt 4:
- `<title>` = `page.seo_title | default: page.title` + " | " + `business.brand`; không dùng lại hậu tố " - Thuê Xe Máy Hà Nội Nguyễn Tú" (head term của website chính).
- Không viết chuỗi thẻ Liquid (dấu ngoặc nhọn + %) trong comment của layout — Liquid 4 vẫn phân tích và build lỗi.
- Không ghi URL bài vào `_data/` mới (khóa theo `article_id`), để di trú slug không làm lệch dữ liệu.

## Đợt 5 (17/11/2026) — SEO Autopilot theo lô, có dữ liệu Search Console thật

Điểm vào duy nhất cho phiên mới: `reports/factory/seo-master/SEO_CHECKPOINT.json` (đọc trước), rồi `SEO_PROGRESS.md`,
`SEO_ISSUES.csv`, `autopilot/batch-log.csv`. Mục `checkpoint.json` (đợt 1–4) giữ làm lịch sử, không làm lại hạng mục DONE.

| Tệp | Nội dung | Sinh bởi |
|---|---|---|
| `gsc/*.csv`, `gsc/gsc-snapshot.json` | bản chụp Search Console có ngày (trang, truy vấn, trang×truy vấn, 7 ngày so tuần trước, theo ngày × nhóm URL di trú đ→d) | `scripts/seo/import-gsc-snapshot.py --raw-dir <JSON thô> --fetched-on YYYY-MM-DD` |
| `MASTER_SEO_MATRIX.csv` (+ `.xlsx`) | một hàng/URL, 32 cột của lệnh Autopilot + cột bổ sung (phân loại, evidence, số liệu URL cũ, truy vấn chính, truy vấn trùng bài khác, trạng thái index mẫu, lô) | `scripts/seo/build-seo-master-matrix.py --site <_site> [--xlsx]` |
| `autopilot/matrix-summary.json` | số đếm theo phân loại/ưu tiên/vấn đề | cùng script |
| `autopilot/index-inspection.csv` | mẫu URL Inspection (trạng thái index, lần thu thập cuối) | chép từ URL Inspection API, có ngày |
| `autopilot/batch-log.csv` | kết quả từng bài trong từng lô: verdict, quyết định `plan`, QA, commit | tay theo kết quả công cụ |
| `SEO_ISSUES.csv`, `SEO_PROGRESS.md`, `SEO_CHANGELOG.md`, `SEO_FINAL_REPORT.md` | vấn đề cấp site + cổng chủ, tiến độ, nhật ký, báo cáo | tay, đối chiếu dữ liệu |

Quy tắc của đợt 5:
- Số liệu GSC chỉ lấy từ connector; URL không có hàng trong kỳ ghi `NO_GSC_DATA` (không suy ra 0 click hay thứ hạng). Số liệu của URL cũ đ→d
  ghi ở cột `gsc_old_*`, không cộng lẫn vào URL mới.
- Phân loại (`classification`) là gợi ý có quy tắc ghi trong docstring của script; `KEEP` nghĩa là chưa có tín hiệu cần sửa, không phải “bài tốt”.
- Mỗi bài trong lô: đọc toàn bài → kiểm chứng nguồn chính thức → sửa tối thiểu (chỉ thân bài; title/description/heading/liên kết/URL giữ nguyên)
  → phản biện độc lập → `revise-published.py plan/apply/verify` → `build-post-modified.py` → build + `check-regressions.py`.
  Bài evidence lệch hash: chỉ chuẩn bị bản vá, trạng thái BLOCKED chờ chủ duyệt reattest.

## Đợt 6 (29/11/2026) — Total cleanup & production sync

Báo cáo và bằng chứng: `reports/factory/seo-master/total-cleanup-2026-11-29/` (`TOTAL-CLEANUP-FINAL-REPORT.md`, kiểm toán theo URL, QA trình duyệt,
8 báo cáo rà Issues/PR/nhánh). Bảng thay đổi: `fix-log.csv` (TC-01…TC-15); QA và checkpoint của đợt: `wave6-changes.json`.
Điểm vào cho phiên mới không đổi: `SEO_CHECKPOINT.json` → `SEO_PROGRESS.md` (mục 0) → `SEO_ISSUES.csv`.

Công cụ mới (chỉ đọc bản build, đầu ra xác định):

| Tệp | Vai trò |
|---|---|
| `scripts/qa/site_index.py` | chỉ mục JSONL của mọi tệp HTML trong bản build (title, meta, canonical, heading, liên kết theo vùng, ảnh, JSON-LD) |
| `scripts/qa/seo_audit.py` | kiểm toán SEO toàn site từ chỉ mục: lỗi theo URL và mức P0–P3, trạng thái index/sitemap/canonical, liên kết vào, độ sâu click |
| `scripts/qa/batch_qa.cjs`, `functional_qa.cjs`, `axe_scan.cjs` | QA Chromium: mọi trang ở 1440/820/390, kiểm chức năng, axe-core |

Quy tắc rút ra từ đợt 6:
- Xác minh production bằng workflow chỉ-đọc `factory-liveness.yml` (`live_audit=true`, `stub_check=all`): crawl sitemap, liên kết nội bộ, tài nguyên và toàn bộ
  trang chuyển hướng bằng HTTP thật trên runner GitHub. Container agent không gọi thẳng được production.
- Cổng chất lượng verify lại mọi backup reattest có trong PR, nên **PR reattest phải vào `main` trước PR revise của cùng ID**.
- `build-seo-master-matrix.py` đối chiếu evidence bằng đúng hai phép kiểm của `validate.py` (`content_sha256`, `matrix_row_sha256`); hàng
  `content-fix-blocked.csv` có lý do evidence lệch tự hết bị chặn khi evidence nguyên vẹn (phát hiện `CONTENT_FIX_UNBLOCKED`).
- Nhãn URL cũ theo registry: `OLD_URL_STUB_STILL_IN_GOOGLE` khi trang chuyển hướng đang sống, `OLD_URL_404_STILL_IN_GOOGLE` chỉ khi `RETIRED`.
- Không chạy `build-leads.py` trong chuỗi tái tạo khi chưa có quyết định cho ISS-17 (đầu ra hiện loại một bài "thuê xe máy" khỏi hub Hà Giang).
- Gate G1–G9 của refill chỉ bắt trùng từ vựng; chủ đề mới phải được đối chiếu ngữ nghĩa với bài cùng intent trước khi đưa vào batch.
