---
layout: page
title: "Bảng giá thuê xe máy Hà Nội"
description: "Tra giá thuê xe máy tại Hà Nội theo ngày, tuần, tháng và tiền cọc từng dòng xe. Tính thử chi phí thuê Honda Wave, Vision, Air Blade hoặc xe tay ga 50cc."
seo_title: "Bảng giá thuê xe máy Hà Nội ngày, tuần, tháng"
lang: vi
translation_key: pricing
permalink: /bang-gia/
pricing_table: true
---

{% assign pricing = site.data.pricing %}
{% assign business = site.data.business %}

## Thuê xe máy một ngày, một tuần hay một tháng hết bao nhiêu?

{% comment %} Trả lời nhanh (TF1-B2, 2026-11-21): khoảng giá tính từ _data/pricing.yml, không gõ tay số — bảng giá đổi thì câu này đổi theo. {% endcomment %}
{%- assign qa_day = "" | split: "" -%}{%- assign qa_week = "" | split: "" -%}{%- assign qa_month = "" | split: "" -%}
{%- for v in pricing.vehicles -%}
{%- if v.rates.day.min -%}{%- assign qa_day = qa_day | push: v.rates.day.min | push: v.rates.day.max -%}{%- endif -%}
{%- if v.rates.week.min -%}{%- assign qa_week = qa_week | push: v.rates.week.min -%}{%- endif -%}
{%- if v.rates.month.min -%}{%- assign qa_month = qa_month | push: v.rates.month.min -%}{%- endif -%}
{%- endfor -%}
{%- assign qa_day = qa_day | sort -%}{%- assign qa_week = qa_week | sort -%}{%- assign qa_month = qa_month | sort %}

Giá thuê xe máy tại Nguyễn Tú từ {% include vnd.html n=qa_day.first %}đ đến {% include vnd.html n=qa_day.last %}đ một ngày tùy dòng xe; thuê theo tuần từ {% include vnd.html n=qa_week.first %}đ và theo tháng từ {% include vnd.html n=qa_month.first %}đ. Tiền đặt cọc là khoản riêng, từ {% include vnd.html n=pricing.deposit_policy.min %}đ đến {% include vnd.html n=pricing.deposit_policy.max %}đ tùy loại xe. Xe máy điện và xe đạp điện được báo giá khi liên hệ.

Một ngày thuê tính đủ 24 giờ kể từ khi nhận xe. Nếu lịch trình kéo dài qua cuối tuần, hãy nhập tổng số ngày vào công cụ rồi hỏi thêm chi phí giao nhận tại [điểm hẹn của bạn](/thue-xe/thue-theo-dia-diem/).

## Cách ước tính chi phí cho chuyến đi

Sử dụng công cụ tính giá bên dưới để ước tính chi phí thuê theo loại xe và thời gian. Kết quả chỉ mang tính tham khảo; giá cuối cùng luôn được xác nhận trực tiếp khi đặt xe.

{% include rental-calculator.html %}

## Bảng giá theo loại xe

### Xe số

Xe số là nhóm xe vận hành bằng hộp số tay, phổ biến nhất tại Việt Nam, tiết kiệm xăng và bền bỉ. Đây là lựa chọn của phần lớn người đã quen lái xe máy tại Việt Nam.

{% include pricing-rate-table.html category="Xe số" title="Bảng giá Xe số" %}

Chi tiết giá thuê xe số từng mẫu xe được cập nhật tại trang [giá thuê xe số Hà Nội]({{ '/bang-gia-xe-so/' | relative_url }}).

### Xe tay ga

Xe tay ga sử dụng hộp số tự động, chỉ cần vặn ga là xe chạy. Tư thế ngồi thẳng, thoải mái, dễ điều khiển nên rất phù hợp với người mới lái hoặc di chuyển trong phố cổ.

{% include pricing-rate-table.html category="Xe ga" title="Bảng giá Xe ga" %}

Chi tiết từng dòng xe ga được cập nhật tại trang [giá thuê xe tay ga Hà Nội]({{ '/bang-gia-xe-ga/' | relative_url }}).

### Xe 50cc

Giá ngày áp dụng cho xe tay ga 50cc. Nếu bạn cần xe theo tuần hoặc tháng, cửa hàng báo giá riêng. Máy tính chỉ ước lượng theo giá ngày khi chưa có giá trọn kỳ.

{% include pricing-rate-table.html category="Xe 50cc" title="Bảng giá Xe 50cc" %}

Chi tiết tại trang [thuê xe 50cc Hà Nội]({{ '/bang-gia-xe-50cc/' | relative_url }}).

### Xe máy điện và xe đạp điện

Xe máy điện và xe đạp điện chạy bằng pin, không phát thải, vận hành êm ái và chi phí năng lượng thấp. Mức giá thuê xe điện thay đổi theo mẫu xe và tình trạng pin hiện có. Vui lòng liên hệ Nguyễn Tú để kiểm tra giá hiện tại trước khi đặt xe.

Chi tiết tại trang [thuê xe máy điện Hà Nội]({{ '/bang-gia-xe-dien/' | relative_url }}).

Muốn chọn kỳ hạn phù hợp, bạn có thể đọc thêm:

- [Cách đọc một báo giá thuê xe]({{ '/thue-xe/gia-thue/' | relative_url }}).
- Mức giá từng dòng xe khi thuê ngắn: [giá thuê xe máy theo ngày ở Hà Nội]({{ site.baseurl }}{% post_url 2026-09-27-gia-thue-xe-may-theo-ngay-o-ha-noi %}).
- Kinh nghiệm thuê [theo ngày]({{ '/thue-xe/thue-ngay/' | relative_url }}).
- Kinh nghiệm thuê [theo tuần]({{ '/thue-xe/thue-tuan/' | relative_url }}).
- Kinh nghiệm thuê [theo tháng]({{ '/thue-xe/thue-thang/' | relative_url }}).

## Ví dụ tính chi phí thuê Honda Wave trong 5 ngày

{% assign wave = pricing.vehicles | where: "id", "honda-wave" | first %}
{% assign five_days = wave.rates.day.min | times: 5 %}

Tính theo ngày, 5 ngày thuê Honda Wave có giá tham khảo **{% include vnd.html n=five_days %}đ**. Giá tuần là **{% include vnd.html n=wave.rates.week.min %}đ**. Hãy hỏi cửa hàng có áp dụng gói tuần cho lịch của bạn hay không, nhất là khi dự định trả xe sớm hoặc đi ngoài thành phố.

Chi phí chuyến đi còn có xăng, gửi xe và phí giao nhận nếu có. Để tính số tiền cần chuẩn bị khi nhận xe, hãy tính riêng khoản cọc dưới đây.

## Tiền đặt cọc

Mọi hợp đồng thuê xe đều có tiền đặt cọc. Xem [cách ghi biên nhận và đối chiếu khi hoàn cọc](/thue-xe/dat-coc/).

Tiền đặt cọc tham khảo theo dòng xe (khoản riêng, không tính vào giá thuê):

{% for vehicle in pricing.vehicles %}- **{{ vehicle.name }}:** {% if vehicle.deposit.min != nil %}{% include vnd-range.html min=vehicle.deposit.min max=vehicle.deposit.max %}{% else %}{{ vehicle.deposit_note | default: pricing.unknown_label }}{% endif %}
{% endfor %}

Lưu ý về tiền đặt cọc:

- Mức cọc chính xác được xác nhận trực tiếp với Nguyễn Tú khi đặt xe.
- Khi nhận xe, bạn và Nguyễn Tú cùng kiểm tra tình trạng xe trước khi ký kết nhận xe.
- Khi trả xe, tiền cọc được hoàn trả theo điều khoản hợp đồng sau khi bạn bàn giao xe và hoàn thành các nghĩa vụ liên quan.

## Phí giao nhận xe

Bạn có thể nhận xe trực tiếp tại địa chỉ 112 Nguyễn Văn Cừ, Bồ Đề, Long Biên, Hà Nội, hoặc yêu cầu giao xe đến địa điểm trong khu vực phục vụ, bao gồm Long Biên, Bồ Đề, Gia Lâm, Hoàn Kiếm, Phố Cổ, Ba Đình, Tây Hồ và các khu vực nội thành khác.

Hai nguyên tắc về giao nhận:

- Thời gian và chi phí giao nhận phải được xác nhận trước khi đặt xe.
- Không giao xe máy ngoài giờ hoạt động (09:00 – 21:00).

## Trả xe và phí trả muộn

Trả xe trễ tính phí 20.000đ mỗi giờ. Trễ quá 6 tiếng tính thêm một ngày thuê. Nếu cần đổi lịch, hãy liên hệ trước giờ hẹn để xác nhận tình trạng xe và thời gian gia hạn.

## Bảo hiểm

Giá thuê không bao gồm bảo hiểm tai nạn hoặc vật chất tự nguyện. Khi nhận xe, bạn nên đối chiếu chứng nhận bảo hiểm trách nhiệm dân sự bắt buộc với biển số xe.

## Lưu ý quan trọng

- Tất cả giá đều là giá tham khảo và có thể thay đổi tùy theo tình trạng xe.
- Giấy tờ cần thiết: thẻ căn cước hoặc căn cước công dân còn hiệu lực (khách Việt Nam), hộ chiếu (khách nước ngoài); giấy phép lái xe phù hợp với xe trên 50cc.
- Người thuê đủ 18 tuổi trở lên.
- Không sử dụng xe vào mục đích trái pháp luật, không cho người khác điều khiển xe trong thời gian thuê.
- Vui lòng xác nhận giá cuối cùng và tình trạng xe trực tiếp với Nguyễn Tú trước khi đặt xe.
- Mũ bảo hiểm đi kèm xe khi nhận.

## Câu hỏi thường gặp

### Giá trong bảng giá có phải giá cuối cùng không?

Không. Đây là giá tham khảo. Giá thực tế, tình trạng xe, tiền đặt cọc và chi phí giao nhận cần được xác nhận trực tiếp với Nguyễn Tú trước khi đặt xe.

### Tôi nên thuê theo ngày hay theo tuần?

Hãy so tổng tiền cho đúng lịch nhận và trả. Xe số và một số xe ga có giá tuần công khai. Riêng xe tay ga 50cc cần hỏi giá tuần trực tiếp.

### Tiền đặt cọc bao nhiêu và khi nào được hoàn?

Mức tham khảo {% include vnd-range.html min=pricing.deposit_policy.min max=pricing.deposit_policy.max %} tùy loại xe. {{ pricing.deposit_policy.refund }}

### Trả xe muộn bị tính thế nào?

Ví dụ, nếu bạn trả lúc 17 giờ thay vì 15 giờ như đã hẹn, tiền trễ hai giờ là 40.000đ. Hãy báo sớm cho cửa hàng nếu có thay đổi.

### Có phát sinh chi phí khác không?

Chi phí giao nhận (nếu yêu cầu giao tận nơi) và chi phí phát sinh khi thay đổi giờ trả xe (nếu có) cần được xác nhận theo hợp đồng hoặc thỏa thuận giữa hai bên.

## Hướng dẫn đặt xe

1. **Chọn xe:** Xem bảng giá ở trên hoặc dùng công cụ tính giá để chọn loại xe phù hợp.
2. **Kiểm tra giá:** Xác nhận mức giá hiện hành cho loại xe và thời gian bạn cần.
3. **Liên hệ:** Gọi điện, Zalo hoặc WhatsApp để hỏi tình trạng xe sẵn có.
4. **Xác nhận chi tiết:** Thỏa thuận địa điểm nhận xe, thời gian nhận và trả xe.
5. **Đặt cọc:** Thực hiện đặt cọc theo mức đã thỏa thuận.
6. **Nhận xe:** Kiểm tra xe cùng Nguyễn Tú và bắt đầu hành trình.

Nếu bạn mới thuê xe máy lần đầu, hãy đọc thêm [thủ tục thuê xe máy lần đầu]({{ '/thue-xe/thu-tuc/' | relative_url }}).

Trước khi đặt xe, bạn cũng có thể tìm hiểu thêm về [Nguyễn Tú]({{ '/gioi-thieu/' | relative_url }}).

<div class="cta-group">
  <a href="{{ business.contact.phone_uri }}" class="btn btn-primary">Gọi ngay</a>
  <a href="{{ business.contact.zalo }}" class="btn btn-secondary">Zalo</a>
  <a href="{{ business.contact.whatsapp }}" class="btn btn-outline">WhatsApp</a>
</div>
