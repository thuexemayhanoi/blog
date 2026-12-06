---
date: 2026-12-06 09:00:00 +0700
layout: post
title: "ABS khi vào cua: đọc khác biệt với ABS thông thường"
author: "Nguyễn Tú"
description: "Cornering abs và abs xe máy khác gì: ABS thường so tốc độ hai bánh, ABS khi vào cua thêm cảm biến IMU đo góc nghiêng; cách đọc thông số và giới hạn khi chọn xe."
categories: [Kinh nghiệm]
lang: vi
tags: [cornering abs và abs xe máy khác gì, abs khi vào cua, cảm biến imu xe máy, abs thông thường xe tay ga, chọn xe có abs]
permalink: /xe-may/2026/12/06/abs-khi-vao-cua-doc-khac-biet-voi-abs-thong-thuong/
parent_id: P-XE-MAY
child_id: C-XE-LUA-CHON
article_id: BLG-06485
writer: W6
writer_session: s-claude-opus-w6
---

Đọc bảng thông số xe phân khối lớn, bạn gặp cụm "Cornering ABS" hay "ABS khi vào cua", trong khi xe tay ga đi phố ở Hà Nội chỉ ghi "ABS". Cornering abs và abs xe máy khác gì? Khác ở chỗ hệ thống có biết xe đang nghiêng hay không. Bài này giải thích bằng tài liệu của nhà sản xuất, chỉ cách nhận ra trên bảng thông số, và nói rõ giới hạn của cả hai.

Nguồn: tài liệu về hệ thống ổn định xe máy của [Bosch Mobility](https://www.bosch-mobility.com/en/solutions/braking-systems/motorcycle-stability-control), sổ hướng dẫn Honda CB1000R và CBR1000RA, và [sổ hướng dẫn LEAD 125 bản tiếng Việt](https://cdn.honda.com.vn/motorbike-manual/September2025/mIYsZV2Cp2ZXQbVe9hKt.pdf).

## ABS thông thường làm việc thế nào

Sổ hướng dẫn Honda CB1000R mô tả bộ điều khiển ABS hoạt động bằng cách so sánh tốc độ các bánh xe. Mỗi bánh có ABS gắn một cảm biến tốc độ đọc vòng răng quay cùng bánh. Khi một bánh chậm lại bất thường so với bánh kia, nghĩa là sắp bó cứng, hệ thống giảm áp lực phanh trong tích tắc rồi tăng lại.

Bosch giải thích các thuật toán ABS tiêu chuẩn không tính đến góc nghiêng của xe. Hệ thống được tối ưu cho tình huống phanh khi xe đứng thẳng: chạy thẳng, phanh gấp, giữ bánh không bó cứng để còn lái được.

Sổ LEAD 125 nhắc thêm hai giới hạn: ABS không làm giảm khoảng cách phanh, và không hoạt động khi xe chạy dưới khoảng 10 km/giờ.

## Cornering ABS và ABS xe máy khác gì về cảm biến

Cornering ABS bổ sung một **cảm biến quán tính IMU** (inertial measurement unit). Theo Bosch, hệ thống ổn định xe máy dùng cảm biến tốc độ bánh kết hợp IMU, đo khoảng 100 lần mỗi giây để tính góc nghiêng và góc chúc của xe.

Khác biệt đặt cạnh nhau:

| | ABS thông thường | Cornering ABS |
|---|---|---|
| Cảm biến | Tốc độ bánh xe | Tốc độ bánh xe và IMU |
| Biết xe đang nghiêng | Không | Có |
| Tình huống được tối ưu | Phanh khi xe đứng thẳng | Thêm cả tình huống phanh khi xe còn nghiêng |
| Cách điều chỉnh áp lực | Theo độ trượt của bánh | Theo độ trượt và góc nghiêng |

Khi biết góc nghiêng, hệ thống có thể điều chỉnh mức tăng áp lực phanh phù hợp hơn với lúc xe đang nằm nghiêng, nơi lốp đã dùng một phần độ bám để giữ xe vào cua. Sổ Honda CBR1000RA ghi rõ ABS của xe hoạt động với thông tin do IMU cung cấp. Bosch cho biết công ty bắt đầu nghiên cứu hệ thống này từ năm 2008 và đưa vào sản xuất khoảng năm năm sau.

## Đọc trên bảng thông số

Khi xem catalogue hay trang sản phẩm, để ý các cụm từ:

- **Có IMU:** "IMU", "IMU 6 trục", "Cornering ABS", "ABS tối ưu khi vào cua", "MSC" (hệ thống ổn định xe máy của Bosch). Thường thấy trên xe phân khối lớn.
- **ABS thông thường:** chỉ ghi "ABS", "ABS 2 kênh", "phanh đĩa ABS". Số kênh cho biết bánh nào có ABS, không cho biết có IMU.

Các trang thông số xe tay ga phổ thông như SH160i hay LEAD 125 mà bài này đã xem ghi ABS, không ghi IMU hay ABS khi vào cua. Khác biệt giữa xe có và không có ABS khi phanh trên đường ướt được phân tích trong bài [xe tay ga có ABS và không có ABS](/xe-may/2026/10/14/xe-tay-ga-co-abs-va-khong-co-abs-khac-biet-khi-phanh-gap-tren-mat-duong-uot-o-ha/).

Nếu bảng thông số không rõ, hỏi đại lý: xe có cảm biến IMU không, và chức năng nào dùng IMU. Một số xe dùng IMU cho kiểm soát lực kéo mà không phải ai cũng gọi giống nhau.

## Giới hạn của cả hai hệ thống

Đây là phần quan trọng nhất. Cornering ABS **không biến việc phanh gấp khi đang nghiêng thành an toàn.** Nó chỉ giúp hệ thống phản ứng hợp lý hơn khi tình huống bất ngờ buộc bạn phải phanh trong cua.

- **Vật lý không đổi.** Khi xe nghiêng, lốp vừa phải giữ xe bám đường theo phương ngang, vừa phải tạo lực phanh. Độ bám còn lại cho phanh ít hơn khi xe đứng thẳng.
- **Mặt đường quyết định nhiều.** Cát, sỏi, vạch sơn ướt, nắp cống làm độ bám giảm mạnh; không hệ thống nào tạo ra độ bám không có.
- **ABS không rút ngắn khoảng cách phanh,** như sổ LEAD 125 đã ghi.

Thói quen đúng vẫn là: giảm tốc và phanh xong trước khi vào cua, khi xe còn đứng thẳng; vào cua với tốc độ đã chọn; chỉ tăng ga nhẹ khi đã nhìn thấy lối ra. Gặp chướng ngại trong cua, ưu tiên dựng xe thẳng dần lên rồi mới phanh mạnh, nếu khoảng trống cho phép.

## Có nên chọn xe theo cornering ABS

Với xe đi phố, xe tay ga phổ thông, lựa chọn thực tế là giữa ABS, CBS hoặc phanh thường, chưa phải cornering ABS. Sự khác biệt giữa CBS và ABS cho người mới có trong bài [phanh CBS trên xe ga là gì](/xe-may/2026/10/14/phanh-cbs-tren-xe-ga-la-gi-va-nguoi-moi-co-nen-uu-tien-khi-chon-xe-thue/).

Với xe phân khối lớn đi đường đèo, đường trường, cornering ABS là một lớp hỗ trợ đáng cân nhắc. Nhưng nó không thay được kỹ năng, tốc độ phù hợp và lốp đúng loại.

## Câu hỏi hay gặp

**Xe có kiểm soát lực kéo thì có cornering ABS không?** Không nhất thiết. Kiểm soát lực kéo xử lý bánh sau bị quay trơn khi tăng ga; cornering ABS xử lý lúc phanh. Hai chức năng có thể cùng dùng IMU nhưng là hai chức năng riêng.

**Cornering ABS có tắt được không?** Tùy xe; một số xe cho chọn chế độ. Đọc mục ABS trong sổ hướng dẫn của đúng mẫu.

## Tóm tắt

- ABS thông thường so tốc độ bánh xe, tối ưu cho phanh khi xe đứng thẳng.
- Cornering ABS thêm IMU đo góc nghiêng, góc chúc để điều chỉnh phanh khi xe còn nghiêng.
- Trên bảng thông số, tìm chữ IMU hoặc Cornering ABS; "ABS 2 kênh" không có nghĩa là có IMU.
- Không hệ thống nào làm phanh gấp khi nghiêng trở nên an toàn; phanh xong trước khi vào cua.

Xem thêm trong mục [chọn loại xe](/xe-may/chon-loai-xe/) và chuyên mục [xe máy](/xe-may/). Cần thuê xe tay ga có ABS để đi trong phố, gọi 0942 467 674 hoặc ghé 112 Nguyễn Văn Cừ, Bồ Đề, Long Biên.
