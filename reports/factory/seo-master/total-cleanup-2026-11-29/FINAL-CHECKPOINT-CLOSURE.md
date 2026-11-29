# FINAL CHECKPOINT CLOSURE — báo cáo nghiệm thu cuối, blog.thuexemaynguyentu.com

Chỉ thị: BLOG — FINAL CHECKPOINT CLOSURE (chủ website, 29/11/2026). Tiếp nối `TOTAL-CLEANUP-FINAL-REPORT.md` (khi đó: PARTIAL COMPLETE).
`main` trước đợt chốt: `3489a5a7`. `main` đang chạy trên production: `e628bd2b` (commit refill của bot, chứa toàn bộ nội dung của `18617b10` = PR #228).

**Trạng thái: COMPLETE.**
Cả 7 hạng mục đã đóng: 5 đạt QA, 1 đóng bằng ngoại lệ đã được chấp thuận (mục 4), 1 ghi BLOCKED_EXTERNAL đúng theo chỉ thị (mục 2).
Không sửa trang chủ, không đổi permalink, không audit lại toàn site, không lặp lại việc đã PASS.

## 1. Kết quả theo hạng mục

| # | Hạng mục | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | 5 bài lệch hash | ĐẠT: viết lại có kiểm soát, 5/5 bài 100/100 PASS, `validate.py --scope full` 0 lỗi | `reports/qa-audit/revise/revise-20261129-owner-rewrite.json`; `data/qa/BLG-*.json` |
| 2 | Google Search Console | BLOCKED_EXTERNAL: không connector nào đọc được property blog | mục 3; `SEO_ISSUES.csv` ISS-19 |
| 3 | Hàng đợi 92/100 | ĐẠT: thêm 10 chủ đề thông tin, PLANNED 92 → 102 | `data/factory/refill-batches/refill-2026-11-29-INFO.json`; run `46276948041` |
| 4 | Hai URL chưa di trú | NGOẠI LỆ ĐÃ DUYỆT: giữ nguyên URL | `docs/SLUG-URL-POLICY.md` |
| 5 | Firefox, WebKit, quét secret | ĐẠT: 133/133 trên mỗi engine; 0 secret trong toàn bộ lịch sử | `qa/cross-browser-secret-scan.json` |
| 6 | Run 46267859740 | ĐẠT: cả hai job success trên `main` `3489a5a7` | Actions run 46267859740 |
| 7 | Master Matrix, evidence, checkpoint, báo cáo | ĐẠT: sinh lại trên bản build của `main` `18617b10` | `MASTER_SEO_MATRIX.csv`, `SEO_CHECKPOINT.json` |

## 2. Mục 1 — 5 bài evidence lệch hash

Đường xử lý: `revise-published.py --owner-rewrite`, chế độ mới chỉ chạy cho ID nằm trong danh sách đóng
`data/factory/owner-rewrite-approved.json` và chỉ khi evidence không còn nguyên vẹn. Công cụ từ chối nếu bài mất một liên kết hoặc một heading đã có,
hoặc nếu front matter đổi gì khác ngoài `description`. Evidence mới ghi cả điểm chấm trước khi viết lại.

| ID | URL (không đổi) | QA trước (quality / seo) | QA sau |
|---|---|---|---|
| BLG-00484 | `/thue-xe/2026/09/27/bang-gia-thue-xe-may-tai-ha-noi-theo-loai-xe/` | 55 / 65 REPAIR | 100 / 100 PASS |
| BLG-00485 | `/thue-xe/2026/09/27/nhung-yeu-to-lam-gia-thue-xe-may-thay-oi/` | 55 / 65 REPAIR | 100 / 100 PASS |
| BLG-00493 | `/thue-xe/2026/09/27/cach-so-sanh-bao-gia-thue-xe-giua-cac-cua-hang/` | 55 / 65 REPAIR | 100 / 100 PASS |
| BLG-01478 | `/xe-may/2026/10/07/honda-click-thue-cho-hai-nguoi-co-em-khong/` | 80 / 100 REPAIR | 100 / 100 PASS |
| BLG-01479 | `/xe-may/2026/10/07/xe-thue-co-tieng-keu-khi-phanh-nen-bao-chu-xe-khong/` | 75 / 100 PASS | 100 / 100 PASS |

- Giữ nguyên: title, permalink, canonical, search intent, mọi liên kết nội bộ và heading đã có.
- Đã sửa: giá thuê và tiền cọc theo `_data/pricing.yml` (bảng giá đã duyệt), câu mở đầu chứa truy vấn chính, thêm một mục có liên kết nội bộ cho 3 bài
  chưa có liên kết đếm được. Lớp đính chính giá `_data/price-notices.json` giảm 13 → 9 vì 4 bài đã được sửa gốc.
- Kiểm tra: `revise-published.py verify` sạch; `validate.py --scope full` từ 7 lỗi xuống 0; `run-tests.py --suites ci` 46/46 PASS;
  `test_soak_recovery` PASS (trước đó đỏ vì đúng 5 ID này).

## 3. Mục 2 — Google Search Console: BLOCKED_EXTERNAL

Kiểm ngày 29/11/2026 với mọi connector sẵn có; Console GSC và OpenRush được kiểm lại lần hai sau khi mở PR #228. Không tạo project, không phát sinh chi phí.

| Connector | Kết quả | Kết luận |
|---|---|---|
| Console GSC | 4 property đang bật: `hanoi-ride-hub.base44.app`, `hanoi.thuexemaynguyentu.com`, `rentbikehanoi.com`, `thuexemaynguyentu.com` | Không có property blog |
| OpenRush | Chưa kết nối nguồn nào | Không dùng được |
| OpenSEO | Chưa liên kết tài khoản Google | Không dùng được |
| Windsor (`searchconsole`) | Chỉ có `https://thuexemaynguyentu.com/` | Không có property blog |
| zaDojo | Thấy `https://blog.thuexemaynguyentu.com/` (siteOwner) nhưng phải tạo project mới | Không tạo: chỉ thị cấm tạo project zaDojo mới |

Hệ quả: số liệu Search Console trong Master Matrix vẫn là snapshot 08/10–15/11/2026; không tạo số liệu mới.
Cách gỡ: chủ bật property `https://blog.thuexemaynguyentu.com/` trong connector Console GSC (không tốn phí), sau đó chạy `import-gsc-snapshot.py` và sinh lại matrix.

## 4. Mục 3 — hàng đợi 92 → 102

Nguồn: truy vấn trong snapshot Search Console đã lưu mà trang đang xếp hạng không phải bài riêng cho truy vấn đó (8 chủ đề), cộng 2 chủ đề thuộc chuỗi bài
theo dòng xe còn thiếu. Tất cả là chủ đề thông tin, ngoài vùng thương mại đã bão hòa.

| ID | Tiêu đề | Từ khóa chính | Căn cứ (Search Console 08/10–15/11) |
|---|---|---|---|
| BLG-06415 | Các nút điều khiển trên tay lái xe máy điện: công tắc đèn, xi nhan, còi, nút P và nút chọn chế độ lái nằm ở đâu | `các nút điều khiển trên xe máy điện` | 1 truy vấn, 45 lượt hiển thị, vị trí TB 25,8 |
| BLG-06416 | Xe máy điện bị bó bánh sau, dắt nặng hoặc chạy ì: phân biệt phanh bó, vòng bi và động cơ trong bánh trước khi đi tiếp | `xe máy điện bị bó bánh sau` | 1 truy vấn, 39 lượt hiển thị, vị trí TB 34,5 |
| BLG-06419 | Số khung, số máy xe Yamaha Sirius nằm ở đâu: tìm đúng chỗ để đối chiếu với giấy đăng ký khi nhận xe hoặc mua xe cũ | `số máy xe sirius nằm ở đâu` | 7 truy vấn, 55 lượt hiển thị, vị trí TB 9,7 |
| BLG-06423 | Xe máy điện chưa đăng ký, không biển số có được chạy ngoài đường không: nghĩa vụ đăng ký, cách xử lý và chỗ hay nhầm với xe đạp điện | `xe máy điện có phải đăng ký biển số không` | 20 truy vấn, 193 lượt hiển thị, vị trí TB 31,8 |
| BLG-06414 | Mua xe 50cc cần giấy tờ gì: giấy tờ người mua, chứng từ cửa hàng phải giao, hồ sơ đăng ký biển số và ai đứng tên khi con chưa đủ 18 tuổi | `mua xe 50cc cần giấy tờ gì` | 5 truy vấn, 106 lượt hiển thị, vị trí TB 27,3 |
| BLG-06422 | Bảo hiểm bắt buộc xe máy ghi tên ai khi xe mượn, xe chưa sang tên hoặc người mua bảo hiểm không phải chủ xe | `bảo hiểm xe máy ghi tên ai` | 1 truy vấn, 9 lượt hiển thị, vị trí TB 29,6 |
| BLG-06418 | Honda Click có hao xăng không: mức tiêu thụ nhà sản xuất công bố, cách tự đo qua hai lần đổ đầy và thói quen chạy phố đỡ tốn | `honda click có hao xăng không` | chuỗi bài hao xăng theo dòng xe: Wave, Vision, Air Blade, Sirius đã có; Click chưa có |
| BLG-06421 | Xe 50cc chạy bao nhiêu km thì thay nhớt: mốc trong sổ hướng dẫn, vì sao máy nhỏ nên thay sớm và cách ghi lại từng lần thay | `xe 50cc chạy bao nhiêu km thì thay nhớt` | 1 truy vấn, 12 lượt hiển thị, vị trí TB 21,9 |
| BLG-06420 | Khóa cổ xe Yamaha Sirius đúng cách: thao tác với ổ khóa, thử tay lái để chắc cổ đã khóa và làm gì khi chìa không xoay được | `khóa cổ xe sirius` | chuỗi bài khóa cổ theo dòng xe: Wave, Vision, Air Blade đã có; Sirius chưa có (truy vấn "cách khóa cổ xe wave": 3 truy vấn, 56 lượt hiển thị, vị trí TB 8,9) |
| BLG-06417 | Kiểm tra nhớt máy Honda Vision: que thăm nằm ở đâu, dựng xe thế nào và đọc mức nhớt giữa hai vạch trước chuyến đi xa | `kiểm tra nhớt honda vision` | chuỗi bài kiểm tra nhớt: Wave đã có; Vision chưa có (truy vấn "cách kiểm tra nhớt xe máy": 1 truy vấn, 29 lượt hiển thị, vị trí TB 20,3, đang rơi vào bài Wave) |

- Trùng lặp: gate G1–G9 PASS 10/10 (`stage-refill-batch.py`). Vì gate chỉ bắt trùng từ vựng, từng chủ đề đã được đối chiếu ngữ nghĩa với 6.320 bài:
  trường `intent` của mỗi chủ đề nêu tên các bài gần nhất và điểm khác.
- Đã loại vì đã có bài cùng intent: quãng đường và tốc độ xe 50cc, các hạng bằng lái, chi phí thi A1, lề đường và hè phố, ký hiệu biển số,
  xe để ngoài mưa, chiều cao yên Vision, tay phanh trước/sau của Vision (bài hiện có đang ở vị trí 5–9), hạng A lái được xe gì.
- Materialize: workflow `factory-refill.yml` run `46276948041`, commit `e628bd2b`; `data/state/checkpoint.json` ghi PLANNED 102.

## 5. Mục 4 — hai URL baseline chưa di trú: ngoại lệ đã duyệt

| ID | URL giữ nguyên | Lý do |
|---|---|---|
| BLG-00485 | `/thue-xe/2026/09/27/nhung-yeu-to-lam-gia-thue-xe-may-thay-oi/` | Di trú đ→d bắt buộc đổi permalink, trái điều kiện "bảo toàn permalink" |
| BLG-00576 | `/xe-may/2026/09/27/thue-xe-may-ien-o-ha-noi-can-biet-gi/` | Như trên; slug đúng trùng slug bài BLG-00045; URL đang có hiển thị trên Google (1 lượt, vị trí 8) |

Không có cách di trú nào giữ được permalink, nên theo chỉ thị hai URL được giữ nguyên và ghi ngoại lệ vào `docs/SLUG-URL-POLICY.md`.
Canonical, sitemap và liên kết nội bộ của hai bài không đổi; `validate.py` mục `slug_policy` vẫn PASS.

## 6. Mục 5 — kiểm thử bổ sung (chạy cục bộ, không dùng GitHub Actions)

| Kiểm thử | Công cụ | Kết quả |
|---|---|---|
| Functional QA Firefox 155 | `scripts/qa/functional_qa.cjs --engine firefox`, 390 / 820 / 1440 px | 133/133 PASS |
| Functional QA WebKit 26.6 | `scripts/qa/functional_qa.cjs --engine webkit` | 133/133 PASS |
| Quét secret toàn lịch sử | gitleaks 8.21.2, `--log-opts="--all"` | 5841 commit đã quét, 0 phát hiện |

- WebKit: lần chạy đầu ra 131/133 khi máy đang chạy song song bộ unit test; hai kiểm "focus vào menu di động" đọc focus sau đúng 600 ms.
  Tái hiện riêng cho thấy focus vào nút Đóng trong khoảng 300 ms; chạy lại khi máy rảnh đạt 133/133. Không sửa mã site.
- Phạm vi quét secret: 242 ref, 6558 commit không-merge; gitleaks đọc 5841 commit có thêm dòng; số này xấp xỉ 5838 commit không-merge có thêm dòng (commit chỉ xoá, đổi tên hoặc không có patch thì không có dòng để quét).
- Giới hạn: đây là engine Firefox và WebKit của Playwright trên Linux, không phải Safari trên thiết bị iOS thật.

## 7. Mục 6 — run 46267859740

Quality gate trên `main` `3489a5a7` (commit gộp PR #227): job "Quality gate (content FAST / engine FULL)" và job
"Engine unit + concurrency tests (offline)" đều `success`, kết thúc 13:52:54 UTC ngày 29/11/2026.

## 8. Merge, deploy và xác minh production

| Bước | Kết quả |
|---|---|
| PR | [thuexemayhanoi/blog#228](https://github.com/thuexemayhanoi/blog/pull/228), gộp vào `main` thành `18617b1099e585c9645519530b4f29dbf05fbaa7` |
| Quality gate | PR #228: run 46274227155 (Quality gate + Engine tests) success trên head 01f7d170; push main: run 46276948063 success trên 18617b10 |
| Pages deploy | run 46277001056 (#5885) SUCCESS 15:18:36 UTC cho e628bd2b (chứa toàn bộ nội dung của 18617b10; run #5884 của 18617b10 bị lượt deploy sau thay thế, cancelled) |
| Refill | run `46276948041`, commit `e628bd2bfcf24c48f8ab719983f8bd5d914657e2` |

Kiểm trên production (29/11/2026 17:07 UTC, tải trực tiếp không qua cache, so với bản build cục bộ của cùng commit):

| URL | HTTP | So với bản build (title, canonical, H1, giá, liên kết) |
|---|---|---|
| `/xe-may/2026/10/07/honda-click-thue-cho-hai-nguoi-co-em-khong/` | 200 | PASS (canonical tự trỏ, 1 H1, title, thân bài, liên kết trong main, khối liên quan đều khớp) |
| `/xe-may/2026/10/07/xe-thue-co-tieng-keu-khi-phanh-nen-bao-chu-xe-khong/` | 200 | PASS (canonical tự trỏ, 1 H1, title, thân bài, liên kết trong main, khối liên quan đều khớp) |
| `/thue-xe/2026/09/27/nhung-yeu-to-lam-gia-thue-xe-may-thay-oi/` | 200 | PASS (canonical tự trỏ, 1 H1, title, thân bài, liên kết trong main, khối liên quan đều khớp) |
| `/thue-xe/2026/09/27/bang-gia-thue-xe-may-tai-ha-noi-theo-loai-xe/` | 200 | PASS (canonical tự trỏ, 1 H1, title, thân bài, liên kết trong main, khối liên quan đều khớp) |
| `/thue-xe/2026/09/27/cach-so-sanh-bao-gia-thue-xe-giua-cac-cua-hang/` | 200 | PASS (canonical tự trỏ, 1 H1, title, thân bài, liên kết trong main, khối liên quan đều khớp) |

Các bài liên quan, khối đính chính, JSON-LD và số liên kết trong `<main>` trùng bản build ở cả 5 URL.

## 9. Ngoại lệ đã được chấp thuận

1. BLG-00485 và BLG-00576 giữ nguyên URL, không di trú đ→d (mục 5; `SEO_ISSUES.csv` ISS-21).
2. URL cũ của 1.408 bài đã di trú là trang HTTP 200 + meta refresh 0 giây + canonical, không phải HTTP 301: GitHub Pages không phát được 301
   (quyết định chủ 21/11/2026, không đổi trong đợt này).

## 10. Mục còn bị chặn

| Mục | Trạng thái | Cần gì |
|---|---|---|
| Snapshot Search Console mới (ISS-19) | BLOCKED_EXTERNAL | Chủ bật property blog trong connector Console GSC |
| Core Web Vitals theo từng URL | Phụ thuộc ISS-19 | Như trên; trang chủ đã đo 29/11: Lighthouse 100/100, LCP thực địa 1,3 s desktop / 1,91 s mobile, CLS 0 |

Việc mở ngoài phạm vi 7 mục của đợt chốt, không chặn trạng thái COMPLETE và vẫn nằm trong `SEO_ISSUES.csv`: ISS-16 (giám sát Pages theo kịp `main`),
ISS-17 (3 hub lệch `build-leads.py`), ISS-18 (xóa nhánh hết vai trò), ISS-07 (tiêu đề dài), ISS-11 (ảnh minh họa), ISS-03/04/06/08/09/10 (tối ưu nội dung theo lô).

## 11. Hoàn tác

- 5 bài viết lại: `python3 scripts/factory/revise-published.py rollback --backup reports/qa-audit/revise/revise-20261129-owner-rewrite.json`
  (trả bài và evidence về đúng byte cũ), hoặc revert commit `18617b10`.
- 10 hàng PLANNED: chưa có bài nào được viết; hàng chưa nhận lease có thể để nguyên hoặc chuyển trạng thái bằng `factory-operator.py`, không sửa tay matrix.
- Chế độ `--owner-rewrite`: xóa ID khỏi `data/factory/owner-rewrite-approved.json` là công cụ từ chối ngay.
