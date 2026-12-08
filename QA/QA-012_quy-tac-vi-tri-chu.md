# QA-012 Quy tắc vị trí chữ theo khổ (bản nháp)
Đơn vị: px trên canvas gốc. Số liệu là thực hành phổ biến, cần đối chiếu lại với giao diện app thật trước khi chốt.

## 9:16 (1080×1920): TikTok, Reels, Shorts
- Vùng an toàn chữ: x 64–880, y 260–1540. Chừa trên 260 (thanh trạng thái, tên kênh), dưới 380 (chú thích, nút CTA), phải 200 (nút tương tác bên phải).
- Cỡ chữ: tiêu đề ≥ 96, nội dung ≥ 44. Dưới 44 coi là lỗi.
- Dòng tối đa: tiêu đề 2 dòng, nội dung 3 dòng.
- Khoảng cách giữa hai khối chữ ≥ 48. Chữ cách hình chính ≥ 48.
- Căn giữa hoặc căn trái, không căn phải.

## 16:9 (1920×1080): YouTube, Google, Facebook ngang
- Vùng an toàn: x 96–1824, y 72–1008.
- Cỡ chữ: tiêu đề ≥ 72, nội dung ≥ 36.
- Dòng tối đa: tiêu đề 2, nội dung 2.
- Khoảng cách ≥ 40.

## 1:1 (1080×1080): Feed vuông
- Vùng an toàn: x 72–1008, y 72–1008.
- Cỡ chữ: tiêu đề ≥ 80, nội dung ≥ 40.
- Dòng tối đa: tiêu đề 2, nội dung 3.
- Khoảng cách ≥ 40.

## Chung mọi khổ
- Tương phản chữ với nền ≥ 4,5:1. Dưới mức này phải thêm bóng hoặc nền mờ.
- Không khung, viền, pill hay nút cho chữ quảng cáo (theo CTA trong QA-006). Chỉ dùng bóng.
- Một họ font cho tiêu đề và nội dung. Tối đa 3 mức cỡ chữ.
- Chữ xuất hiện trong khung thời gian đã khai báo, không nháy sáng.
