# ISS-08 · Ba bài legacy còn 0 liên kết trong thân bài

Đọc HTML Jekyll lô 15 (chỉ khung bài, không tính menu, mục lục tự trỏ hoặc bài liên quan): 194 ứng viên lịch sử, 191 đã có liên kết thật và ba bài không có. Tệp matrix gán mã BLG-00001/00002/00003; trạng thái EXISTING, không có evidence data/qa. 18/18 link trước đó của L2E vẫn render. Không suy rộng kết quả sang nhóm 466 lịch sử chưa đối chiếu.

Đề xuất bọc một anchor có sẵn cho mỗi bài, không sửa nội dung khác: lần lượt sang hub điểm đến, thủ tục thuê và xe 50cc. `scripts/seo/check-link-patch.py` dry run PASS 3/3 với build lô 15; **chưa apply**. Tại HEAD mới chạy lại dry run trên bản dựng đã kiểm, dùng `--apply` và backup chuẩn của công cụ, sau đó kiểm từng đích trong body render. Tiếp tục đối soát các URL chưa được tính; không thêm link cho bài PUBLISHED nếu không có cổng bảo vệ evidence.
