---
layout: hub
title: "Thuê xe máy Hà Nội tại Nguyễn Tú"
seo_title: "Thuê xe máy Hà Nội, chọn xe và đặt lịch nhận"
description: "Nguyễn Tú cho thuê xe máy Hà Nội theo ngày, tuần và tháng. So sánh xe số, xe ga, xe 50cc, xe điện và hẹn nhận xe ở Long Biên hoặc hỏi phí giao tận nơi."
lang: vi
permalink: /thue-xe/
parent_id: P-THUE-XE
parent_title: Thuê xe máy Hà Nội
parent_slug: thue-xe
---

{% assign business = site.data.business %}
{% assign wave = site.data.pricing.vehicles | where: "id", "honda-wave" | first %}
{% assign small = site.data.pricing.vehicles | where: "id", "xe-tay-ga-50cc" | first %}

Bạn có thể nhận xe tại **{{ business.address.full }}** trong khung {{ business.hours }}. Nếu muốn nhận ở khách sạn, hãy gửi địa chỉ, giờ đến và điểm trả để cửa hàng kiểm tra lịch xe cùng phí giao nhận.

Nếu bạn chưa chốt ngày về, hãy so tổng chi phí cho hai lịch trả dự kiến và hỏi xem có thể gia hạn hay không trước khi ký hợp đồng.

{% include rental-contact.html %}

## Thuê xe máy tại Hà Nội một ngày hết bao nhiêu?

Honda Wave có giá tham khảo {% include vnd.html n=wave.rates.day.min %}đ/ngày. Một ngày thuê tính đủ 24 giờ từ lúc nhận xe. Nếu nhận lúc 15 giờ hôm nay, mốc kết thúc ngày thuê đầu tiên là 15 giờ ngày mai. Tiền cọc được ghi riêng. Bạn có thể [tính tiền thuê và xem mức cọc từng xe](/bang-gia/#tinh-gia) trước khi đặt.

## Chọn xe theo chuyến đi

- **Đi một mình, chặng ngắn.** [Xe tay ga 50cc](/bang-gia-xe-50cc/) có giá tham khảo {% include vnd.html n=small.rates.day.min %}đ/ngày. Hãy kiểm tra điều kiện lái và tuổi người đứng tên trước khi hẹn nhận.
- **Đi làm hằng ngày, quen chuyển số.** So sánh [giá xe số theo ngày, tuần và tháng](/bang-gia-xe-so/) nếu muốn dự trù cả kỳ thuê.
- **Cần chỗ cất đồ.** Khi chọn [xe tay ga](/bang-gia-xe-ga/), hãy hỏi về kích thước cốp của mẫu thực tế, nhất là khi mang máy tính.
- **Có chỗ sạc ở nơi lưu trú.** Với [xe điện](/bang-gia-xe-dien/), cho cửa hàng biết quãng đường đi và về để hỏi về pin, sạc và giá thuê.

## Ba bước đặt xe tại Nguyễn Tú

1. Gửi giờ nhận, giờ trả, địa điểm và loại xe. Nếu đón tàu, hãy tính thời gian từ ga tới [điểm nhận xe](/thue-xe/thue-theo-dia-diem/).
2. Xác nhận tổng tiền thuê, khoản cọc và phí giao nhận. Người thuê cần đủ 18 tuổi. Xem [giấy tờ cần chuẩn bị](/thue-xe/thu-tuc/) theo loại xe và người lái.
3. Đối chiếu biển số, chụp mức xăng, kiểm tra phanh và ghi nhận vết xước vào [biên bản bàn giao](/thue-xe/nhan-tra-xe/). Giữ lại một bản để so sánh khi trả xe.
