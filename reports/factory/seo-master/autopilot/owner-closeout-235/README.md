# Backlog sau PR #235

- Base `259cc223386dee50401a4ae116f862feb7c5c090`.
- Đối soát đủ 54 mục, gồm 44 hạng mục và 10 legacy REVIEW.
- 22 thân bài đã sửa và verify dùng công cụ chuẩn; trạng thái theo từng mục: {'BLOCKED_SCOPE': 17, 'BODY_PASS_OWNER_BLOCKED': 4, 'QA_PASS': 19, 'KEEP_POLICY': 4, 'BLOCKED_REVIEW_TOOL': 10}.
- **Chưa nghiệm thu production hoặc đóng checkpoint.**
- Giữ nguyên trường khóa, homepage, URL, canonical, workflow và quyền. Không mở 10K.
- Bảng giá mới đã xác nhận được lưu dưới dạng tham chiếu, không thay pricing.yml vì cùng nguồn hiển thị trên homepage EN/VI.

[Đối soát mức giá và chính sách](facts.md) · [Trường khóa cần duyệt](owner-fields.md) · [Lỗi cốt lõi và nguồn](core.md) · [Intent gần trùng](duplicate-intent.md) · [Legacy REVIEW](legacy.md)

## QA độc lập bổ sung

- BLG-01888: không coi vé gửi là quyền đỗ; phân biệt điều kiện dừng ngắn với việc đỗ xe.
- BLG-02125: bỏ hướng dẫn nhìn đồng hồ lúc chạy để suy số, làm rõ kiểm tra khi đã dừng và tách đoạn có hai liên kết.
- BLG-02393: tách hai liên kết hiện có thành hai đoạn, không đổi đích.
- Dữ liệu ngày sửa: chỉ đổi các ID thực sự sửa trong lô này. Giữ nguyên 22 mốc `dateModified` ngoài phạm vi mà trình sinh đang đề xuất cập nhật vì hồ sơ cũ; đây là chênh lệch thừa kế, không đánh lại ngày bài cũ trong đợt này.
- Bản chấm độc lập nội dung và bản dựng phải được đối chiếu trước khi merge. Không đánh dấu production PASS từ kết quả cục bộ.
