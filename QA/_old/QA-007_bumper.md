# QA-007 Cẩm nang video bumper (mọi app)
Đọc đầu mỗi dự án bumper, cùng QA-006 và **QA-010** (kỹ năng làm hình: điện thoại 3D, khung/màn hình, phụ kiện, chỉnh ảnh, animation, ảnh tĩnh). Chi tiết ThemePik: SP/THEMEPIK/TP-10. Cuối dự án bổ sung bài học vào đây. Chưa có số liệu quảng cáo thật.

## 1. Chốt ở Chặng 1
- Nền tảng, thời lượng chính xác, khổ, fps, số video, ngôn ngữ/thị trường, VO
- CTA: video ~5s khó đạt CTA ≥2,5s (end card 1,0–1,3s). Chốt trước: kéo dài CTA hay người dùng chấp nhận ngoại lệ
- Xin quay màn hình app thật; không có thì xin ảnh chụp thật + khung máy
- Quyền dùng icon/ảnh bên thứ ba trong màn hình app; giấy phép nhạc; độ tuổi nhắm
- Nền tảng không phát âm thanh (Apple Ads creative asset, tra 25/11/2026): không dồn tiền vào nhạc, ý phải hiểu được khi tắt tiếng

## 2. Ý tưởng
- 1 video = 1 thông điệp, 1 hook, 1 style, 1 CTA; cả lô khác nhau theo 8 trục (QA-006)
- Template chung bị chê giống nhau
- Hook: chuyển động từ khung đầu, chữ hiện ≤1s
- Chữ gọi hành động không được gợi tính năng app không có
- Mùa lễ/thị trường: bản địa hoá lời, vật phẩm, màu, lớp phủ

## 3. Khung 5,2s tham khảo
- 0–1s hook · 1–3,9s khoe sản phẩm/cao trào · 3,9–5,2s CTA + tên app
- 5s chứa 2–3 màn hình thoải mái; 5 màn hình còn ~0,7s mỗi cái
- Dạng kịch tính: tĩnh lặng → to dần → đỉnh mới bùng nổ (hình theo tiếng)

## 4. Hình và chữ
- Chữ tự do, không khung/pill/nút/UI giả; một hệ chữ; spacing chặt; ≥4,5:1; trong safe-zone; đủ lớn trên điện thoại
- Điện thoại to, chuyển động rõ, xoay ≤45°, không đè chữ, vật trang trí không che màn hình
- One-shot liên tục mượt hơn cắt nhiều beat; giữ sản phẩm rõ ≥1s
- Chuyển cảnh blur ≤0,2s; không đổi màn hình khi CTA đang hiện
- Không méo ảnh, hạn chế zoom >120% với ảnh nguồn nhỏ

## 5. Dựng và QA
- 2D: Python+Pillow+ffmpeg hoặc HTML/JS render khung. 3D: Blender EEVEE (M1 ~17 giây/khung 1080×1920)
- Render thử khung mốc trước; kiểm ổ đĩa; việc dài có trang tiến độ HTML
- Nhạc: ghi giá, -14…-16 LUFS, nghe bằng tai trước khi giao (chưa nghe thì báo)
- Soi sheet 2 khung/giây + sheet dày ở đoạn hiệu ứng nhanh; dò khung đen/trống; ffprobe khổ/fps/thời lượng
- Đặt khung 0s, 1s, 3s, CTA cả lô cạnh nhau
- Sửa đúng đoạn, giữ bản cũ

## 6. Nhật ký bài học (thêm dòng mới)
|Ngày|App|Bài học|
|---|---|---|
|2026-11-25|ThemePik|Mỗi theme cần hook + style riêng|
|2026-11-27|ThemePik|Chữ lộn xộn, điện thoại ít chuyển động, thiếu không khí lễ bị trả về|
|2026-11-27|ThemePik|CTA không đóng khung; 3D băng vỡ cần màn hình sáng, sương không làm nhạt|
|2026-12-01|ThemePik|Chốt nguồn nhạc được phép ở Chặng 1 (Audio Library dính bản quyền)|
|2026-12-01|ThemePik|Style khớp thông điệp; bỏ khung viền/vòng trang trí quanh sản phẩm; điện thoại không bị che; widget pop từ theme, 3D, sáng|
|2026-12-01|ThemePik|Gắn mã creative khi xuất file; ghi theme dùng, nền tảng, % weekly đầu/cuối đợt|
|2026-12-01|ThemePik Cute|Bumper đáng yêu: điện thoại 3D to, đung đưa bất quy tắc, zoom sâu vào theme; theme nằm trọn trong khung máy; bóng mờ; phụ kiện hồng lấp lánh khác nhau từng máy|
|2026-12-01|ThemePik Cute|Duyệt thử style → V1 rồi mới dựng lô: sửa khung máy/phụ kiện nhiều vòng ở bước style, rẻ hơn sửa video|
|2026-12-01|ThemePik Cute|Trước khi dựng: làm sạch ảnh theme (chấm trang Home Screen, status bar) và rà policy nền tảng đích trên chính ảnh; xóa phải soi phóng to tăng tương phản, không để vệt|
|2026-12-01|ThemePik Cute|Khi zoom sâu: kiểm điện thoại/phụ kiện bị cắt mép, phụ kiện che màn hình, frame đầu trống, chữ hook mất lúc zoom|
|2026-12-01|ThemePik Cute|Chốt tông nhạc ở Chặng 1. Kho nhạc cute gen riêng: dự án ThemePik_011226_Cute/assets/music_cute (10 bài ~56–60s, Creatify Lyria 3 Pro, 0,8 credit/bài, tối đa 4 task cùng lúc)|
|2026-12-01|ThemePik Cute|Lưu stem SFX riêng để đổi nhạc chỉ remux -c:v copy (src/remix_cute.py), giữ bản cũ|
|2026-12-03|ThemePik Cute|Ảnh quảng cáo tĩnh 9:16 từ video: dùng lại cùng renderer/bộ 3D (src/ad.js), không dựng lại từ đầu. Video ngang phải dựng lại bố cục dọc, không crop. Render ngay 2160×3840 (supersample); độ nét màn hình máy bị giới hạn bởi ảnh theme gốc 720px, xin ảnh theme độ phân giải cao từ đầu|
|2026-12-03|ThemePik Cute|Ảnh tĩnh cần chọn theme/widget ít rủi ro policy (icon TikTok, anime ăn dâu, tên thương hiệu) ngay khi chọn khung hình|
|2026-12-03|ThemePik Cute|Gen nhạc Creatify (Lyria 3 Pro): prompt "no vocals, BPM, nhạc cụ, hook từ giây 0"; tối đa 4 task cùng lúc; độ dài thực 56–60s dù xin 60; 0,8 credit/bài. Chọn đoạn 5,3s sáng nhất trong 0–44s (tránh outro), bắt đầu tại onset; loudnorm -17 rồi lặp chỉnh về -15 LUFS, TP ≤ -1,5 (limiter). Mỗi video khác bài; lô >10 video thì tái dùng bài nhưng khác đoạn|
|2026-12-03|ThemePik Cute|Remux nhạc: giữ nguyên luồng hình (-c:v copy), kiểm md5 luồng hình trước/sau, lưu bản cũ vào thư mục old_*|
|2026-12-03|ThemePik Cute|Ghi sheet theo dõi: thêm đợt mới (mã TPK-C###), chép file vào thư viện theo tuần, ghi chi phí gói (% weekly × giá gói/tuần) + credit AI riêng; hỏi đơn giá credit nếu chưa biết. Sheet Google tạo lại khi đổi file; kiểm tab Tổng hợp tính lại|
|2026-12-03|ThemePik Cute|Ghi vào kho tài liệu/Components (ngoài thư mục dự án) bị sandbox chặn: chạy lệnh chép riêng, đối chiếu cmp từng file|
