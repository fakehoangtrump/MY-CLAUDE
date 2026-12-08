# TP-10 Kinh nghiệm làm video bumper ThemePik
Tổng hợp 2026-12-01 từ 3 đợt (11/2026). Chưa có số liệu quảng cáo thật: mọi bài học dưới đây đến từ comment người dùng và QA, không phải hiệu quả đã đo. Quy tắc bắt buộc: QA/QA-006.

## 1. Các đợt đã làm
|Đợt|Sản phẩm|Công cụ|Trạng thái|
|---|---|---|---|
|1 · 25–27/11|Bumper Apple Ads 5,2s 60fps, 10 theme × 2 khổ, tông hồng, bản ID và EN|Python + Pillow + ffmpeg|Đã giao, còn lỗi tồn|
|2 · 27/11|20 bumper Google Ads Giáng sinh (US), 5,2s 60fps, 10 dọc + 10 ngang, V01–V20|HTML/JS render khung|Đã giao, người dùng xác nhận xong; chưa đạt 100% QA|
|3 · 27/11|Ice Break 3D: V01 dọc + V02 ngang, ≤5,2s 30fps|Blender EEVEE (Apple M1)|V01 chờ Cổng 3; V02 chưa dựng, chờ chọn hướng A/B|

## 2. Ý tưởng và style
- Mỗi video style, hook, CTA riêng. Template chung bị chê "giống hệt nhau" (đợt 1)
- Showcase điện thoại one-shot dùng chung được ở đợt 1; từ nay theo QA-006 (khác nhau cả 8 trục)
- Thị trường US: tiếng Anh, thông điệp bản địa, đậm không khí lễ: lớp phủ thời tiết, vật phẩm, màu Giáng sinh
- Video tham chiếu: học nhịp và cấu trúc (đóng băng → tiếng hát lớn dần → vỡ → bừng sáng), không dùng người, giọng, bài hát, câu khẩu hiệu

## 3. Chữ và CTA
- Chữ tự do, không khung/pill/banner/nút (rủi ro UI giả)
- Một hệ chữ, spacing chặt; chữ rải lộn xộn bị trả về
- Tương phản ≥4,5:1; kiểm cả tên app trên end card (đợt 2 phải làm đậm nền V15, V20)
- Phụ đề phụ ở 9:16 dễ quá nhỏ
- Không đổi theme khi CTA đang hiện

## 4. Điện thoại, theme, chuyển động
- Theme thật trong khung máy được cung cấp; icon giữ nguyên (icon mờ/trống là chủ ý)
- Android: khung `COMPONENTS/PHONE FRAME/6.png`, `7.png`, dùng đan xen (đợt 2)
- Điện thoại to, đung đưa, 3D, scale in/out; xoay ≤45° (xoay lớn lộ lưng đen, mất theme)
- Chuyển theme blur ≤0,2s (0,5s làm hai theme chồng, khó đọc)
- 3–5 theme/video; 5 theme trong 5,2s chỉ còn khoảng 0,7s mỗi theme
- Ảnh theme 9:16 ngắn hơn màn iPhone: căn theo bề rộng, không kéo méo; ảnh nguồn nhỏ zoom >120% bị mềm
- One-shot spline liên tục ít giật hơn cắt 4 beat; toàn cảnh đứng ≥1s để thấy theme
- Kiểm máy không đè headline, không bị mép khung cắt, vật trang trí không che màn hình

## 5. 3D băng vỡ (Blender)
- Đẹp khi: vết nứt lan trước, nhiều lớp mảnh, chớp sáng, bụi tuyết blur nhiều tầng
- Lỗi V01: màn hình trong băng tối; sau vỡ sương xám, theme nhạt; mảnh che màn hình 4–5 frame; điện thoại như lơ lửng trên bục
- Render M1: khoảng 17 giây/khung 1080×1920 (đo 34 khung đầu); render thử vài khung mốc trước khi render đủ
- Chữ, flash, bloom ghép hậu kỳ bằng PIL: sửa chữ không phải render lại 3D
- Vỡ băng bằng Voronoi tự viết (48 mảnh) dùng được thay Cell Fracture

## 6. Âm thanh
- Nhạc gen EachLabs `lyria-3-clip-preview`, $0,04/clip (giá niêm yết); đợt 2: $0,80, đợt 3 V01: $0,08
- Kịch tính: tĩnh lặng, nhỏ → to dần → đỉnh mới vỡ (V01: RMS -42 → -12 dB, vỡ 3,33s)
- Chuẩn -14…-16 LUFS
- Chưa đạt thiết kế: nốt đỉnh ~700Hz thay vì ~C6; SFX tổng hợp bằng numpy
- Apple Ads không phát âm thanh trong creative asset (tra 25/11)

## 7. Quy trình và kỹ thuật
- Chạy đủ cổng WF-001; style xem trước phải mở được và đã soi bằng mắt
- Soi sheet 2 khung/giây toàn video + dò khung đen/trống tự động (đợt 2 bắt được khung trống 3,9s ở 10 video)
- Soi riêng đoạn hiệu ứng nhanh (sheet 2fps bỏ sót đoạn vỡ)
- Sửa đúng đoạn, giữ bản cũ ở `video/v1/`
- Việc dài: trang tiến độ HTML (`tools/progress_xmas.py`, `progress_ice.py`)
- Sandbox: Chrome/localhost bị chặn (đợt 1); ghi vào `VIDEO PROJECTS` cần xin quyền
- Theo dõi ổ đĩa trước khi render (có lúc chỉ còn 4,9 GB)

## 8. Giới hạn checklist hay gặp
- End card 1,0–1,3s: CTA không đạt ≥2,5s. Với 5,2s phải chốt trước: kéo CTA hay chấp nhận ngoại lệ
- Không có quay app thật: xin người dùng ngay Chặng 1

## 9. Policy còn treo (cần xác nhận trước khi chạy)
- Quyền dùng icon/tên bên thứ ba và ảnh người trong theme
- Widget nhạc có nút play trong ảnh theme (vd 871)
- Giấy phép thương mại nhạc Lyria qua EachLabs
- Theme trong video có thật trong app
- Chữ gợi tính năng không có (shake, wipe frost, countdown)
- Nhân vật Noel: nhắm 18+
- PL-001/PL-002 còn là nháp; Apple Ads đợt 1 chưa duyệt nội dung

## 10. Lỗi tồn
- Đợt 1: logo khó đọc và máy không khớp bìa đĩa (Cupid's Hue), sticker mèo giật ~f96 (MeowBerry), chữ nhạt (Pink Ribbon), slogan Indonesia chưa có người bản ngữ kiểm
- Đợt 2: V03 cắt cứng ~2,9s, V13 máy ngoài cùng bị cắt; chưa nghe nhạc, chưa xem phát thời gian thực

## 11. Chi phí (đợt 2, ước tính)
- ~32 triệu token ≈ 6,5% hạn mức tuần Pro ≈ $0,30 + nhạc $0,80
- Công thức: % hạn mức tuần × ($20 ÷ 4,33)

## 12. Nguồn
`Downloads/NCL-BumperAppleAds/` (HANDOVER.md, learnings.md, christmas/qa-report.md, icebreak/qa-report.md) · `Downloads/VIDEO PROJECTS/ThemePik_271126_Christmas`, `…_IceBreak`
