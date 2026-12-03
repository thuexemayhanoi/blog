# Phương án BLG-04583 đã thử canonical ở bản làm việc riêng

Gốc `836ea9bef55b6976f80008538ad0cbab777a459c` của backup `revise-20261203-legal-high-02`, lúc lô 13 đã tách BLG-04610 sang chứng cứ riêng. Khi sửa cần giữ toàn PR không trùng backup cho cùng ID. Nếu backup lô high-02 chỉ còn một entry, tránh sửa thành JSON rỗng: đánh giá thay thế backup đó một cách minh bạch hoặc tái tạo từ gốc với batch ID cũ, kiểm tất cả chứng cứ.

[QCVN 41:2024 Điều 26](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2024/11/43387/53148-1-20241359-136051-2024-tt-bgtvt.pdf#page=26); [Công báo Phụ lục F](https://congbao.chinhphu.vn/tai-ve-van-ban-so-51-2024-tt-bgtvt-43387-53152?format=pdf#page=72). S.501 báo chiều dài, S.502 báo khoảng cách, S.503 hướng tác dụng. Đừng suy đoán theo quang cảnh hoặc diễn dịch số mét thành tốc độ. Kiểm thêm hình F.3b nếu cập nhật cách giải thích mũi tên; bản vá hiện chỉ sửa ngộ nhận nhận diện và tốc độ.

Đã chạy canonical plan/apply/verify 1/1 từ đúng gốc, giữ batch ID cũ và tạo lại backup chứa duy nhất BLG-04583. Chưa chép bài/canonical proof vào PR.

Đã nhập bản vá qua canonical lô 14; xem [kết quả và bằng chứng](../p1-legal-road-14-2026-12-04.md). Không chạy lại các đề xuất này nếu không có hồi quy.
