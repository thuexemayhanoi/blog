# Backlog sau PR #235

- Base `259cc223386dee50401a4ae116f862feb7c5c090`.
- Đối soát đủ 54 mục, gồm 44 hạng mục và 10 legacy REVIEW.
- 22 thân bài + 1 meta an toàn BLG-05025 đã sửa và verify dùng công cụ chuẩn; trạng thái theo từng mục: {'BLOCKED_SCOPE': 16, 'BODY_PASS_OWNER_BLOCKED': 4, 'QA_PASS': 19, 'META_PASS_OWNER_TITLE_BLOCKED': 1, 'KEEP_POLICY': 4, 'BLOCKED_REVIEW_TOOL': 10}.
- **Chưa nghiệm thu production hoặc đóng checkpoint.**
- Giữ nguyên các trường khóa khác, homepage, URL, canonical, workflow và quyền. Không mở 10K.
- Bảng giá mới đã xác nhận được lưu dưới dạng tham chiếu, không thay pricing.yml vì cùng nguồn hiển thị trên homepage EN/VI.

[Đối soát mức giá và chính sách](facts.md) · [Trường khóa cần duyệt](owner-fields.md) · [Lỗi cốt lõi và nguồn](core.md) · [Intent gần trùng](duplicate-intent.md) · [Legacy REVIEW](legacy.md)

## QA độc lập bổ sung

- BLG-01888: không coi vé gửi là quyền đỗ; phân biệt điều kiện dừng ngắn với việc đỗ xe.
- BLG-02125: bỏ hướng dẫn nhìn đồng hồ lúc chạy để suy số, làm rõ kiểm tra khi đã dừng và tách đoạn có hai liên kết.
- BLG-02393: tách hai liên kết hiện có thành hai đoạn, không đổi đích.
- BLG-05025: chủ duyệt riêng title/meta an toàn, giữ URL. Meta diễn đạt cùng hướng dẫn an toàn và giữ cụm từ khóa để qua canonical QA. Title vẫn nguyên vì cổng chuẩn từ chối FRONT_MATTER_CHANGED; không lách, không đổi permalink/canonical. Bản meta đã ghi và verify byte-exact trong lô 05025-meta.
- Giữ 22 mốc `dateModified` cũ ngoài phạm vi mà trình sinh đề xuất cập nhật vì hồ sơ từ trước; không re-date bài đã nghiệm thu. Bản chỉ sửa meta không đổi ngày sửa thân bài.
- Bản chấm độc lập nội dung và bản dựng phải được đối chiếu trước khi merge. Không đánh dấu production PASS từ kết quả cục bộ.
