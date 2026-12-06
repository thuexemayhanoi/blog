---
date: 2026-12-06 09:00:00 +0700
layout: post
title: "Cách đọc mức tiêu hao nhiên liệu trong Yamaha Y-Connect"
author: "Nguyễn Tú"
description: "Y Connect báo tiêu hao nhiên liệu theo ngày, tháng, năm nhưng chỉ tính quãng có kết nối. Cách đọc đơn vị, lúc dữ liệu đồng bộ và tự kiểm bằng hai lần đổ đầy."
categories: [Kinh nghiệm]
lang: vi
tags: [y connect báo tiêu hao nhiên liệu, fuel consumption y-connect, theo dõi nhiên liệu yamaha, nvx tiêu hao xăng, đo mức tiêu thụ xăng xe ga]
permalink: /xe-may/2026/12/06/cach-doc-muc-tieu-hao-nhien-lieu-trong-yamaha-yconnect/
parent_id: P-XE-MAY
child_id: C-XE-GA
article_id: BLG-06436
writer: W6
writer_session: s-claude-opus-w6
---

Mở Y-Connect sau một tuần chạy phố Hà Nội, thấy con số tiêu hao nhiên liệu khác hẳn mức bạn tự tính từ hóa đơn đổ xăng, nên tin bên nào? Y Connect báo tiêu hao nhiên liệu dựa trên dữ liệu xe gửi lên khi có kết nối, nên nó có những giới hạn riêng. Bài này giải thích cách đọc màn hình nhiên liệu, khi nào số liệu được cập nhật, và cách tự kiểm bằng phép tính đổ đầy bình để biết con số trên ứng dụng lệch bao nhiêu.

Nguồn: [trang nhiên liệu của Y-Connect trên web Yamaha toàn cầu](https://global.yamaha-motor.com/business/mc/connectivity/yconnect/iceg/fuel), [lưu ý sử dụng Y-Connect](https://global.yamaha-motor.com/business/mc/connectivity/yconnect/yrc.html), [trang Y-Connect của Yamaha Nhật Bản](https://www.yamaha-motor.co.jp/mc/lineup/y-connect/) và [hướng dẫn Y-Connect của Yamaha Ấn Độ](https://www.yamaha-motor-india.com/download/Y-Connect-User-guide.pdf). Giao diện có thể khác theo phiên bản ứng dụng.

## Y Connect báo tiêu hao nhiên liệu theo ngày, tháng, năm

Theo Yamaha, màn hình nhiên liệu cho xem mức tiêu hao theo ngày, theo tháng hoặc theo năm. Ngoài ra, màn hình Revs Dashboard trên điện thoại hiển thị tình trạng lái tiết kiệm và mức tiêu hao tức thời trong lúc chạy.

Ba điều Yamaha ghi rõ cần nhớ trước khi đọc:

1. **Chỉ quãng đường có kết nối mới được tính.** Hôm nào quên mở ứng dụng hoặc điện thoại mất kết nối giữa đường, quãng đó không có trong số liệu.
2. **Dữ liệu được tải lên mỗi lần ứng dụng kết nối,** và có thể mất một lúc mới hiện ra.
3. **Con số dùng mẫu dữ liệu thu được** và có thể thay đổi theo điều kiện sử dụng.

Thêm một lưu ý về ảnh minh họa: trang của Yamaha Nhật Bản ghi rõ con số trong ảnh mẫu là mức tiêu hao theo chu trình thử WMTC của NMAX125 đời 2021. Ảnh quảng cáo không phải số liệu xe bạn sẽ đạt.

## Đọc đúng đơn vị trước khi so

Mức tiêu hao có hai cách ghi phổ biến, ngược chiều nhau:

- **km/lít:** số km chạy được trên một lít. Càng **cao** càng tiết kiệm.
- **lít/100 km:** số lít cần cho 100 km. Càng **thấp** càng tiết kiệm.

Đọc nhãn đơn vị ngay cạnh con số trên ứng dụng. Muốn đổi, lấy 100 chia cho số km/lít. Ví dụ 40 km/lít tương đương 2,5 lít/100 km. Nhầm đơn vị là lý do phổ biến khiến người dùng tưởng ứng dụng "báo sai gấp mười lần".

## Khi nào số liệu được cập nhật

Vì dữ liệu chỉ tải lên khi ứng dụng kết nối, bạn có thể thấy số của hôm nay chưa đổi dù đã chạy cả buổi sáng. Hướng dẫn của Yamaha Ấn Độ cho biết việc tính toán cần mạng, Bluetooth và định vị hoạt động tốt.

Để số liệu đủ hơn:

- Mở ứng dụng và để nó kết nối trước khi khởi hành.
- Tắt chế độ tiết kiệm pin cho Y-Connect; Yamaha lưu ý chế độ này có thể làm mất kết nối.
- Nếu xe có hai người dùng, nhớ rằng mỗi máy chỉ tính quãng nó đã kết nối.

## Tự kiểm bằng phép tính đổ đầy bình

Cách đối chiếu đơn giản và đủ tin cậy là đo qua hai lần đổ đầy:

1. Đổ đầy bình ở một cây xăng quen, đặt lại đồng hồ hành trình về 0.
2. Chạy bình thường vài ngày, càng nhiều km càng chính xác.
3. Đổ đầy lại ở cùng cây, cùng cách đổ; ghi số lít trên hóa đơn và số km trên đồng hồ hành trình.
4. Tính: số lít chia số km rồi nhân 100 ra lít/100 km; hoặc số km chia số lít ra km/lít.

| Ví dụ minh họa | Giá trị |
|---|---|
| Quãng đường giữa hai lần đổ đầy | 120 km |
| Số lít đổ lần hai | 3,1 lít |
| Lít/100 km | khoảng 2,6 |
| km/lít | khoảng 38,7 |

Các con số trong bảng chỉ để minh họa phép tính, không phải mức tiêu hao của một mẫu xe cụ thể. Cách đo chi tiết hơn có trong bài [tự đo mức tiêu thụ qua hai lần đổ đầy](/xe-may/2026/12/03/honda-click-co-hao-xang-khong-muc-tieu-thu-nha-san-xuat-cong-bo-cach-tu-do-qua-h/).

## Vì sao ứng dụng lệch phép tính tay

- **Quãng không kết nối bị bỏ sót,** trong khi hóa đơn xăng tính cả.
- **Số km trong ứng dụng có thể khác đồng hồ.** Yamaha Ấn Độ ghi số km trong ứng dụng lấy từ thông tin ECU nên có thể khác đồng hồ xe, và cho phép sửa.
- **Đổ đầy không đều tay:** vòi ngắt sớm hoặc muộn làm lệch vài trăm mililit, quãng ngắn thì sai số lớn.
- **Điều kiện chạy khác nhau:** phố tắc, chở người, nổ máy chờ lâu đều làm tiêu hao tăng.

Nếu chênh lệch nhỏ và ổn định, cứ dùng ứng dụng để theo dõi xu hướng. Nếu chênh lớn và thất thường, tin phép tính đổ đầy hơn.

## Dùng con số để làm gì

Giá trị lớn nhất của biểu đồ theo tháng là phát hiện thay đổi. Mức tiêu hao tăng dần trong khi cách đi không đổi là lúc nên kiểm tra áp suất lốp, lọc gió, nhớt máy và lịch bảo dưỡng. Kim xăng tụt nhanh bất thường lại là chuyện khác, xem bài [kim xăng báo sai hoặc tụt nhanh](/xe-may/2026/10/15/kim-xang-tren-dong-ho-xe-may-bao-sai-hoac-tut-nhanh-phao-xang-cach-uoc-luong-va/).

## Câu hỏi hay gặp

**Cả ngày chạy xe mà màn hình nhiên liệu vẫn trống?** Thường do hôm đó điện thoại không kết nối với xe, hoặc dữ liệu chưa tải lên. Mở ứng dụng khi xe đang bật khóa điện, chờ kết nối rồi xem lại sau ít phút.

**Có nên so mức tiêu hao của mình với người khác trong ứng dụng?** Y-Connect có tính năng so quãng đường và kết quả lái tiết kiệm giữa những người dùng. Mỗi người chạy đường khác, chở nặng nhẹ khác, nên chỉ coi đó là tham khảo vui, không phải thước đo xe tốt hay xấu.

## Tóm tắt

- Y-Connect cho xem tiêu hao theo ngày, tháng, năm, nhưng chỉ tính quãng có kết nối.
- Dữ liệu tải lên khi ứng dụng kết nối, có thể chậm.
- Đọc kỹ đơn vị: km/lít cao là tốt, lít/100 km thấp là tốt.
- Tự kiểm bằng hai lần đổ đầy; dùng ứng dụng để theo dõi xu hướng.

Xem thêm trong mục [xe tay ga](/xe-may/xe-ga/) và chuyên mục [xe máy](/xe-may/). Cần thuê xe tay ga tiết kiệm xăng để đi làm ở Hà Nội, gọi 0942 467 674 hoặc ghé 112 Nguyễn Văn Cừ, Bồ Đề, Long Biên.
