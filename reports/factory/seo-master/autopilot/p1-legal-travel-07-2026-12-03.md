# Lô P1 pháp lý, điểm đến và thao tác xe · 03/12/2026

PARTIAL_BLOCKED; điểm khôi phục 3ef2f9fb3c34a032439634aca4269ae2ea6e36bf và sao lưu reports/qa-audit/revise/20261203-p1-legal-travel-07.json.

7 bài hiện có sửa qua công cụ chuẩn và chấm lại độc lập; giữ nguyên title/meta/homepage/URL. Không tăng số liên kết trong các bài sửa; đối chiếu 18/18 liên kết L2E đã có. B02 tái lập khớp 29 QA cũ, 1 TODO (BLG-05025); 124 ID rà trùng trước không cộng thêm. Phân biệt BLG-01040 (đường/gửi xe) với BLG-01041 (lịch nửa ngày). Còn 167 TODO (P1 80, P2 87) và 12 BLOCKED.

- **BLG-01041**: Đúng địa chỉ Xuân Phương và giờ công bố; phân biệt lịch tham quan nửa ngày với bài gửi xe. Nguồn: https://btlsqsvn.mod.gov.vn/ ; https://btlsqsvn.mod.gov.vn/tham-quan
- **BLG-01241**: Chốt lối đến phố Hoàng Hoa Thám gần Ngọc Hà; bỏ bãi xe không có bằng chứng, chỉ gửi ở điểm hợp lệ đang mở. Nguồn: https://congbothongtindn.sotaichinh.hanoi.gov.vn/thongtindoanhnghiep/files/baocao/1684479806bckt2022.pdf#page=13 ; https://hanoi.gov.vn/chi-dao-cua-ubnd-thanh-pho-ha-noi/bao-dam-an-ninh-trat-tu-phuc-vu-nhan-dan-va-khach-quoc-te-vao-lang-vieng-chu-tich-ho-chi-minh-4260429215200918.htm
- **BLG-03239**: Đối chiếu bốn số tiến theo sổ tay Honda, tránh về số khi còn quá nhanh; không khuyên rà phanh đồng thời với ga. Nguồn: https://2rom-prd-data.hondamotopub.com/om/HVN/Wave%20Alpha/2021/Wave%20Alpha_4FK89A200_0.pdf#page=34 ; https://www.honda.com.vn/xe-may/san-pham/wave-alpha-110?version=5
- **BLG-03979**: Không mặc định cầu Long Biên mở theo cả hai chiều; tra phân luồng, khu hạn chế và điểm gửi thực tế. Nguồn: https://hanoi.gov.vn/tin-so-nganh/ha-noi-dieu-chinh-lui-thoi-gian-cam-xe-qua-cau-long-bien-4251029213404369.htm ; https://sotnmt.hanoi.gov.vn/index.php/tin-t-c/moi-tru-ng/21856-ha-n-i-cong-b-d-an-vung-phat-th-i-th-p-trong-vanh-dai-1-thanh-ph-ha-n-i-thi-di-m-t-ngay-01-7-2027
- **BLG-05002**: Dùng mức tham khảo 50cc theo ngày; thuê dài kỳ hỏi riêng. Bỏ suy luận nhiên liệu, giới hạn theo sổ tay xe và làm rõ tình huống Điều 18(7). Nguồn: https://thuexemaynguyentu.com/bo-suu-tap/bang-gia/ ; https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/55-vbhn-vpqh.pdf#page=16 ; https://moit.gov.vn/tin-tuc/phat-trien-nang-luong/85-cau-hoi-giai-dap-thac-mac-cua-nguoi-tieu-dung-ve-xang-e10.html
- **BLG-06011**: Cấm dừng/đỗ ở vị trí theo Điều 18(4)(o); không tự đặt khoảng cách vài chục phân để suy ra chỗ hợp lệ. Nguồn: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/55-vbhn-vpqh.pdf#page=16
- **BLG-06195**: Giữ đúng phạm vi vạch 5.3; đã qua vạch thứ hai không đồng nghĩa được đi khi đèn cấm; ưu tiên hiệu lệnh tại chỗ. Nguồn: https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2024/11/43387/53155-1-20241363-136451-2024-tt-bgtvt.pdf#page=10 ; https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/55-vbhn-vpqh.pdf

## Chủ website quyết định / ngoại lệ khóa

- BLG-03478: tiêu đề, mô tả và slug khóa mô tả nhà thờ đổ ở cốt 400. Cổng Du lịch Hà Nội xác định nhà thờ cổ ở cao độ 800 m, cốt 400 là mốc dọc tuyến. Chưa đổi trường khóa. Rà toàn bộ thân bài ở lô kế tiếp và không xác nhận lối/điểm gửi chưa có nguồn. https://hanoigo.hanoi.gov.vn/en/destination/vuon-quoc-gia-ba-vi
- BLG-01040 giữ nguyên meta khóa; thân bài về đường đi và gửi xe vẫn là TODO riêng, không trùng với BLG-01041 đã sửa.
- Giá 50cc chỉ ghi mức tham khảo theo ngày; giữ xác nhận riêng kỳ dài vì nguồn chính không nhất quán.
