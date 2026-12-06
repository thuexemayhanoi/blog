---
date: 2026-12-06 09:00:00 +0700
layout: post
title: "SOC và SOH cho biết gì khi xem xe máy điện cũ?"
author: "Nguyễn Tú"
description: "SOC và SOH pin xe máy điện khác nhau ra sao: SOC là mức sạc còn lại, SOH là độ khỏe so với pin mới; nguồn số liệu kiểm được và giới hạn khi xem xe cũ."
categories: [Kinh nghiệm]
lang: vi
tags: [soc và soh pin xe máy điện, mức sạc soc pin xe, soh pin xe điện, xem xe máy điện cũ, độ chai pin xe điện]
permalink: /xe-may/2026/12/06/soc-va-soh-cho-biet-gi-khi-xem-xe-may-dien-cu/
parent_id: P-XE-MAY
child_id: C-XE-DIEN
article_id: BLG-06457
writer: W6
writer_session: s-claude-opus-w6
---

Đi xem một chiếc xe máy điện cũ ở Hà Nội, người bán bật màn hình lên: "Pin còn 100%, như mới". Con số đó gần như chắc chắn là SOC, tức mức sạc hiện tại, chứ không phải độ khỏe của pin. Hiểu đúng SOC và SOH pin xe máy điện giúp bạn biết nên hỏi gì, tự kiểm được gì, và chỗ nào chỉ là lời quảng cáo.

Định nghĩa trong bài theo tài liệu kỹ thuật của [BioLogic](https://www.biologic.net/topics/battery-states-state-of-charge-soc-state-of-health-soh) và bài phân tích của [TÜV SÜD về tình trạng pin](https://www.tuvsud.com/en/knowledge-hub/technical-updates/automotive-essentials/health-status-of-a-battery). Mỗi hãng xe hiển thị theo cách riêng, nên luôn đối chiếu với sổ hướng dẫn của đúng mẫu xe.

## SOC và SOH pin xe máy điện khác nhau thế nào

| | SOC (state of charge) | SOH (state of health) |
|---|---|---|
| Nghĩa | Mức sạc còn lại so với dung lượng pin đang có | Dung lượng hoặc khả năng của pin hiện tại so với lúc mới |
| Thay đổi | Từng phút khi chạy và khi sạc | Chậm, theo tháng và năm sử dụng |
| Hiển thị trên xe | Phần trăm hoặc số vạch pin | Thường không hiện trên đồng hồ; có thể có trong ứng dụng hoặc máy chẩn đoán |
| Trả lời câu hỏi | "Đi được bao xa nữa trong lần sạc này?" | "Pin đã chai đến đâu?" |

Cách dễ nhớ: SOC giống kim xăng, SOH giống dung tích thật của bình xăng. Bình xăng bị móp vẫn có thể đổ đầy và kim vẫn chỉ "F", nhưng chứa được ít hơn bình mới.

SOH thường được hiểu là dung lượng còn lại tính theo phần trăm so với dung lượng ban đầu. TÜV SÜD lưu ý chưa có tiêu chuẩn chung cho cách tính SOH, nên cùng một khối pin, các phương pháp khác nhau có thể cho kết quả lệch nhau tới khoảng 7%.

## Vì sao "pin đầy 100%" không nói lên độ chai

SOC được tính trên dung lượng pin đang có, không phải dung lượng lúc mới. Một khối pin đã chai vẫn sạc được đến 100% SOC. Chỉ khi chạy, bạn mới thấy phần trăm tụt nhanh hơn và quãng đường ngắn hơn.

Thêm vào đó, con số SOC trên màn hình là giá trị ước tính do hệ thống quản lý pin tính ra, dựa trên điện áp, dòng điện và nhiệt độ. Theo TÜV SÜD, SOC hiển thị có thể lệch so với SOC thực tế tới khoảng 4%. Nhiệt độ thấp, pin vừa sạc xong hay vừa chạy dốc đều làm con số dao động.

Vì vậy, khi người bán sạc đầy xe trước lúc bạn đến, màn hình "100%" chỉ cho biết pin đang đầy. Nó không chứng minh được pin còn tốt.

## SOH lấy từ đâu và tin được đến mức nào

Có ba nguồn thường gặp:

1. **Ứng dụng của hãng** trên điện thoại, nếu mẫu xe có kết nối. Một số ứng dụng hiện tình trạng pin hoặc số chu kỳ sạc.
2. **Máy chẩn đoán ở xưởng dịch vụ** của hãng, đọc dữ liệu từ hệ thống quản lý pin.
3. **Phép thử sạc xả có kiểm soát:** xả pin theo điều kiện chuẩn rồi đo dung lượng thực. TÜV SÜD cho rằng muốn có SOH trung lập thì cần phép thử kiểu này.

Hạn chế chung là giá trị SOH do nhà sản xuất tính thường không công khai phương pháp. Khi người bán đưa một con số SOH, hãy hỏi ba điều: số đó lấy từ đâu, đọc vào ngày nào, và có ảnh chụp màn hình hoặc phiếu của xưởng không. Một con số không rõ nguồn chỉ nên xem là tham khảo.

Xe dùng ắc quy chì axit thường không có dữ liệu SOH. Loại pin và cách tháo lắp ảnh hưởng tới việc kiểm tra, như bài [pin tháo rời hay pin cố định](/xe-may/2026/10/11/pin-thao-roi-hay-pin-co-dinh-chon-xe-may-dien-nao-khi-thue-o-ha-noi/) đã phân tích.

## Dữ liệu bạn tự kiểm chứng được khi xem xe cũ

Không có máy chẩn đoán, bạn vẫn kiểm được vài thứ:

- **Chạy thử một quãng cố định.** Đi một vòng quen, ví dụ vài cây số quanh khu phố, ghi phần trăm hoặc số vạch trước và sau. Pin tụt nhiều so với quãng ngắn là dấu hiệu cần hỏi kỹ.
- **Để ý cú tụt đột ngột.** Phần trăm đang đều bỗng rơi một mạch ở mức thấp thường gợi ý pin đã yếu hoặc các cell không còn cân bằng.
- **Hỏi lịch sử sạc và số chu kỳ** nếu ứng dụng có hiển thị.
- **Xem sổ dịch vụ:** lần kiểm tra pin gần nhất, có thay cell hay thay pin không.
- **Đối chiếu số seri pin** với giấy tờ xe hoặc phiếu của hãng, phòng pin đã bị đổi.
- **Hỏi thời gian sạc từ mức thấp lên đầy** bằng bộ sạc gốc, rồi so với số trong sổ hướng dẫn.

Các dấu hiệu pin chai sau thời gian dùng dài được liệt kê trong bài [pin xe điện chai sau kỳ thuê dài](/xe-may/2026/10/05/pin-xe-dien-chai-sau-ky-thue-dai-dau-hieu-nhan-biet/).

## Giới hạn khi dùng SOC để suy ra chất lượng pin

SOC hữu ích để bạn theo dõi trong một lần chạy, nhưng có nhiều lý do không nên kết luận về chất lượng pin chỉ từ nó:

- **Một lần đọc không đủ.** SOC thay đổi theo nhiệt độ và tải. Sáng mùa đông Hà Nội, pin lạnh có thể cho quãng đường ngắn hơn hẳn trưa hè.
- **Hệ thống có thể vừa được hiệu chỉnh.** Sau khi xưởng cài lại phần mềm hoặc hiệu chỉnh, cách hiển thị có thể khác trước.
- **SOC không cho biết độ lệch giữa các cell.** Pin có cell yếu vẫn có thể báo đầy, rồi tụt nhanh khi gần cạn.
- **Quãng đường dự kiến trên màn hình là ước tính** theo cách bạn vừa chạy, không phải phép đo dung lượng.

Cách đánh giá thực tế là gom nhiều dấu hiệu: SOH có nguồn rõ, quãng chạy thử, lịch sử dịch vụ và tuổi pin. Quãng đường thực tế một lần sạc chịu tác động của nhiều yếu tố, xem thêm bài [quãng đường một lần sạc của xe máy điện](/xe-may/2026/09/27/quang-duong-mot-lan-sac-cua-xe-may-dien/).

## Bảng ghi nhanh khi đi xem xe

Mang theo điện thoại và ghi:

1. SOC lúc đến, SOC sau quãng chạy thử, quãng đường chạy thử.
2. SOH nếu có, kèm nguồn và ngày đọc.
3. Số chu kỳ sạc nếu ứng dụng hiển thị.
4. Số seri pin, năm sản xuất pin nếu có trên tem.
5. Lần kiểm tra pin gần nhất trong sổ dịch vụ.

Có bảng này, bạn so được nhiều xe với nhau và hỏi xưởng của hãng dễ hơn.

## Tóm tắt

- SOC là mức sạc còn lại; SOH là độ khỏe so với pin mới.
- "Pin 100%" là SOC, không chứng minh pin chưa chai.
- SOH chưa có chuẩn chung; luôn hỏi nguồn, ngày đọc và phương pháp.
- Tự kiểm bằng quãng chạy thử, cú tụt đột ngột, lịch sử dịch vụ và số seri pin.

Xem thêm trong mục [xe điện](/xe-may/xe-dien/) và chuyên mục [xe máy](/xe-may/). Muốn thử xe máy điện trước khi mua, gọi 0942 467 674 hoặc ghé 112 Nguyễn Văn Cừ, Bồ Đề, Long Biên.
