# Audit PR nháp #27, #26, #25 (SEO hub + pháp lý hạng bằng lái)

- Repo: `/home/user/blog` (thuexemayhanoi/blog), HEAD = origin/main = `2c1798039a7dea89bd976c2ab18887ce9a514543` (2026-11-27T20:57:22Z).
- Ngày audit: 2026-11-29. Bước này CHỈ ĐỌC: không sửa/tạo/xóa tệp trong repo, không commit/push, không ghi gì lên GitHub. `git status --short` cuối phiên: 0 dòng; `git stash list`: rỗng.
- Tệp phụ trợ của riêng audit này: `<scratchpad>/audit/prs-27-26-25/` (26 tệp: patch thử, manifest dry-plan, kết quả quét, merge-tree).
- Nguồn sự thật đã dùng: code + `data/state/*` + báo cáo sinh máy; số trong prose chỉ để đối chiếu.

## 1. Kết luận nhanh

| PR | Nhánh | Khuyến nghị | Lý do chính |
|---|---|---|---|
| #27 | `feature/p1-rental-procedure-hub-2026-10-14` | **CLOSE_SUPERSEDED** | Xung đột với main ở `thue-xe/thu-tuc.md`; main đã có phần giới thiệu hub mới (wave 4) + "Bài nên đọc trước" + "Chủ đề liên quan"; thân PR vi phạm hợp đồng `scripts/seo/validate-hub-intros.py` (795 từ, chữ số, từ cấm); một số câu đã lỗi thời so với `data/business-facts.json` (chủ xác nhận 21–22/11/2026). |
| #25 | `feature/p1-gia-thue-hub-pilot-2026-10-13` | **CLOSE_SUPERSEDED** | Cùng lý do: xung đột ở `thue-xe/gia-thue.md`; 701 từ, chữ số, từ cấm "giảm giá", "cam kết"; mọi liên kết PR muốn thêm đã có trên trang build của main. |
| #26 | `fix/p0-license-facts-2026-10-14` | **PORT_MANUALLY** (giữ Draft đến khi port xong, sau đó đóng) | Sự kiện pháp lý của PR ĐÚNG (đã đối chiếu bản hợp nhất 55/VBHN-VPQH), và câu sai VẪN còn trên main. Nhưng PR sửa tay `_posts/` của bài PUBLISHED (AGENTS.md cấm), không đi qua được `revise-published.py` (LINKS_CHANGED, CHANGE_TOO_LARGE), và nếu merge sẽ làm evidence BLG-00614 chuyển từ `DOMAIN_ONLY_PROVEN` sang `CONTENT_OR_MATRIX_CHANGE`. Đã có patch nhẹ thay thế, dry-plan `ELIGIBLE` 100/100. |

Không PR nào nên MERGE nguyên trạng.

## 2. Số liệu chung của 3 PR

| | #27 | #26 | #25 |
|---|---|---|---|
| Head | `458b536f` | `cff28867` | `190ad2eb` |
| Merge-base với main | `67107613` | `f3818a58` | `ea7c82f5` |
| Commit trên nhánh | 2 | 3 | 2 |
| Sau main (behind) / trước main (ahead) | 1865 / 2 | 1868 / 3 | 1877 / 2 |
| Tệp đổi (numstat ba chấm) | `thue-xe/thu-tuc.md` +51/−1; `reports/qa-audit/seo-pr-27-full-render-gate-2026-10-14.md` +24 | `_posts/2026-09-27-cac-hang-bang-lai-xe-may-tai-viet-nam.md` +8/−8; `reports/qa-audit/seo-pr-26-full-render-gate-2026-10-14.md` +24 | `thue-xe/gia-thue.md` +55/−1; `reports/qa-audit/seo-pr-25-full-render-gate-2026-10-14.md` +24 |
| Trạng thái | open, draft | open, draft | open, draft |
| Tạo / cập nhật | 2026-10-13T17:19Z / 17:29Z | 2026-10-13T17:16Z / 17:29Z | 2026-10-13T17:01Z / 17:29Z |
| Comment / review | 0 / 0 | 0 / 0 | 0 / 0 |
| Check run trên head | 2/2 success (run 38439116291) | 2/2 success (run 38439108006) | 2/2 success (run 38439103882) |
| Gộp thử vào main hiện tại | **XUNG ĐỘT** (`changed in both` ở `thue-xe/thu-tuc.md`) | gộp sạch về văn bản | **XUNG ĐỘT** (`changed in both` ở `thue-xe/gia-thue.md`) |

Lệnh: `git rev-list --count`, `git diff --numstat origin/main...origin/<nhánh>`, `git merge-tree <merge-base> origin/main origin/<nhánh>` (dạng 3 tham số, không ghi object). Kết quả merge-tree lưu ở `.../audit/prs-27-26-25/mergetree-*.txt`.

Lưu ý về check run: cả 3 đều xanh nhưng chạy ngày 2026-10-13 trên head cách main hiện tại hơn 1.860 commit, nên không chứng minh được gì cho main hôm nay (STALE). `mergeable_state` từ API là `unknown`.

Mỗi PR có commit thứ hai "test(qa): request existing read-only FULL Jekyll gate" chỉ để thêm một tệp `reports/qa-audit/seo-pr-NN-full-render-gate-2026-10-14.md`. Tệp này tự ghi là "PENDING FULL CI; evidence request, NOT a QA pass certificate" và chỉ dùng làm mồi kích `quality-gate.yml` (đường dẫn `reports/qa-audit/**` nằm trong `paths`, còn `thue-xe/**` thì không). Nếu merge, 3 tệp rác này vào `reports/qa-audit/`. Thân PR #27 ghi "Chỉ cập nhật `thue-xe/thu-tuc.md`" và PR #25 ghi "Chỉ `thue-xe/gia-thue.md`" là không còn đúng với diff (2 tệp).

## 3. PR #27 — Hub Thủ tục

### 3.1 PR đề xuất gì
Thay thân `thue-xe/thu-tuc.md` (một câu) bằng bài hướng dẫn 795 từ (PR ghi "khoảng 806 từ"): 5 mục "Bước 1…5", 4 câu FAQ dạng H3, 6 liên kết nội bộ. Front matter giữ nguyên so với base của PR.

### 3.2 Main hiện có gì
`thue-xe/thu-tuc.md` trên main (dòng 1–18) đã được viết lại ở `ba59ea279` (2026-10-22) và `4948afae6` (2026-10-31, wave 4):
- front matter thêm `seo_title`, `description` mới (dòng 4–5);
- thân 3 đoạn, 178 từ, 2 liên kết (`/thue-xe/khach-quoc-te/`, `/thue-xe/nhan-tra-xe/`).

Trang build baseline `site-baseline/thue-xe/thu-tuc/index.html`: 1 H1, canonical `https://blog.thuexemaynguyentu.com/thue-xe/thu-tuc/`, các H2 "Bài nên đọc trước", "Chủ đề liên quan", "Bài viết trong chủ đề", "Bạn cần thuê xe máy?". Khối "Bài nên đọc trước" (`_data/seo-leads.yml`, khóa `C-THUE-THU-TUC`) trỏ tới 5 bài, trong đó có "Thủ tục thuê xe máy ở Hà Nội: quy trình từng bước cho người lần đầu thuê" và "Thủ tục thuê xe máy cho người lần đầu đi thuê". Matrix: `C-THUE-THU-TUC` có 160 PUBLISHED + 17 EXISTING. Nội dung "quy trình từng bước" mà PR muốn đặt lên hub đã có ở bài chủ lực; đặt thêm 800 từ cùng intent lên hub chỉ tạo trùng intent giữa hub và bài chủ lực.

Liên kết PR muốn thêm, kiểm trên trang build của main: `/thue-xe/khach-quoc-te/`, `/thue-xe/nhan-tra-xe/`, `/thue-xe/dat-coc/`, `/lien-he/` đã có; `/thue-xe/gia-thue/` và `/thue-xe/su-co/` chưa có href nào trên trang này (không phải lỗi; có cần thêm hay không nên quyết bằng số liệu GSC, xem mục 8 — nếu thêm thì qua `_data/hub-related.yml` hoặc phần giới thiệu ≤ 190 từ, không phải bằng thân bài của PR).

### 3.3 Vì sao không merge/port
1. **Xung đột**: main và PR cùng thay dòng thân duy nhất (`mergetree-p1-rental-procedure-hub-2026-10-14.txt` dòng 28–94).
2. **Vi phạm hợp đồng hub intro** — chạy thử (không `--apply`): `python3 scripts/seo/validate-hub-intros.py .../prs-27-26-25/bodies-pr27.json`:
   ```
   - thue-xe/thu-tuc.md: có chữ số ngoài phạm vi cho phép: ['## Bước 1. Chuẩn ', '## Bước 2. Kiểm t', '## Bước 3. Thống ']
   - thue-xe/thu-tuc.md: chứa từ cấm 'hoàn tiền'
   - thue-xe/thu-tuc.md: chứa từ cấm 'miễn phí'
   - thue-xe/thu-tuc.md: 795 từ, ngoài khoảng 80-190
   - thue-xe/thu-tuc.md: không nhắc tên hub 'Thủ tục thuê xe'
   ```
3. **Lỗi thời so với số liệu chủ đã xác nhận** (`data/business-facts.json`, mục `delivery`, `rental_policies`, xác nhận 2026-11-21/22): PR viết "Không nên mặc định có dịch vụ nhận xe ngoài giờ. Cần thống nhất trước khung giờ…" trong khi chính sách đã chốt là "Không giao xe máy ngoài giờ hoạt động"; PR viết né về giấy tờ gốc trong khi đã chốt "Cửa hàng không giữ giấy tờ tùy thân gốc của khách". Main đã nêu đúng hai điểm này ở `thue-xe/nhan-tra-xe.md` (dòng 18, 20).
4. Câu pháp lý trong PR ("xe gắn máy có ngoại lệ về giấy phép nhưng vẫn phải đủ tuổi") đúng luật, không có gì cần cứu.

Nếu chủ site vẫn muốn một bài "quy trình 5 bước" thì đường đúng là bài factory qua `writer-session.py` (lease → draft → `check` → `push`), không phải thân hub; và cần kiểm cannibalization với 2 bài chủ lực nêu trên trước.

## 4. PR #25 — Hub Giá thuê

### 4.1 PR đề xuất gì
Thay thân `thue-xe/gia-thue.md` bằng bài 701 từ: 3 H2 + 1 H2 FAQ (4 H3), danh sách đánh số, 12 liên kết nội bộ. Không nêu con số giá/cọc.

### 4.2 Main hiện có gì
`thue-xe/gia-thue.md` trên main (dòng 1–18): `seo_title` "Giá thuê xe máy: cách đọc báo giá và khoản phụ thu", thân 3 đoạn 181 từ, 4 liên kết (`/bang-gia/`, `/lien-he/`, `/thue-xe/dat-coc/`, `/thue-xe/thue-thang/`). Trang build: khối "Bài nên đọc trước" (5 bài giá), "Chủ đề liên quan" (`_data/hub-related.yml` dòng 4: `C-HD-GIA`, `C-THUE-NGAY`, `C-THUE-THANG` + liên kết giá `/bang-gia/`). Matrix: `C-THUE-GIA` có 107 PUBLISHED + 6 EXISTING.

12 đích liên kết của PR đều tồn tại trong `site-baseline`. Trên trang `/thue-xe/gia-thue/` build từ main đã có sẵn href tới `/bang-gia/` (5), 4 trang `/bang-gia-xe-*/` (mỗi trang 2), `/thue-xe/thue-ngay/`, `/thue-xe/thue-thang/`, `/thue-xe/dat-coc/`, `/thue-xe/thu-tuc/`, `/lien-he/` (10/12 đích của PR). Chưa có trên trang này: `/thue-xe/thue-tuan/`, `/thue-xe/nhan-tra-xe/` (không phải lỗi; có cần hay không nên quyết bằng số liệu GSC, xem mục 8).

### 4.3 Vì sao không merge/port
1. **Xung đột** ở dòng thân (`mergetree-p1-gia-thue-hub-pilot-2026-10-13.txt`).
2. **Vi phạm hợp đồng hub intro** (`bodies-pr25.json`):
   ```
   - thue-xe/gia-thue.md: có chữ số ngoài phạm vi cho phép: ['1. **Tổng', '2. **Tiền', '3. **Giao']
   - thue-xe/gia-thue.md: chứa từ cấm 'giảm giá'
   - thue-xe/gia-thue.md: chứa từ cấm 'cam kết'
   - thue-xe/gia-thue.md: 701 từ, ngoài khoảng 80-190
   ```
3. Phần giới thiệu trên main cụ thể hơn (cách đọc báo giá, phụ thu trả muộn, giới hạn kilomet) và các hub thuê theo kỳ hạn đã có bảng giá sinh từ `_data/pricing.yml` (`pricing_table: true` ở `thue-ngay.md`, `thue-tuan.md`, `thue-thang.md`). PR #25 là bản "pilot" trước khi kiến trúc này tồn tại.

## 5. PR #26 — Pháp lý hạng bằng lái (BLG-00614)

### 5.1 Luật hiện hành nói gì (đã đối chiếu trong phiên này)
Nguồn 1: toàn văn Luật 36/2024/QH15 trên Cổng TTĐT Chính phủ, `https://xaydungchinhsach.chinhphu.vn/toan-van-luat-trat-tu-an-toan-giao-thong-duong-bo-119240909105718285.htm`.
Nguồn 2: `https://vanban.chinhphu.vn/?docid=217295&pageid=27160` = "Văn bản hợp nhất số 55/VBHN-VPQH của Văn phòng Quốc hội: Luật Trật tự, an toàn giao thông đường bộ", ban hành 23-03-2026; tệp đính kèm `https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/55-vbhn-vpqh.pdf` (74 trang).

Trích từ bản hợp nhất (khớp nguyên văn bản gốc 2024; công cụ trích báo không thấy chú thích "sửa đổi, bổ sung" ở các điểm này — phần "không có chú thích" là kết quả trích tự động, độ tin cậy vừa):

| Điều khoản | Nguyên văn |
|---|---|
| Điều 56 khoản 1 | "Người lái xe tham gia giao thông đường bộ phải đủ tuổi, sức khỏe theo quy định của pháp luật; có giấy phép lái xe đang còn điểm, còn hiệu lực phù hợp với loại xe đang điều khiển do cơ quan có thẩm quyền cấp, trừ người lái xe gắn máy quy định tại khoản 4 Điều này." |
| Điều 56 khoản 4 | "Người lái xe gắn máy tham gia giao thông đường bộ phải hiểu biết quy tắc giao thông đường bộ, có kỹ năng điều khiển phương tiện; đủ điều kiện về độ tuổi, sức khỏe theo quy định tại điểm a khoản 1 và khoản 2 Điều 59 của Luật này." |
| Điều 57 khoản 1 điểm a | "Hạng A1 cấp cho người lái xe mô tô hai bánh có dung tích xi-lanh đến 125 cm3 hoặc có công suất động cơ điện đến 11 kW;" |
| Điều 57 khoản 1 điểm b | "Hạng A cấp cho người lái xe mô tô hai bánh có dung tích xi-lanh trên 125 cm3 hoặc có công suất động cơ điện trên 11 kW và các loại xe quy định cho giấy phép lái xe hạng A1;" |
| Điều 57 khoản 1 điểm c | "Hạng B1 cấp cho người lái xe mô tô ba bánh và các loại xe quy định cho giấy phép lái xe hạng A1;" |
| Điều 57 khoản 5 điểm a | "Giấy phép lái xe các hạng A1, A, B1 không thời hạn;" |
| Điều 59 khoản 1 điểm a, b | "Người đủ 16 tuổi trở lên được điều khiển xe gắn máy;" / "Người đủ 18 tuổi trở lên được cấp giấy phép lái xe hạng A1, A, B1, B, C1, …" |
| Điều 34 khoản 1 điểm g (bản gốc) | "Xe gắn máy là xe có hai hoặc ba bánh chạy bằng động cơ, … vận tốc thiết kế không lớn hơn 50 km/h; nếu động cơ dẫn động là động cơ nhiệt thì dung tích làm việc hoặc dung tích tương đương không lớn hơn 50 cm3; nếu … động cơ điện thì công suất của động cơ không lớn hơn 04 kW; …" |

Báo cáo máy của main `reports/factory/seo-master/legal-verification.json` (`verified_on: 2026-10-23`, mục "Luật 36/2024", `confidence: HIGH`) ghi cùng nội dung cho Điều 59.1, 57.1.a, 34.1.g và ghi luật đã được Luật 118/2025/QH15 sửa (hiệu lực 01/7/2026), hợp nhất tại 55/VBHN-VPQH.

### 5.2 Sự kiện trong PR #26 có đúng và có nguồn không
| Câu PR đưa vào | Căn cứ | Đánh giá |
|---|---|---|
| A1 cấp từ đủ 18 tuổi; 16 tuổi chỉ lái xe gắn máy | Điều 59.1.a, b | ĐÚNG |
| B1 = mô tô ba bánh **và** xe của hạng A1 | Điều 57.1.c | ĐÚNG |
| A1, A, B1 không thời hạn; vẫn phải còn hiệu lực, còn điểm | Điều 57.5.a, Điều 56.1 | ĐÚNG ("không có thời hạn sử dụng cố định" là diễn đạt lại của "không thời hạn") |
| Người lái xe gắn máy được miễn GPLX, phải đủ 16 tuổi | Điều 56.1, 56.4 | ĐÚNG |
| "Bằng A có lái được xe ba bánh không? Không…" (giữ nguyên) | Điều 57.1.b | ĐÚNG |
| Nguồn: 55/VBHN-VPQH ngày 23/03/2026, hợp nhất Luật 36/2024 + Luật 118/2025 (hiệu lực 01/07/2026) | khớp `legal-verification.json` và trang vanban.chinhphu.vn | ĐÚNG. PR dùng host `chinhphu.vn/?docid=217295…`; main dùng chuẩn `vanban.chinhphu.vn/?docid=217295…` (đã xác nhận host này trả đúng văn bản). |

Theo `docs/SOURCE-RESEARCH.md` lớp C (dòng 35–43): PR có nêu số văn bản, ngày hiệu lực, nguồn sơ cấp → đạt yêu cầu nguồn.

Thiếu sót của PR: dòng 21 của bài vẫn giữ "Thông tư 35/2024/TT-BGTVT … về cấp, quản lý giấy phép lái xe" như văn bản đang áp dụng. `legal-verification.csv` dòng 19 xếp Thông tư 35/2024 là `DA_BI_THAY_THE` (main đính chính bằng mã `TT_SAT_HACH`: Thông tư 108/2026/TT-BCA). PR mô tả "10 đoạn" nhưng diff là 8 dòng (+8/−8).

### 5.3 Main đang nói gì ở BLG-00614
`_posts/2026-09-27-cac-hang-bang-lai-xe-may-tai-viet-nam.md`, blob `1328f3a119820924f485751f5dbf03c11de5dd76` — đúng blob PR ghi là "tệp nguồn ban đầu", tức bài CHƯA được sửa. Matrix dòng 615: `BLG-00614,PUBLISHED`, `legal_risk=high`.

| Dòng | Câu trên main | Sai so với |
|---|---|---|
| 17 | "điều khiển xe mô tô, xe gắn máy trên đường bộ yêu cầu giấy phép lái xe đúng hạng" | Điều 56.1, 56.4 |
| 21 | "trong đó có Thông tư 35/2024/TT-BGTVT …" (như hiện hành) | đã bị thay thế |
| 25 | "Độ tuổi tối thiểu để được cấp bằng A1 là 16." | Điều 59.1.b |
| 33 | "… không bao gồm mô tô hai bánh, nên người chỉ có B1 không được điều khiển mô tô hai bánh." | Điều 57.1.c |
| 37 | "giấy phép lái xe máy có thời hạn theo quy định, đến hạn phải đổi đúng thủ tục." | Điều 57.5.a |
| 41 | "16 tuổi thi được bằng nào? Được thi hạng A1…" | Điều 59.1.b |
| 41 | "Bằng hết hạn có bị phạt không? … nên hãy đổi bằng trước thời hạn." | Điều 57.5.a |
| 45 | "Đi thuê xe mà chưa có bằng lái là không được phép điều khiển xe tham gia giao thông…" (quá rộng với xe gắn máy) | Điều 56.4 |
| 49 | "để bằng hết hạn mà vẫn lái"; "bằng lái còn hạn" | Điều 57.5.a |

Lớp đính chính hiện có: `_data/legal-notices.json` dòng 66–72 gắn cho BLG-00614 hai mã `A1_AGE` và `TT_SAT_HACH`. Trang build baseline (`site-baseline/an-toan-phap-ly/2026/09/27/cac-hang-bang-lai-xe-may-tai-viet-nam/index.html`) có khối "Lưu ý cập nhật pháp lý" với đúng 2 mục đó, và thân bài vẫn chứa nguyên các chuỗi "không bao gồm mô tô hai bánh", "có thời hạn theo quy định", "Được thi hạng A1", "yêu cầu giấy phép lái xe đúng hạng", "để bằng hết hạn". Không có schema FAQPage trên trang (chỉ BlogPosting, `dateModified` = ngày đăng).

→ Trên main: 2/5 nhóm lỗi của bài được đính chính hiển thị (tuổi A1, Thông tư 35/2024); 3 nhóm KHÔNG có đính chính nào (phạm vi B1, thời hạn bằng, xe gắn máy không cần GPLX). Các lỗi chưa đính chính đều lệch theo hướng "khắt khe hơn luật" nên rủi ro gây hại cho người đọc thấp hơn lỗi tuổi A1, nhưng vẫn là thông tin pháp lý sai trên bài `legal_risk=high`.

Hồ sơ theo dõi của main: `reports/factory/seo-master/content-fix-blocked.csv` dòng 30 ghi BLG-00614 `EVIDENCE_NOT_INTACT (lệch hash do đổi domain)`, `ELIGIBLE_PROPOSAL_AWAITING_OWNER_APPROVAL`, biện pháp tạm "Lưu ý pháp lý", mở khóa bằng "reattest-legacy-qa.py apply (chủ duyệt) rồi revise-published.py". `legal-verification.json` chỉ ghi lỗi `WRONG_AGE` cho bài này; lỗi B1, thời hạn, xe gắn máy chưa được ghi ở đâu ngoài PR #26 và báo cáo `reports/topical-authority/2026-10-13-p0-legal-accuracy.md` trên nhánh `origin/audit/topical-authority-2026-10-13` (không có trên main).

### 5.4 Câu sai cùng loại còn ở đâu trên main (quét `_posts`, `_drafts`, `_queue`, trang hub, `_data`, `_includes`, `en/`)
Script quét: `.../prs-27-26-25/scan.py`, kết quả `scan.json`. Đã đọc ngữ cảnh từng dòng; các bài từ 2026-10-15 trở đi nêu đúng luật (nhiều bài trích thẳng Điều 56/57/59).

| Nhóm | Bài (ID) | Tệp : dòng | Đính chính hiện có | Evidence tại HEAD |
|---|---|---|---|---|
| A1 từ 16 tuổi | BLG-00614 | `_posts/2026-09-27-cac-hang-bang-lai-xe-may-tai-viet-nam.md`:25, :41 | `A1_AGE` | DOMAIN_ONLY_PROVEN |
| | BLG-00615 | `_posts/2026-09-28-thi-bang-lai-a1-quy-trinh-hien-hanh.md`:18, :22 | `A1_AGE` | DOMAIN_ONLY_PROVEN |
| | BLG-00621 | `_posts/2026-09-28-bang-lai-a1-dieu-khien-xe-may-pham-vi-nao.md`:18, :54 | `A1_AGE` | CURRENT_HASHES_MATCH |
| | BLG-01480 | `_posts/2026-10-07-thi-bang-a1-bang-xe-may-thue-duoc-khong.md`:19 | `A1_AGE` | CURRENT_HASHES_MATCH |
| | BLG-01548 | `_posts/2026-10-07-xe-50cc-thue-co-can-giay-phep-lai-khong.md`:47 (mơ hồ: "thấp hơn so với trước") | `A1_AGE` | CURRENT_HASHES_MATCH |
| B1 không lái được mô tô hai bánh | BLG-00614 | …`cac-hang-bang-lai-xe-may-tai-viet-nam.md`:33 | **không** | DOMAIN_ONLY_PROVEN |
| | BLG-00621 | …`bang-lai-a1-dieu-khien-xe-may-pham-vi-nao.md`:36 | **không** | CURRENT_HASHES_MATCH |
| Bằng xe máy "có thời hạn / hết hạn" | BLG-00614 | …:37, :41, :49 (2 chỗ) | **không** | DOMAIN_ONLY_PROVEN |
| | BLG-01561 | `_posts/2026-10-07-giay-phep-lai-sap-het-han-co-thue-duoc-xe-may-khong.md` — cả bài (tiêu đề, :17, :25, :27, :31, :33, :43); không câu nào nêu A1/A không thời hạn | **không**; không có trong `legal-verification.json` | CURRENT_HASHES_MATCH |
| | BLG-01687 | `_posts/2026-10-09-doi-giay-phep-lai-xe-het-han-trong-luc-thue-xe-may.md` — cả bài (tiêu đề, :17, :21, :23, :55) | **không**; không có trong `legal-verification.json` | CURRENT_HASHES_MATCH |
| | BLG-01427 (nhẹ) | `_posts/2026-10-05-bang-a1-moi-cap-co-du-dieu-kien-thue-xe-may-khong.md`:17, :21, :45 ("bằng A1 … còn hạn") | **không** | CURRENT_HASHES_MATCH |
| Xe gắn máy cần GPLX | BLG-00614 | …:17, :45 | **không** (`A1_AGE` chỉ nói về tuổi) | DOMAIN_ONLY_PROVEN |
| | BLG-01548 | …`xe-50cc-thue-co-can-giay-phep-lai-khong.md`:21 ("đúng cỡ 50 cm³ thì người lái đã thuộc nhóm cần GPLX") | **không** (mã `MOPED_50_AGE` có trong catalog nhưng chỉ gắn BLG-00869) | CURRENT_HASHES_MATCH |

Đếm: 8 bài có ít nhất một câu sai thuộc 4 nhóm PR #26 xử lý (00614, 00615, 00621, 01480, 01548, 01561, 01687, 01427); 5 bài sai tuổi A1 (8 dòng, đủ 5/5 có đính chính); 2 bài sai phạm vi B1 (0/2 có đính chính); 4 bài sai/gây hiểu sai về thời hạn (0/4); 2 bài sai về xe gắn máy (0/2). PR #26 chỉ chạm 1 trong 8 bài.

Thông tư 35/2024 nêu như hiện hành: 9 bài (00614, 00615, 00616, 00618, 00619, 00620, 00621, 00622, 01480), cả 9 đã có mã `TT_SAT_HACH`.

Trang hub, `_data/`, `_includes/`, `bang-gia-xe-50cc.md`: không thấy câu sai thuộc 4 nhóm trên.

Cột "Evidence tại HEAD" lấy từ `python3 scripts/factory/audit-legacy-qa.py --baseline 1b55bd81` (chỉ đọc; `head_bound: true`; 5.837 PUBLISHED: 5.536 `CURRENT_HASHES_MATCH`, 296 `DOMAIN_ONLY_PROVEN`, 3 `UNPROVEN_HISTORY`, 2 `BASELINE_EVIDENCE_UNBOUND`). Kết quả: `.../prs-27-26-25/audit-legacy.json`.

### 5.5 Vì sao không được merge PR #26 nguyên trạng
1. **Sửa tay `_posts/` của bài PUBLISHED** — AGENTS.md: "Không sửa tay `_posts/` của bài PUBLISHED", quy tắc 8–9; đường GHI duy nhất là `scripts/factory/revise-published.py`.
2. **Phá khả năng chứng minh evidence**: phân loại bằng `audit-legacy-qa.classify` (chạy trong bộ nhớ, không ghi): byte main → `DOMAIN_ONLY_PROVEN`; byte PR #26 → `CONTENT_OR_MATRIX_CHANGE`. Sau khi merge, cả `reattest-legacy-qa.py` lẫn `revise-published.py --domain-drift` sẽ từ chối bài này (`NOT_DOMAIN_ONLY`), `data/qa/BLG-00614.json` (`content_sha256` `bf9f0b71…`) vĩnh viễn không khớp nội dung.
3. **Nội dung PR không qua được công cụ chuẩn** — `revise-published.py plan --allow-dirty --domain-drift` với patch dựng lại đúng diff của PR (chỉ ghi manifest ra scratchpad):
   - nguyên văn PR (`patches-pr26-A.json`, `-C.json`): `LINKS_CHANGED` ("tap lien ket/Liquid/URL trong than bai bi doi") vì PR bỏ `https://www.csgt.vn` và thêm 2 URL chinhphu.vn;
   - bỏ đoạn nguồn cuối bài (`patches-pr26-D.json`): `CHANGE_TOO_LARGE` ("doi 2706 ky tu > 20% do dai bai"); giới hạn là 1.191 ký tự (20% × 5.957).
4. **Chưa đủ**: còn nguyên câu Thông tư 35/2024 ở dòng 21; không xử lý 7 bài khác có cùng lỗi.
5. Check run xanh của PR (2026-10-13, chế độ FULL vì có tệp `reports/qa-audit/**`) cho thấy gate khi đó KHÔNG chặn việc sửa tay bài PUBLISHED này — evidence của bài vốn đã lệch hash từ đợt đổi domain 07/10 (`04d46bef1`), và `validate.py` ở scope chunk chỉ kiểm evidence của các ID trong chunk hiện tại (`scripts/factory/validate.py` dòng 400–403). Gate của main hôm nay có chặn hay không: chưa kiểm (NOT_VERIFIED). Không được coi check xanh là bằng chứng an toàn để merge.

### 5.6 Đường sửa đúng (đã chạy thử chỉ-đọc)
Patch nhẹ đề xuất: `.../prs-27-26-25/patches-blg00614-light.json` — 11 sửa, 1.024 ký tự đổi (giới hạn 1.191), không đổi liên kết/heading/front matter. Bản xem trước: `blg00614-light-candidate.md`. Nội dung sau sửa:
- dòng 17: "…điều khiển xe mô tô trên đường bộ yêu cầu giấy phép lái xe đúng hạng; riêng xe gắn máy không cần giấy phép nhưng người lái phải đủ 16 tuổi."
- dòng 25: "…cấp bằng A1 là 18."
- dòng 33: "…nhưng bao gồm cả các loại xe của hạng A1, nên người có B1 được điều khiển mô tô hai bánh thuộc phạm vi hạng A1."
- dòng 37: "Sau khi nhận bằng, giấy phép lái xe hạng A1, A và B1 không có thời hạn."
- dòng 41: "16 tuổi thi được bằng nào? Chưa, hạng A1, A và B1 đều cần đủ 18 tuổi; 16 tuổi chỉ được lái xe gắn máy. Bằng xe máy có hết hạn không? Hạng A1, A và B1 không có thời hạn; lái xe khi bằng không còn hiệu lực có thể bị xử phạt theo quy định hiện hành."
- dòng 45: "Đi thuê xe mô tô mà chưa có bằng lái…"
- dòng 49: "lái xe khi bằng không còn hiệu lực"; "bằng lái còn hiệu lực".

Kết quả `python3 scripts/factory/revise-published.py plan --patches patches-blg00614-light.json --out manifest-blg00614-light.json --domain-drift` trên cây sạch, HEAD `2c179803` (`head_bound: true`):
```
decision: ELIGIBLE_PROPOSAL_AWAITING_OWNER_APPROVAL
base: DOMAIN_ONLY_PROVEN (baseline 1b55bd810aac85dc919eb2a43d71de30ad8d4595)
before: PASS q=100 s=100 business_fact=PASS legal=PASS
after:  PASS q=100 s=100 business_fact=PASS legal=PASS
chars_changed: 1024, edit_count: 11
```
BLG-00614 không nằm trong lease nào (`writer-session.py status`: `slots: {}`), không có draft cùng slug.

Các bước cho người thực thi (cần **`--approval-ref` của chủ website**; AGENTS.md: "chủ duyệt, writer/Routine không tự `apply`"):
```bash
git pull --ff-only origin main
python3 scripts/factory/revise-published.py plan  --patches <patches.json> --out <manifest.json> --domain-drift
python3 scripts/factory/revise-published.py apply --manifest <manifest.json> --approval-ref "<tham chiếu chủ duyệt>" \
        --batch-id revise-YYYYMMDD-legal-gplx-01 --domain-drift --dry-run      # rồi bỏ --dry-run
python3 scripts/factory/revise-published.py verify --backup reports/qa-audit/revise/revise-YYYYMMDD-legal-gplx-01.json
python3 scripts/seo/build-post-modified.py
# _data/legal-notices.json: bỏ mã A1_AGE khỏi BLG-00614 (giữ TT_SAT_HACH vì dòng 21 chưa sửa) -> chạy scripts/factory/tests/test_legal_notices.py
git add _posts data/qa reports/qa-audit/revise _data/post-modified.json _data/legal-notices.json   # PR; Quality gate verify lại backup
```
Đường thay thế đúng theo `content-fix-blocked.csv`: `reattest-legacy-qa.py apply` (chủ duyệt) trước, rồi `revise-published.py` chế độ thường. Cả hai đều cần chủ duyệt. Patch là ĐỀ XUẤT; người thực thi phải `plan` lại vì manifest gắn với HEAD.

Dòng 21 (Thông tư 35/2024) không nằm trong patch vì thêm vào sẽ vượt 20%; tiếp tục dùng mã `TT_SAT_HACH` hoặc làm lô thứ hai.

Ghi chú hệ thống: scorer chấm `legal: PASS` cho cả bản sai lẫn bản đúng, vì kiểm pháp lý chỉ gồm có URL cơ quan nhà nước (`GOV_SOURCE_RE`, `factory-operator.py` dòng 426–428) và có cụm "có thể thay đổi" (dòng 429). QA tự động không phát hiện được sự kiện pháp lý sai; phần này phải dựa vào `legal-verification.json` và rà tay.

### 5.7 Biện pháp tạm không cần đổi byte bài
Trong lúc chờ chủ duyệt lô revise: bổ sung lớp đính chính (`docs/LEGAL-NOTICES.md`, quy tắc 1–4), ví dụ 3 mã mới trong `catalog` của `_data/legal-notices.json` (phạm vi B1 — Điều 57.1.c; A1/A/B1 không thời hạn — Điều 57.5.a; xe gắn máy không cần GPLX — Điều 56.1, 56.4), nguồn `https://vanban.chinhphu.vn/?docid=217295&pageid=27160`, gắn cho BLG-00614 (cả 3), BLG-00621 (B1), BLG-01561, BLG-01687 (không thời hạn); gắn mã sẵn có `MOPED_50_AGE` cho BLG-01548. Kiểm bằng `scripts/factory/tests/test_legal_notices.py` (nguồn phải thuộc `chinhphu.vn` / `bocongan.gov.vn` / `csgt.vn`; không gắn cho bài có lease/draft). `_data/**` kích Quality gate chế độ FULL.

## 6. Phát hiện liên quan ngoài 3 PR

1. **`validate-hub-intros.py` đang FAIL trên chính main**: `python3 scripts/seo/validate-hub-intros.py bodies-main.json` (62 thân hub lấy từ main) → `FAIL: 1 lỗi — thue-xe/nhan-tra-xe.md: 227 từ, ngoài khoảng 80-190`. Nguyên nhân: commit `76f98b321` (2026-11-27, "clarify rental handover policy") thêm 3 đoạn chính sách vào `thue-xe/nhan-tra-xe.md` (dòng 18–22). Công cụ không chạy trong CI (không có tham chiếu trong `.github/` hay `scripts/factory/`), nhưng lần cập nhật hub intro kế tiếp qua công cụ này sẽ bị chặn (thiếu `--allow-missing` thì phải nạp đủ 62 tệp).
2. **`reports/factory/seo-master/content-fix-blocked.csv` đã lỗi thời** (commit cuối `7d07de8ae`, 2026-10-23; bảo trì tay theo `docs/SEO-MASTER.md` dòng 38): 68/97 dòng ghi lý do `EVIDENCE_NOT_INTACT` nhưng evidence tại HEAD là `CURRENT_HASHES_MATCH` (đã reattest ở các lô `reports/qa-audit/reattest/reattest-20261025-r00` … `20261027-R17`, sau đó qua di trú slug/đổi liên kết). Trong 24 bài đang có lớp đính chính pháp lý, 14 bài có evidence nguyên vẹn (BLG-00500, 00616, 00618, 00621, 00622, 00634, 00640, 00642, 00644, 00869, 00876, 01480, 01484, 01548) → sửa gốc được bằng `revise-published.py` chế độ thường (vẫn cần `--approval-ref`), rồi gỡ mục đính chính tương ứng; 10 bài còn `DOMAIN_ONLY_PROVEN` (00614, 00615, 00619, 00620, 00625, 00638, 00639, 00641, 00643, 00870).

## 7. Suite baseline (đọc log có sẵn)
`run-tests-all-baseline.log`: 50 suite, 48 PASS, 2 FAIL (`test_soak_recovery`, `test_qa_modes`), `TESTS_EXIT=1`. Liên quan khu vực này: `test_legal_notices` PASS, `test_price_notices` PASS, `test_revise_published` PASS. `jekyll-baseline.log`: `BUILD_EXIT=0`. Hai suite FAIL không thuộc phạm vi audit này.

## 8. GSC (theo yêu cầu chủ site: không có GSC thì để cuối)
Connector Console_GSC đã đăng nhập, có 4 property được bật, **không có** `https://blog.thuexemaynguyentu.com/` (cũng không có property cấp domain `thuexemaynguyentu.com`; property `https://thuexemaynguyentu.com/` là URL-prefix nên không phủ subdomain blog). Vì vậy không lấy được số liệu GSC cho blog trong phiên này; các connector SEO khác chưa thử. Không khuyến nghị nào ở trên phụ thuộc GSC. Việc để cuối chiến dịch: (a) impression/click của `/thue-xe/thu-tuc/` và `/thue-xe/gia-thue/` để quyết có cần thêm liên kết/nội dung hub; (b) lưu lượng 8 bài pháp lý ở mục 5.4 để xếp thứ tự lô revise; (c) theo dõi sau khi sửa.

## 9. Việc chưa xác minh
- Trang production (`blog.thuexemaynguyentu.com`) không truy cập được từ container: mọi nhận định "đang hiển thị" dựa trên bản build baseline cục bộ từ HEAD, chưa đối chiếu live.
- Thông tư 108/2026/TT-BCA (thay Thông tư 35/2024, 12/2025): chỉ dựa `legal-verification.json` của main (23/10/2026), chưa tự đối chiếu văn bản.
- Nhận định "các điểm 56.1, 56.4, 57.1, 57.5, 59.1 không bị Luật 118/2025 sửa" dựa trên việc nguyên văn trong bản hợp nhất trùng bản gốc; phần "không có chú thích sửa đổi" do công cụ trích PDF báo.
- Host `https://chinhphu.vn/?docid=217295&pageid=27160` (PR dùng) chưa kiểm; host `vanban.chinhphu.vn` đã kiểm.
- Chưa có phê duyệt của chủ website cho bất kỳ `apply` nào (reattest/revise).

## 10. Tệp bằng chứng
Thư mục `<scratchpad>/audit/prs-27-26-25/`:
- `mergetree-*.txt` — gộp thử 3 nhánh;
- `bodies-main.json`, `bodies-pr27.json`, `bodies-pr25.json`, `mkbodies.py` — đầu vào `validate-hub-intros.py`;
- `pr26-post.md` — bài BLG-00614 theo PR #26;
- `patches-pr26-A/B/C/D.json`, `manifest-pr26-A/C/D.json`, `mkpatch.py`, `mkpatch2.py` — mô phỏng PR #26 qua `revise-published.py plan`;
- `patches-blg00614-light.json`, `manifest-blg00614-light.json`, `blg00614-light-candidate.md`, `mkpatch-light.py` — patch nhẹ đề xuất và dry-plan ELIGIBLE;
- `audit-legacy.json` — phân loại evidence 5.837 bài PUBLISHED tại HEAD;
- `scan.py`, `scan.json` — quét câu pháp lý theo nhóm.
