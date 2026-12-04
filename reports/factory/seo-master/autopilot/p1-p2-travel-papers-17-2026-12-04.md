# Cổ Loa, cốt 800, giấy tờ và sát hạch A1 · Lô 17

Còn 136 TODO (53 P1, 83 P2), 15 BLOCKED. Đóng 6 TODO bằng kiểm tra thực tế; chuyển 2 mục ngoài quyền sang bảng chờ chủ duyệt, không tính là đã hoàn tất. Bảy bài sửa thân, tổng 114 URL có thay đổi trên PR so với main; chưa phát hành.

- **BLG-02608**: Loại chỉ dẫn vào cao tốc; địa chỉ xã Đông Anh; ghép đền Thượng và giếng Ngọc, thêm đình/am và nhà trưng bày thôn Chùa. Nguồn: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/55-vbhn-vpqh.pdf ; https://thanglong.chinhphu.vn/khai-mac-trien-lam-am-vang-di-san-sac-mau-di-san-van-hoa-phi-vat-the-co-loa-103251120120406897.htm ; https://baotanglichsu.vn/vi/Articles/3091/70972/chuong-trinh-giao-duc-di-san-cho-hoc-sinh-tai-khu-di-tich-cap-quoc-gia-djac-biet-co-loa.html
- **BLG-04722**: Không dùng dự kiến thông xe kỹ thuật cầu Đuống như ngày đã mở cho xe máy. Chọn đường được phân luồng tại chỗ, không vào công trường. Nguồn: https://hanoionline.vn/du-kien-31-12-thong-xe-ky-thuat-cau-duong-246261128174711398.htm
- **BLG-03478**: Thân bài đã đính chính nhà thờ khoảng 800 m; cốt 400 là mốc khác. Hỏi lối và vị trí gửi đang mở, không tự vào lối mòn. Title, meta và các đề mục nhắc cốt 400 vẫn khóa; URL giữ nguyên. Nguồn: https://vuonquocgiabavi.com.vn/nha-tho-co-nhi-vien-lo-banh-my/
- **BLG-04599**: Không coi ảnh chụp hay giấy tờ chưa tích hợp thay được bộ hồ sơ. Khi dùng giấy thay đăng ký gốc, cần bản sao chứng thực và bản gốc giấy xác nhận còn hiệu lực. Nguồn: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/55-vbhn-vpqh.pdf#page=44
- **BLG-04602**: Tách quên thẻ vật lý với không xuất trình theo yêu cầu hợp pháp; viện dẫn NĐ282, Luật 118; phân biệt xe gắn máy và mô tô. Nguồn: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/55-vbhn-vpqh.pdf#page=44 ; https://vanban.chinhphu.vn/?docid=215770&pageid=27160 ; https://vanban.chinhphu.vn/?docid=216534&pageid=27160
- **BLG-05156**: Nêu đủ bản gốc giấy xác nhận đang còn hiệu lực và trường hợp miễn GPLX xe gắn máy; dẫn đúng điểm a khoản 1 Điều 11 về xuất trình căn cước. Nguồn: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/3/55-vbhn-vpqh.pdf#page=44 ; https://vanban.chinhphu.vn/?docid=215770&pageid=27160 ; https://vanban.chinhphu.vn/?docid=211864&pageid=27160
- **BLG-05621**: Phân biệt nội dung lý thuyết và lái trong hình mới từ 01/3/2027 với bài số 2 từ 01/01/2028; đối chiếu bản PDF công bố chính thức, trang 37. Nguồn: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/thong-tu-so-108.2026.tt-bca-ngay-29.6.2026-ban-day-du-v03.pdf#page=37

## Chờ chủ duyệt

- **BLG-01040** (META + OWNER_REWRITE): Meta chỉ 28A Điện Biên Phủ; địa chỉ hiện tại Km 6+500 Đại lộ Thăng Long, Xuân Phương. Phương án sửa đồng nhất thân bài bị cổng từ chối (3.238 ký tự > 20%); chưa sửa. Xin duyệt riêng sửa meta và phương án sửa thân bài qua owner-rewrite cho đúng ID; không đổi title/URL. Nguồn: https://btlsqsvn.mod.gov.vn/gioi-thieu
- **BLG-03478** (TITLE/META + HEADING): Thân đã đính chính nhà thờ ở cốt 800, nhưng title/meta và một số đề mục vẫn chỉ cốt 400. Xin chủ duyệt riêng những trường này; giữ permalink hiện có. Nguồn: https://vuonquocgiabavi.com.vn/nha-tho-co-nhi-vien-lo-banh-my/

## QA

B02 tái dựng: 29 QA_PASS và 1 BLOCKED (BLG-05025, giữ nguyên); đã cập nhật 01040 trong đối chiếu B02/L2. 23 backup canonical, 93 ID không trùng; full validation/live sitemap 0 lỗi và 0 cảnh báo; HTML Jekyll UTC, liên kết/URL/FAQ 0 lỗi, regression 10/10. [47247305793](https://github.com/thuexemayhanoi/blog/actions/runs/47247305793) PASS đúng HEAD cha; HEAD mới kiểm riêng.
