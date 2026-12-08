# QA-006 Quy tắc yêu cầu của người dùng (từ 2026-11-27)
Đọc đầu mỗi dự án video. Soát lại ở storyboard, dựng, QA. Vi phạm mục ⛔ = không đạt.

## 1. ⛔ Policy: không giả giao diện
- CTA và mọi chữ quảng cáo là chữ tự do: không khung, viền, bo góc, pill, hộp nền, bóng kiểu nút
- Không vẽ thêm hình giống nút/UI trong app: Download/Install, play, X, popup, thông báo, thanh chọn, nút bấm
- Ảnh theme/app có sẵn nút play hoặc UI dễ gợi bấm: cắt khỏi khung hình nếu được, không được thì hỏi trước (không tự sửa icon)
- Không dùng người, giọng nhái, bài hát, câu khẩu hiệu của nghệ sĩ/video tham chiếu; chỉ học nhịp và cấu trúc. Nhạc gen không nhắc tên nghệ sĩ

## 2. Ý tưởng, style
- ⛔ Các video trong cùng lô phải khác nhau hoàn toàn, cố gắng không trùng ở cả 8 trục: (1) góc thông điệp, (2) hook 0–3s, (3) style hình ảnh, (4) CTA, (5) cấu trúc và thứ tự cảnh, (6) nhạc và SFX, (7) chữ và chuyển cảnh, (8) VO (kịch bản, giọng, nhịp). Không dùng template chung
- ⛔ Chỉ crop, đổi khổ, đổi màu, lật hình, thêm filter, đổi tốc độ hoặc đổi mỗi câu chữ: không tính là khác
- Không dùng lại footage giữa các video; ảnh chụp app thật buộc phải dùng lại thì đổi bố cục và chuyển động. Trục nào không thể khác thì báo và hỏi trước
- Bản đổi khổ của cùng một video tính là 1 video
- Kiểm: storyboard kèm bảng so sánh 8 trục; trước khi giao đặt khung 0s, 1s, 3s và CTA của cả lô cạnh nhau để soi
- Thông điệp bản địa hoá theo thị trường đích, đúng không khí mùa lễ, gần gũi
- Được học theo video tham chiếu người dùng gửi (xem video trước khi đề xuất)

## 3. Chữ, hình, chuyển động
- Một hệ chữ, spacing chặt, vị trí hợp lý, không rối, trong safe-zone
- Điện thoại chuyển động nhiều: đung đưa, 3D, scale in/out; không lộ lưng máy đen/trống (xoay ≤45°)
- Không khí rõ: lớp phủ thời tiết, vật phẩm, màu mùa lễ
- Khoe app: ảnh theme thật trong khung máy được cung cấp, giữ nguyên icon (icon mờ/trống là chủ ý của theme)
- Chuyển theme blur ≤0,2s; không đổi theme khi CTA đang hiện nếu người dùng muốn giữ theme
- Video 3D: render Blender thật, chi tiết cao; hiệu ứng vỡ đẹp, nhiều lớp mảnh, bụi tuyết blur nhiều tầng; mảnh/sương không che hoặc làm nhạt màn hình lâu
- Âm thanh theo kịch tính: yên tĩnh, nhỏ → to dần → mới bùng nổ

## 4. Cách làm việc
- Chạy đúng WF-001, đủ cổng; chỉ bỏ bước khi người dùng đồng ý rõ cho lần đó
- Xem trước phải mở được; tự soi bằng mắt trước khi gửi; sửa theo comment thì sửa đúng đoạn, giữ bản cũ, kiểm file đã đổi thật
- Việc render/gen dài: kèm trang HTML tiến độ % thời gian thực
- Chi phí báo theo gói: % hạn mức tuần × (giá gói tháng ÷ 4,33), kèm tiền gen AI; ghi rõ số đo/ước tính
- Trả lời ngắn gọn

## Theo dự án (không mặc định)
Thời lượng, khổ, số video, ngôn ngữ, VO, nhạc, end card, số theme: lấy từ brief từng dự án.
