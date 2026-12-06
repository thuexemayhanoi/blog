---
date: 2026-12-06 09:00:00 +0700
layout: post
title: "Honda RoadSync không hiện chỉ đường: kiểm tra 4 lớp kết nối"
author: "Nguyễn Tú"
description: "Honda RoadSync không hiện chỉ đường: kiểm tra xe có hỗ trợ, phiên bản app và hệ điều hành, quyền vị trí luôn cho phép, rồi kết nối Bluetooth với đồng hồ."
categories: [Kinh nghiệm]
lang: vi
tags: [honda roadsync không hiện chỉ đường, roadsync lỗi gps, roadsync không hiện ngã rẽ, honda roadsync xe máy, kết nối điện thoại xe honda]
permalink: /xe-may/2026/12/06/honda-roadsync-khong-hien-chi-duong-kiem-tra-4-lop-ket-noi/
parent_id: P-XE-MAY
child_id: C-XE-GA
article_id: BLG-06433
writer: W6
writer_session: s-claude-opus-w6
---

Đã nhập điểm đến trên điện thoại, đồng hồ TFT vẫn trống trơn, không có mũi tên rẽ nào: Honda RoadSync không hiện chỉ đường là tình huống nhiều người gặp trong tuần đầu dùng hệ thống. Chỉ đường của RoadSync đi qua bốn lớp: chiếc xe, ứng dụng trên điện thoại, quyền mà điện thoại cấp cho ứng dụng, và kết nối Bluetooth giữa điện thoại với đồng hồ. Bài này đi qua từng lớp theo thứ tự, để bạn biết nên sửa chỗ nào thay vì cài lại mọi thứ.

Thông tin dựa trên [trang câu hỏi thường gặp về Honda RoadSync](https://global.honda/en/voice-control-system/en-top/faq.html), [bài giới thiệu RoadSync của Honda ngày 25/3/2026](https://global.honda/en/motorcycle-aftersales/plusone/202603.html) và [sổ tay CB500 Hornet, NX500, CBR500R của Honda Việt Nam](https://cdn.honda.com.vn/motorbike-manual/October2026/1BQ3Dyy7RcwaMiKL0sIZ.pdf). Giao diện và tính năng có thể khác theo mẫu xe, phiên bản ứng dụng và hệ điều hành.

## Trước hết: mất hướng dẫn rẽ hay mất định vị?

**Mất hướng dẫn rẽ:** bản đồ trên điện thoại vẫn chạy đúng, chấm xanh vẫn đi theo xe, nhưng đồng hồ không hiện mũi tên. Lỗi nằm ở đường truyền từ ứng dụng sang xe, tức lớp 2, 3 hoặc 4 bên dưới.

**Mất định vị:** chính bản đồ trên điện thoại cũng đứng yên, nhảy lung tung hoặc báo không tìm thấy vị trí. Theo Honda, RoadSync dùng Google Maps trên Android và dịch vụ dẫn đường của HERE Technologies trên iOS; vị trí lấy từ điện thoại. Khi định vị của điện thoại sai, đồng hồ cũng không có gì đúng để hiển thị. Ở Hà Nội, hầm chui, hầm gửi xe trung tâm thương mại và đoạn phố nhiều nhà cao tầng là nơi định vị hay chập chờn.

Cách phân biệt: dừng xe ở chỗ an toàn, mở bản đồ trên điện thoại. Chấm vị trí đúng thì kiểm tra kết nối; sai thì xử lý định vị trước.

## Lớp 1: xe có hỗ trợ RoadSync và hiển thị chỉ đường không

- Honda cho biết chỉ đường dạng mũi tên rẽ hiển thị trên các mẫu có **đồng hồ TFT**.
- Sổ tay CB500 Hornet, NX500, CBR500R do Honda Việt Nam phát hành ghi mục Honda RoadSync "ngoại trừ" một số loại xe, trong đó có các loại mang ký hiệu V. Vì vậy, cùng tên mẫu xe, bản bán ở thị trường khác có RoadSync chưa chắc bản bạn đang đi cũng có.
- [Honda Việt Nam công bố CBR650R và CB650R phiên bản 2026](https://www.honda.com.vn/xe-may/tin-tuc/honda-viet-nam-gioi-thieu-phien-ban-moi-cac-mau-xe-cbr650r-cb650r-nx500-cb500-hornet-cbr500r) lần đầu có Honda RoadSync, với màn hình TFT 5 inch.
- SH160i dùng ứng dụng My Honda+ để xem thông tin xe, không phải RoadSync, nên không có chỉ đường trên đồng hồ.
- Honda RoadSync Duo là ứng dụng khác, dành cho xe điện như CUV e:.

Mở sổ hướng dẫn đúng phiên bản xe, tìm mục Honda RoadSync. Nếu sổ không có mục này, mọi bước bên dưới đều không giải quyết được.

## Lớp 2: phiên bản ứng dụng và hệ điều hành

Theo trang câu hỏi thường gặp, RoadSync hỗ trợ 5 phiên bản Android mới nhất và 3 phiên bản iOS mới nhất, điện thoại cần Bluetooth từ 4.2 trở lên, và cần tài khoản Google hoặc Apple ID. Sổ tay Honda Việt Nam cũng lưu ý một số điện thoại có thể không tương thích.

Việc cần làm:

1. Cập nhật ứng dụng Honda RoadSync lên bản mới nhất trong kho ứng dụng.
2. Kiểm tra điện thoại có nằm trong dải hệ điều hành được hỗ trợ.
3. Sau mỗi lần cập nhật hệ điều hành, thử lại chỉ đường trước chuyến đi dài.

## Lớp 3: quyền vị trí và quyền chạy nền

Đây là lớp hay bị bỏ sót nhất. Honda giải thích quyền vị trí phải đặt ở mức **luôn cho phép**, vì ứng dụng chạy nền khi điện thoại đã khóa màn hình. Nếu chỉ cho phép "khi đang dùng ứng dụng", bỏ điện thoại vào túi là chỉ đường có thể dừng.

Với Android, Honda hướng dẫn thêm khi chỉ đường báo lỗi:

- Trong cài đặt của Google Maps, bật toàn bộ thông báo.
- Đặt chế độ pin của Google Maps là **không hạn chế**.
- Cho phép dữ liệu nền.
- Khởi động lại điện thoại.

Chế độ tiết kiệm pin, chế độ tự khởi chạy trên một số dòng máy cũng có thể chặn ứng dụng. RoadSync cần mạng để tìm đường; khi ứng dụng báo không có mạng, các chức năng cần internet sẽ không chạy.

## Lớp 4: kết nối giữa điện thoại và đồng hồ

Sổ tay Honda Việt Nam ghi các điểm sau:

- Phạm vi kết nối khoảng **1 mét** quanh xe. Không kết nối được thì đổi chỗ để điện thoại.
- Chỉ kết nối được **một điện thoại** mỗi lần. Muốn dùng máy khác, phải đặt lại dữ liệu ghép đôi trong menu BLUETOOTH PAIRING RESET.
- Kết nối có thể ngắt tạm khi khởi động động cơ; đây không phải sự cố, điện thoại sẽ kết nối lại sau khi máy nổ.
- Kiểm tra biểu tượng trạng thái Bluetooth trên đồng hồ có sáng hay không.

Honda khuyên ghép đôi bằng ứng dụng, không ghép trực tiếp trong phần Bluetooth của điện thoại. Với iPhone, nếu từng ghép sai, chọn quên thiết bị trước rồi ghép lại qua ứng dụng. Đồng hồ cũng có màn hình riêng cho RoadSync; nếu đang ở màn hình thông thường, dùng thao tác chuyển sang màn hình RoadSync theo sổ tay mẫu xe của bạn.

## Bảng tự kiểm tra khi Honda RoadSync không hiện chỉ đường

| Hiện tượng | Lớp nghi ngờ | Việc nên làm |
|---|---|---|
| Sổ tay không có mục RoadSync | Lớp 1 | Hỏi đại lý về đúng phiên bản xe |
| Bản đồ điện thoại sai vị trí | Định vị điện thoại | Ra chỗ thoáng, bật lại định vị |
| Bản đồ đúng, đồng hồ trống | Lớp 3 hoặc 4 | Kiểm tra quyền "luôn cho phép", biểu tượng Bluetooth |
| Chạy được rồi mất khi khóa màn hình | Lớp 3 | Tắt hạn chế pin cho ứng dụng |
| Lỗi sau khi cập nhật điện thoại | Lớp 2 | Cập nhật ứng dụng, thử lại |
| Đổi điện thoại mới không kết nối | Lớp 4 | Đặt lại ghép đôi trên xe |

## Khi đi trong phố Hà Nội

Mọi thao tác ghép đôi và cài đặt nên làm khi đã dừng xe ở nơi an toàn; sổ tay Honda yêu cầu như vậy. Honda cũng nhắc chỉ dẫn của hệ thống có giới hạn, người lái phải đối chiếu với đường thực tế, biển báo và đèn tín hiệu. Về phố cấm và đường một chiều, xem bài [dùng Google Maps chỉ đường cho xe máy ở Hà Nội](/thue-xe/2026/10/14/dung-google-maps-chi-duong-cho-xe-may-o-ha-noi-che-do-xe-hai-banh-duong-mot-chie/). Muốn nghe chỉ đường bằng giọng nói, RoadSync cần tai nghe; trước khi đeo, xem bài [đeo tai nghe nghe chỉ đường khi chạy xe máy ở Hà Nội](/an-toan-phap-ly/2026/10/16/deo-tai-nghe-mo-loa-bluetooth-nghe-chi-duong-khi-chay-xe-may-o-ha-noi-luat-cam-t/).

## Tóm tắt

- Tách hai lỗi: đồng hồ không có mũi tên, hay điện thoại mất định vị.
- Lớp 1: xem sổ tay đúng phiên bản có mục RoadSync không.
- Lớp 2: ứng dụng mới nhất, hệ điều hành trong dải được hỗ trợ.
- Lớp 3: quyền vị trí luôn cho phép, không hạn chế pin, có mạng.
- Lớp 4: điện thoại trong khoảng 1 mét, chỉ một máy mỗi lần, ghép qua ứng dụng.

Xem thêm trong mục [xe tay ga](/xe-may/xe-ga/) và chuyên mục [xe máy](/xe-may/). Cần thuê xe máy đi lại trong Hà Nội, gọi 0942 467 674 hoặc ghé 112 Nguyễn Văn Cừ, Bồ Đề, Long Biên.
