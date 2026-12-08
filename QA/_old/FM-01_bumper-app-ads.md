# FM-01 Bumper app ads dựng bằng code (ThemePik, VoiceTap)
## Đọc trước
QA-006, QA-007 (cẩm nang bumper), QA-010 (điện thoại 3D, khung, animation), QA-001, PL-001 + PL-002, LR-000, SP/THEMEPIK/TP-10 (hoặc SP/VOICETAP).
## Skill (theo chặng WF-001)
- Ch.1–3: video-motion (index/direction), creative-brief, hook-variations
- Ch.4–5 dựng: hyperframes (+ -core, -audio), video-motion; điện thoại 3D: device-mockup, 3d; chữ: kinetic-typography, motion-launch-videos
- Âm: sound-design, music-intelligence, audio-mastering-mixer
- QA: video-qa, video-delivery-specs
## Thông số đã dùng
5,2–5,3s; 60fps (VoiceTap, Christmas) hoặc 30fps (ThemeWidget); 9:16, 16:9, 1:1; lô 10–20 video, mỗi video 1 style/hook/CTA riêng.
## Khung
0–1s hook · 1–3,9s khoe/cao trào · 3,9–5,2s CTA + tên app. Mã file TPK-C###-V## (mã kế tiếp C053), lưu ThemePik - Bumper/Tháng/Tuần/Đợt.
## Kinh nghiệm (chi tiết: QA-007, QA-010, kinh-nghiem.md của ThemePik_011226_ThemeWidget)
- Chốt ở Ch.1: nguồn nhạc được phép (Audio Library từng dính bản quyền), asset theme/widget, nền tảng, tên theme từng video
- Không khung viền/vòng trang trí/nút/UI giả; điện thoại không bị che, to, xoay ≤45°
- Style phải khớp thông điệp (V03 bị trả vì lệch); template chung bị chê giống nhau
- Render chia khúc: không dựa cache khung trước; giữ bản cũ v1,v2,v3; script ghép audio lấy hình bản mới nhất
- Nhận ảnh góp ý: xác định đúng mã video trước khi sửa (đã sửa nhầm V20 thay V09)
- CTA video ~5s khó đạt ≥2,5s: chốt ngoại lệ ở Ch.1; không CTA tới Google Play/"download now"
- Chưa nghe audio thật/xem real-time thì phải báo
## Dự án mẫu
ThemePik_271126_Christmas, _IceBreak, _011226_ThemeWidget, _011226_Cute, VoiceTap_021226_Bumper

## Sự cố đã gặp (không lặp lại) — nguồn: comment bạn trả về, QA, LR-000, TP-10
ThemePik:
- Xoay >45° lộ lưng máy đen, mất theme; điện thoại nhỏ/ít chuyển động; theme lòi khỏi khung, không seamless; shadow cứng; đung đưa đều có quy luật; thiếu texture/ánh sáng/blur nền
- Phụ kiện giống nhau, che màn hình hoặc bị cắt mép khi zoom (phải khác từng máy, đẩy ra rìa, mờ dần khi zoom)
- Khung/vòng trang trí quanh sản phẩm bị trả (V09, V17, V19); chữ lộn xộn (2 font, 2 dòng); CTA trùng nhau; thiếu không khí lễ
- Chuyển theme 0,5s làm 2 theme chồng nhau → blur ≤0,2s; 5 theme/5,2s chỉ ~0,7s mỗi theme
- Ice Break 3D: màn hình trong băng tối, sương xám làm theme nhạt, mảnh vỡ che màn hình 4–5 frame, máy như lơ lửng
- Tương phản tên app ở end card (V15, V20 phải làm đậm nền); phụ đề phụ 9:16 quá nhỏ
- Ảnh theme nguồn 720px → mềm khi zoom >120%; làm sạch ảnh theme + rà policy TikTok trước khi dựng; icon bên thứ ba chưa xác nhận được dùng
- Render chia khúc dính cache khung trước (V20 lỗi); nhạc Apple Ads (60 file) lấy từ Audio Library phải thay
- Làm bản đơn giản rồi vá nhiều vòng → làm đúng thứ tự khung → 3D → phụ kiện từ đầu (QA-010)
VoiceTap bumper:
- Nút Record: vòng tròn quanh xoay liên tục, icon record chuyển động tại chỗ; không khung quanh icon (chỉ shadow)
- Sóng âm: sau khi bấm record hiện mờ (opacity thấp) phía sau nút, chạy liên tục để thể hiện đang ghi
- Hiệu ứng giật, headline nhấp nháy khi chuyển hiệu ứng → kiểm lại toàn bộ animation/storyboard; transcript trên màn hình phải là dữ liệu giả, làm sạch status bar/tên tài khoản
