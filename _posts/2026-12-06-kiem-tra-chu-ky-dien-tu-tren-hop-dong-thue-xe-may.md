---
date: 2026-12-06 09:00:00 +0700
layout: post
title: "Kiểm tra chữ ký điện tử trên hợp đồng thuê xe máy"
author: "Nguyễn Tú"
description: "Xác thực chữ ký điện tử hợp đồng thuê xe máy: phân biệt chữ ký số với ảnh chữ ký, mở bảng chữ ký trong file PDF, dùng công cụ NEAC và lưu bản gốc đúng cách."
categories: [Kinh nghiệm]
lang: vi
tags: [xác thực chữ ký điện tử hợp đồng thuê xe máy, hợp đồng thuê xe điện tử, kiểm tra tài liệu PDF đã ký, chữ ký số hợp đồng thuê xe]
permalink: /thue-xe/2026/12/06/kiem-tra-chu-ky-dien-tu-tren-hop-dong-thue-xe-may/
parent_id: P-THUE-XE
child_id: C-THUE-THU-TUC
article_id: BLG-06424
writer: W6
writer_session: s-claude-opus-w6
---

Thuê xe theo tháng ở Hà Nội, nhiều người nhận hợp đồng dạng file PDF qua email hoặc Zalo, kèm dòng "đã ký điện tử". Trước khi coi đó là bản chính để giữ, bạn nên tự xác thực chữ ký điện tử hợp đồng thuê xe máy: chữ ký đó là chữ ký số có chứng thư, hay chỉ là ảnh chữ ký dán vào file. Bài này giải thích hai loại theo luật hiện hành, cách mở bảng chữ ký trên máy tính, cách dùng công cụ kiểm tra của Nhà nước và cách lưu bản gốc để không tự làm hỏng chữ ký.

Nguồn: [Luật Giao dịch điện tử 20/2023/QH15, văn bản hợp nhất 2026](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/36-vbhn-vpqh.pdf), [Nghị định 23/2025/NĐ-CP về chữ ký điện tử và dịch vụ tin cậy](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/02/23-cp.signed.pdf) và [trang Trung tâm Chứng thực điện tử quốc gia (NEAC)](https://neac.gov.vn/vi). Đây là thông tin tham khảo, không thay tư vấn pháp lý.

## Chữ ký điện tử và chữ ký số khác nhau ở đâu

Luật Giao dịch điện tử dùng "chữ ký điện tử" làm khái niệm rộng. Một ảnh chữ ký chèn vào PDF, một lần bấm "Đồng ý" kèm mã OTP, hay một chữ ký vẽ bằng ngón tay trên màn hình đều có thể được xem là hình thức xác nhận bằng phương tiện điện tử. Chữ ký số là một loại chữ ký điện tử đáp ứng thêm các yêu cầu chặt hơn tại Điều 22, trong đó có hai điểm người thuê xe kiểm tra được:

- **Mọi thay đổi sau thời điểm ký đều có thể bị phát hiện.** Sửa một chữ trong file đã ký, phần mềm sẽ báo chữ ký không còn hợp lệ.
- **Phải được bảo đảm bởi chứng thư chữ ký số** của tổ chức cung cấp dịch vụ chứng thực. Chứng thư ghi tên người hoặc doanh nghiệp ký, tổ chức cấp và thời hạn.

Điều 23 nêu chữ ký điện tử không bị phủ nhận giá trị pháp lý chỉ vì ở dạng điện tử, và chữ ký số có giá trị pháp lý tương đương chữ ký của cá nhân đó trên văn bản giấy. Ảnh chữ ký không vô giá trị, nhưng khi tranh chấp, chữ ký số dễ chứng minh hơn.

## Xác thực chữ ký điện tử hợp đồng thuê xe máy: ba lớp kiểm tra

Với một file hợp đồng nhận được, hãy kiểm theo thứ tự:

1. **File có chữ ký số thật không**, hay chỉ có hình chữ ký. Hình chữ ký là ảnh; chữ ký số là dữ liệu gắn vào file, hiện trong bảng chữ ký của phần mềm đọc PDF.
2. **Chữ ký còn nguyên vẹn không**: nội dung có bị sửa sau khi ký.
3. **Ai đã ký và chứng thư còn hiệu lực vào lúc ký không**: tên trong chứng thư có khớp với cửa hàng hoặc người ký ghi trong hợp đồng.

Nghị định 23/2025/NĐ-CP yêu cầu bên nhận kiểm tra trạng thái chứng thư tại thời điểm ký và sự khớp giữa chữ ký với chứng thư. Người thuê xe chỉ cần đọc đúng kết quả phần mềm trả về.

## Mở bảng chữ ký trong phần mềm đọc PDF

Nhiều ứng dụng xem PDF trên điện thoại chỉ hiển thị hình, không đọc dữ liệu chữ ký. Nên mở file trên máy tính bằng phần mềm đọc PDF có chức năng kiểm tra chữ ký:

- Mở file, tìm thanh thông báo ở đầu tài liệu hoặc biểu tượng bảng chữ ký ở cột bên.
- Bấm vào từng chữ ký để xem chi tiết: tên người ký, thời điểm ký, tổ chức cấp chứng thư, tài liệu có bị sửa sau khi ký không.
- Nếu phần mềm báo hiệu lực "chưa xác định", nguyên nhân thường là phần mềm chưa tin cậy tổ chức cấp chứng thư trong nước, không có nghĩa chữ ký giả. Khi đó chuyển sang công cụ của NEAC ở mục dưới.
- Nếu phần mềm báo tài liệu đã bị thay đổi sau khi ký, đừng dùng file đó làm bản lưu.

Không tìm thấy bảng chữ ký nào, chỉ thấy hình chữ ký ở cuối trang, thì file không có chữ ký số.

## Dùng công cụ kiểm tra văn bản ký số của NEAC

Trang chủ của Trung tâm Chứng thực điện tử quốc gia, thuộc Bộ Khoa học và Công nghệ, có mục "Kiểm tra văn bản ký số" cho file PDF và XML. Cách làm chung:

1. Vào trang NEAC từ đường dẫn chính thức ở phần nguồn, không bấm đường dẫn lạ gửi qua tin nhắn.
2. Chọn mục kiểm tra văn bản ký số, tải file hợp đồng lên.
3. Đọc kết quả: chữ ký hợp lệ hay không, chứng thư do tổ chức nào cấp, còn hiệu lực tại thời điểm ký không.

Hợp đồng có số căn cước và địa chỉ của bạn, nên chỉ tải lên trang chính thức.

## Khi hợp đồng chỉ có ảnh chữ ký hoặc nút "Đồng ý"

Cửa hàng nhỏ thường không dùng chữ ký số mà gửi file có ảnh chữ ký, hoặc cho khách bấm xác nhận trong một biểu mẫu. Cách này vẫn là một hình thức thỏa thuận, nhưng bạn nên tự giữ thêm bằng chứng:

- Tin nhắn gửi file, có ngày giờ và tên tài khoản cửa hàng.
- Email hoặc tin nhắn xác nhận sau khi bạn bấm đồng ý, nếu có.

Những việc cần kiểm tra trước khi ký trên điện thoại, và cách lưu bản đã ký cho khỏi mất, có trong bài [ký hợp đồng thuê xe máy online qua điện thoại](/thue-xe/2026/10/14/ky-hop-dong-thue-xe-may-online-qua-dien-thoai-luu-ban-nao-va-kiem-tra-nhung-gi/). Hợp đồng thuê xe có cần công chứng không thì xem bài [hợp đồng thuê xe máy có cần công chứng](/thue-xe/2026/10/07/hop-dong-thue-xe-may-co-can-cong-chung-khong/).

## Dấu hiệu nên hỏi lại cửa hàng

- Tên trong chứng thư khác tên cửa hàng hoặc người ký ghi trong hợp đồng.
- Phần mềm báo tài liệu bị sửa sau khi ký.
- Chứng thư đã hết hạn hoặc bị thu hồi trước thời điểm ký.
- Nội dung file nhận được khác bản bạn đã đọc trước khi đồng ý: giá thuê, tiền cọc, ngày trả xe.
- File gửi qua Zalo dưới dạng ảnh chụp màn hình thay vì file PDF gốc.

Hỏi bằng tin nhắn để có dấu vết. Nếu thông tin trong hợp đồng sai, cách đề nghị sửa có trong bài [hợp đồng thuê xe máy ghi sai thông tin](/hoi-dap/2026/10/11/hop-dong-thue-xe-may-ghi-sai-thong-tin-cach-de-nghi-sua-truoc-va-sau-khi-ky/).

## Lưu bản gốc mà không làm hỏng chữ ký

Chữ ký số gắn với từng byte của file. Những thao tác tưởng vô hại có thể làm mất hoặc làm hỏng chữ ký:

- **In ra PDF hoặc "lưu thành" file mới**: bản mới thường không còn chữ ký số.
- **Ghi chú, tô đậm, ký thêm** rồi lưu đè lên file gốc: phần mềm có thể báo tài liệu đã thay đổi.
- **Chụp màn hình**: chỉ còn hình, không còn dữ liệu chữ ký.

Giữ nguyên file gốc ở hai nơi, như email và thư mục lưu trữ đám mây, đặt tên theo ngày ký và biển số. Muốn ghi chú, tạo bản sao riêng.

## Tóm tắt

- Chữ ký số là loại chữ ký điện tử có chứng thư và phát hiện được mọi thay đổi sau khi ký.
- Mở file trên máy tính, xem bảng chữ ký: ai ký, lúc nào, file có bị sửa không.
- Hiệu lực "chưa xác định" thì kiểm thêm bằng công cụ của NEAC.
- Hợp đồng chỉ có ảnh chữ ký vẫn là thỏa thuận, nhưng nên giữ thêm tin nhắn, email làm bằng chứng.
- Giữ nguyên file gốc, không in lại, không lưu đè.

Xem thêm trong mục [thủ tục thuê xe](/thue-xe/thu-tuc/) và chuyên mục [thuê xe](/thue-xe/). Cần thuê xe máy đi lại trong Hà Nội, gọi 0942 467 674 hoặc ghé 112 Nguyễn Văn Cừ, Bồ Đề, Long Biên.
