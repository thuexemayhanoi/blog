# Batch refill chủ đề thương mại 2026-11-29 — KHÔNG đưa vào hàng đợi

Bối cảnh: hàng đợi còn 92 hàng PLANNED (< `min_ready_queue` 100), ledger `data/state/refill-candidates.json` không còn candidate STAGED.
Tôi soạn 36 chủ đề thương mại từ hai nguồn có thật: truy vấn có hiển thị trong snapshot Search Console của blog (08/10–15/11/2026, `../gsc/`) và các chính sách chủ website xác nhận ngày 21–22/11/2026 trong `data/business-facts.json`.

**Kết quả cổng G1–G9** (chạy `stage-refill-batch.py --batch` trong worktree tạm, không đổi state): 34/36 qua, 2 bị từ chối.

**Kết quả rà ngữ nghĩa bằng tay:** cả 36 chủ đề đều đã có ít nhất một bài cùng intent trên blog (bảng dưới). Gate chỉ bắt trùng từ vựng nên để lọt; đưa các chủ đề này vào sẽ tạo cannibalization, trái lệnh "không ép đủ 10.000 bài bằng nội dung trùng search intent". Vì vậy **không batch nào được commit** và lần refill kế tiếp sẽ báo `NEEDS_TOPIC_EXPANSION` một cách trung thực.

Dò khoảng trống trên toàn bộ 2.178 truy vấn GSC: 69 truy vấn (≥ 12 lượt hiển thị) không khớp trọn từ khóa với tiêu đề nào, nhưng tất cả đều đã có trang đích đang nhận hiển thị — tức là thiếu sức mạnh trang, không thiếu chủ đề.

| # | Cụm cluster | Từ khóa định viết | Bài đã có cùng intent (tối đa 3) | Gate |
|---|---|---|---|---|
| 1 | C-THUE-NHAN-TRA | trả xe máy thuê trễ giờ tính phí thế nào | BLG-00430 Thuê xe máy theo ngày và chuyện trả xe trễ giờ ở Hà Nội; BLG-01112 Bàn giao xe khi trả muộn vài tiếng: xử lý lịch sự; BLG-01529 Thuê xe máy trong ngày trả trễ có bị tính thêm không | qua |
| 2 | C-THUE-DAT-COC | thuê xe máy có phải để lại căn cước không | BLG-00528 Giữ giấy tờ thay đặt cọc: nên hay không; BLG-01469 Giữ giấy tờ thay tiền cọc khi thuê xe máy an toàn không; BLG-01536 Giữ giấy tờ thay tiền cọc có nên không | qua |
| 3 | C-HD-GIA | trả xe máy thuê trước hạn có hoàn tiền không | BLG-01227 Trả xe sớm hơn dự kiến: có cần báo trước không; BLG-03595 Điều khoản chấm dứt hợp đồng thuê xe trước hạn: những trường hợp cửa h; BLG-04079 Ngày trả xe thuê rơi đúng hôm tiệm nghỉ lễ: hỏi trước để gia hạn qua l | qua |
| 4 | C-THUE-THU-TUC | thanh toán tiền thuê xe máy chuyển khoản | BLG-00257 Giữ bằng chứng thanh toán khi thuê xe máy; BLG-00393 Thanh toán tiền thuê hằng tháng và giữ chứng từ khi thuê xe dài hạn; BLG-00531 Đặt cọc bằng chuyển khoản hay tiền mặt | qua |
| 5 | C-THUE-NGAY | một ngày thuê xe máy tính bao nhiêu giờ | BLG-00339 Ngày đầu tiên có xe thuê ở Hà Nội: những việc nên làm trong 24 giờ đầu; BLG-00514 Thời gian tính một ngày thuê xe tính từ khi nào; BLG-01510 Thuê xe máy về quê đám cưới tính ngày thế nào | qua |
| 6 | C-THUE-SU-CO | bảo hiểm thuê xe máy tự lái | BLG-00059 Bảo hiểm cho người thuê xe máy ở Hà Nội: những điều cần hiểu rõ; BLG-00320 Mất mũ bảo hiểm giữa kỳ thuê xe; BLG-00328 Mũ bảo hiểm của riêng bạn khi đi xe thuê: khi nào nên mang theo | qua |
| 7 | C-THUE-NHAN-TRA | thuê xe máy giao tận nơi hà nội | BLG-00350 Nhận xe máy thuê giao tận nơi tại chung cư và tòa nhà: những gì cần ch; BLG-00416 Thuê xe máy giao xe tận nơi ở Hà Nội: cách đặt và những điểm cần thỏa ; BLG-00461 Giao xe tận nơi khi thuê xe máy dài hạn: những gì cần thống nhất trước | qua |
| 8 | C-THUE-DAT-COC | thuê xe máy hà nội không cọc | BLG-00944 Có shop nào cho thuê xe máy không cần đặt cọc ở Hà Nội không | qua |
| 9 | C-THUE-DOI-TUONG | chưa đủ 18 tuổi thuê xe máy 50cc | BLG-01405 Người dưới 18 đi kèm người đủ tuổi có được ký hợp đồng thuê; BLG-01609 Thuê xe máy cho người dưới 18 tuổi được không; BLG-04345 Sắp đủ 18 tuổi muốn có bằng A1: khi nào được đăng ký học và khi nào đư | qua |
| 10 | C-THUE-NGAY | thuê xe máy theo giờ hà nội | BLG-00705 Lịch trình nửa ngày đi Hà Nội bằng xe máy: chọn lộ trình theo giờ; BLG-00972 Giá thuê xe máy theo giờ ở Hà Nội: khi nào đáng chọn; BLG-01112 Bàn giao xe khi trả muộn vài tiếng: xử lý lịch sự | qua |
| 11 | C-XE-50CC | thuê xe máy 50cc hà nội | BLG-00050 Thuê xe 50cc ở Hà Nội: dòng xe nhẹ có phù hợp với bạn; BLG-00490 Giá thuê xe 50cc ở Hà Nội; BLG-00575 Thuê xe 50cc khi chưa có bằng: lưu ý pháp lý | qua |
| 12 | C-HD-PHAP-LY | thuê xe máy có cần bằng lái không | BLG-00866 Không có bằng lái có thuê được xe máy không | qua |
| 13 | C-THUE-DOI-TUONG | thuê xe máy tập lái a1 | BLG-01084 Xe ga hay xe số cho người mới học lái: nên thuê dòng nào; BLG-01600 Giá thuê xe máy cho người học lái cần bao nhiêu ngày; BLG-01901 Chọn xe số cho người mới tập lái xe máy | qua |
| 14 | C-THUE-DIA-DIEM | thuê xe máy mỹ đình | BLG-00907 Thuê xe máy gần bến xe Mỹ Đình: những điều cần biết; BLG-01781 Thuê xe máy quanh bến xe Mỹ Đình tiện cho chuyến đi; BLG-02209 Thuê xe máy cả ngày đi xem bóng đá hoặc ca nhạc ở Mỹ Đình | qua |
| 15 | C-THUE-GIA | tổng chi phí thuê xe máy hà nội | BLG-04060 Đến nhận xe máy thuê nên mang bao nhiêu tiền: tiền thuê, tiền cọc và k; BLG-04129 Thuê xe máy nhiều tháng liền ở Hà Nội: tổng tiền 3 tháng, 6 tháng và m | qua |
| 16 | C-THUE-THANG | thuê xe máy theo tháng long biên | BLG-03038 Đi làm qua cầu mỗi ngày bằng xe thuê tháng: Vĩnh Tuy, Chương Dương, Lo; BLG-03481 Đền Bà Tấm ở Gia Lâm bằng xe máy: cung đường qua Long Biên và lễ hội t; BLG-03510 Đi xe máy qua cầu Long Biên: mặt cầu hẹp, khe nối và giữ lái thẳng khi | qua |
| 17 | C-THUE-THANG | gia hạn thuê xe máy theo tháng | BLG-00249 Gia hạn thuê xe máy giữa kỳ: cách làm đúng để không phát sinh rắc rối; BLG-00441 Tổng kết kỳ thuê trước khi quyết định gia hạn thuê xe máy; BLG-00525 Gia hạn hợp đồng thuê xe theo tháng | qua |
| 18 | C-THUE-TUAN | chuyển gói thuê xe máy tuần sang tháng | BLG-00212 Thay đổi thời gian thuê giữa kỳ: rút ngắn, kéo dài và đổi gói giá; BLG-02220 Ở Hà Nội hai đến ba tuần: thuê theo tuần hay chuyển sang gói tháng; BLG-03940 Ở Hà Nội 2 đến 3 tuần: ghép gói tuần Honda Click hay chuyển sang gói t | qua |
| 19 | C-HONDA-WAVE | thuê honda wave hà nội | BLG-00042 Thuê Honda Wave ở Hà Nội: dòng xe số bền bỉ hợp với nhu cầu nào; BLG-00586 Honda Wave hợp với nhu cầu thuê nào; BLG-00590 Thuê Honda Wave cho người mới: vì sao hay được chọn | qua |
| 20 | C-HONDA-VISION | thuê honda vision hà nội | BLG-00041 Thuê Honda Vision ở Hà Nội: dòng xe ga nhỏ gọn hợp với ai; BLG-00591 Honda Vision hợp với ai khi thuê; BLG-00595 Thuê Honda Vision đi làm nội đô: trải nghiệm thực tế | qua |
| 21 | C-HONDA-AIR-BLADE | thuê honda air blade hà nội | BLG-00039 Thuê Honda Air Blade ở Hà Nội: dòng xe ga thể thao khác gì xe ga phổ t; BLG-00596 Honda Air Blade khác gì xe ga phổ thông; BLG-00599 Thuê Honda Air Blade chạy đường trường có đáng không | qua |
| 22 | C-HONDA-CLICK | thuê honda click hà nội | BLG-00040 Thuê Honda Click và Yamaha Mio ở Hà Nội: dòng xe ga nhỏ gọn cho phố; BLG-00600 Honda Click gọn nhẹ hợp ai; BLG-02581 Thuê Honda Click một tuần ở Hà Nội: lịch 7 ngày điểm gần xen điểm xa | qua |
| 23 | C-XE-DIEN | thuê xe máy điện hà nội | BLG-00045 Thuê xe máy điện ở Hà Nội: quãng đường, sạc pin và những điều cần biết; BLG-00491 Giá thuê xe máy điện ở Hà Nội; BLG-00576 Thuê xe máy điện ở Hà Nội cần biết gì | G2: từ khóa trùng BLG-00576 |
| 24 | C-XE-DAP-DIEN | cho thuê xe đạp điện hà nội | BLG-00584 Thuê xe đạp điện đi quanh phố cổ và hồ Gươm; BLG-01095 Xe đạp điện cho người lớn tuổi đi chợ: thuê và chạy an toàn; BLG-01553 Thuê xe đạp điện ở Hà Nội lưu ý gì | qua |
| 25 | C-THUE-QUOC-TE | người nước ngoài thuê xe 50cc hà nội | BLG-01658 Xe 50cc thuê cho khách quốc tế cần giấy tờ gì; BLG-05000 Người nước ngoài sống ở Tây Hồ dùng xe 50cc: quãng ngắn quanh Xuân Diệ | qua |
| 26 | C-THUE-DIA-DIEM | thuê xe máy gần bến xe gia lâm | BLG-02296 Xuống xe khách ở bến xe Gia Lâm rồi đi tiếp bằng xe máy về nội đô; BLG-03604 Xuống bến xe Gia Lâm từ Quảng Ninh, Hải Phòng: nhắn hẹn giờ để nhận xe; BLG-04296 Trả xe ở Bồ Đề rồi ra bến xe Gia Lâm đi Hải Phòng, Quảng Ninh: tính gi | qua |
| 27 | C-THUE-DIA-DIEM | thuê xe máy gần ga long biên | BLG-04946 Xuống tàu ở ga Long Biên hoặc ga Gia Lâm rồi đến Bồ Đề nhận xe máy thu | qua |
| 28 | C-XE-SO-SANH | thuê wave hay click | BLG-02152 Cùng giá 150.000đ mỗi ngày: nên thuê Honda Wave hay Honda Click; BLG-02370 Cùng 150.000đ một ngày: nên thuê Wave, Click hay Mio; BLG-02375 Wave, Vision, Air Blade, Click, Mio: dòng xe nào hợp với ai | qua |
| 29 | C-XE-SO-SANH | thuê vision hay air blade theo tháng | BLG-00935 Honda Vision và Honda Air Blade: thuê dòng nào phù hợp; BLG-00966 Nên thuê Vision hay Air Blade khi đi phố; BLG-02124 Vision hay Air Blade cho người đi làm nội thành | qua |
| 30 | C-HD-GIA | tiền cọc thuê xe máy bao nhiêu | BLG-01934 Hỏi: đặt cọc thuê xe máy bao nhiêu và nhận lại thế nào; BLG-04060 Đến nhận xe máy thuê nên mang bao nhiêu tiền: tiền thuê, tiền cọc và k; BLG-06293 Chỉ mang được khoảng 2 triệu đồng tiền cọc: thuê được dòng xe máy nào  | qua |
| 31 | C-THUE-THU-TUC | đặt thuê xe máy qua điện thoại | BLG-00502 Đặt xe máy trước qua điện thoại hoặc Zalo; BLG-00511 Quy trình đặt xe trước qua điện thoại: chốt trước điều gì; BLG-01599 Hỏi giá thuê xe máy qua điện thoại nên hỏi thế nào | qua |
| 32 | C-HD-NGUOI-MOI | lần đầu thuê xe máy nên hỏi gì | BLG-00354 Những câu hỏi nên hỏi cửa hàng trước khi thuê xe máy ở Hà Nội; BLG-00509 Những câu nên hỏi cửa hàng trước khi thuê; BLG-00968 Lần đầu thuê xe máy ở Hà Nội nên hỏi gì | qua |
| 33 | C-THUE-DOI-TUONG | thuê xe máy đi công tác hà nội | BLG-00299 Kỳ thuê xe bị gián đoạn đột xuất: ốm, công tác, việc gia đình; BLG-00425 Thuê xe máy đi công tác ở Hà Nội: chọn gói thuê và quản lý chi phí hiệ; BLG-00902 Thuê xe máy cho người từ tỉnh ra Hà Nội công tác | qua |
| 34 | C-THUE-NHAN-TRA | trả xe máy thuê buổi tối | BLG-00442 Trả xe sát giờ đóng cửa: nên hay không nên; BLG-01092 Nhận xe thuê buổi tối và trả xe sáng sớm: giờ lệch xử lý thế nào; BLG-01372 Nhận xe máy thuê lúc cửa hàng sắp đóng cửa | qua |
| 35 | C-THUE-TUAN | thuê xe máy một tuần bao nhiêu tiền | BLG-00047 Thuê xe máy theo ngày, theo tuần hay theo tháng: nên chọn kiểu nào; BLG-00231 Lịch trình khám phá Hà Nội một tuần bằng xe máy thuê; BLG-00431 Thuê xe máy theo tuần cho thợ về làm nhà | qua |
| 36 | C-THUE-GIA | giá thuê xe máy cuối tuần | BLG-00030 Lên kế hoạch chuyến cuối tuần bằng xe máy: sắp xếp hai ngày gọn gàng; BLG-00055 Bà mẹ đi chợ cuối tuần cho cả nhà; BLG-00361 Phố đi bộ cuối tuần ở Hà Nội và chuyện đi xe máy | G9: tiêu đề là biến thể của BLG-01412 (Jaccard 0,86) |

## Kết luận cho chủ website

- Vùng chủ đề thương mại (giá, cọc, thủ tục, giao nhận, dòng xe, khu vực) đã bão hòa ở quy mô 6.320 bài; thêm bài mới ở đây chỉ chia tín hiệu.
- Search Console cho thấy truy vấn có chữ "thuê" chỉ chiếm 459/105.973 lượt hiển thị (35/1.967 lượt nhấp) trong 39 ngày: đòn bẩy là làm mạnh các trang thương mại đang có (trang giá, hub thuê tháng, bài "không cọc", cụm xe 50cc), không phải tăng số bài.
- Refill tiếp theo nên lấy chủ đề từ truy vấn GSC mới (làm ở bước GSC cuối chiến dịch) và phải kèm bước đối chiếu ngữ nghĩa như bảng trên trước khi qua gate.

Nguồn tái lập: danh sách 36 chủ đề nằm trong lịch sử phiên total-cleanup; cột "bài đã có" sinh từ `data/content-matrix.csv` tại HEAD.
