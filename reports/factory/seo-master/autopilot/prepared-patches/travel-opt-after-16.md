# Chuẩn bị rà lô OPTIMIZE tiếp theo

- **BLG-02608**: bản vá Cổ Loa loại chỉ dẫn lên cao tốc với xe máy (Điều 25, VBHN 55), sửa thành xã Đông Anh, ghép đền Thượng và giếng Ngọc cùng điểm dừng và xác minh nhà trưng bày ở thôn Chùa. Chưa áp dụng. Plan trên HEAD sạch.
- **BLG-01040**: [Bảo tàng chính thức](https://btlsqsvn.mod.gov.vn/gioi-thieu) xác nhận từ 11/2024 đón khách tại Km 6+500 Đại lộ Thăng Long, nay thuộc phường Xuân Phương. Địa chỉ 28A Điện Biên Phủ lặp trong meta và thân bài; không sửa trường khóa. Những đoạn sai địa điểm, cung đường và bãi ở Ba Đình cần xử lý nhất quán; không tự suy diễn giờ, tuyến làn hoặc giá gửi xe, không chia patch để né trần.
- **BLG-03478**: [Vườn Quốc gia Ba Vì](https://vuonquocgiabavi.com.vn/nha-tho-co-nhi-vien-lo-banh-my/) và [HanoiGo](https://hanoigo.hanoi.gov.vn/destination/vuon-quoc-gia-ba-vi) xác nhận nhà thờ cổ ở khoảng 800 m; cốt 400 là mốc khác. Title/meta và heading chứa cốt 400; ghi phần khóa xin chủ duyệt riêng, thử sửa nội dung trong ngưỡng nếu không tạo lời chỉ đường mâu thuẫn. Không tự khẳng định điểm gửi hoặc đoạn đi bộ mở.
- **BLG-04722**: [UBND phường Đồng Nguyên](https://dongnguyen.bacninh.gov.vn/news/-/details/64460/phuong-ong-nguyen-khat-vong-vuon-minh-tu-suc-manh-hoi-tu-11688002) xác nhận cách gọi hành chính bài đã đúng. Hạn chế sửa hành chính chỉ để thay chữ; rà phần thời điểm phân luồng cầu Đuống và hướng dẫn tới xưởng theo biển báo. Phân biệt thời điểm hợp long dự kiến với ngày thực tế cho phương tiện đi.

## Cụm pháp lý P2 theo nguồn chung

- Trong 87 TODO P2 còn 17 bài nồng độ cồn, 14 giấy tờ xe/cá nhân, 10 sức khỏe lái xe, 9 GPLX, 9 quy định giao thông, 8 bảo hiểm, 8 biển báo, 6 phạt nguội, 5 hỏi đáp và 1 xe 50cc. Rà theo cụm chứng cứ, không đóng hàng chưa đọc.
- GPLX: BLG-05621 đang lấy mốc 01/3/2027 cho phần thực hành trong hình, trong khi BLG-06190 phân biệt bài số 2 từ 01/01/2028. Đọc trực tiếp Điều 41 và Phụ lục I [TT108](https://vanban.chinhphu.vn/?docid=218725&pageid=27160), tách mốc lý thuyết và tình huống; xem thêm [Cổng Chính phủ](https://xaydungchinhsach.chinhphu.vn/nhung-diem-moi-trong-sat-hach-lai-xe-119260703113320777.htm). Không áp lịch đường trường ô tô cho mô tô.
- Căn cước: BLG-04602/04599/04608/05156 cùng đối chiếu Điều 56 VBHN 55, Luật 118 sửa Điều 33, Điều 11 NĐ282 và TT73. [NĐ320](https://vanban.chinhphu.vn/?docid=219189&pageid=27160) sửa NĐ69 từ 28/9/2026; ghi phạm vi thật, không mặc định mọi quy định căn cước/giấy tờ đã đổi.

Bản vá Cổ Loa: preview-only trên cây có lô 16 đang nghiệm thu cho kết quả đủ điều kiện 1/1; không sử dụng manifest preview để apply.
