# FM-000 Danh sách dạng video hay order (chỉ video)
Cách dùng: ở Chặng 1 chọn dạng → đọc file FM của dạng đó TRƯỚC (tài liệu cần đọc, skill nạp, kinh nghiệm). FM chỉ là công cụ bên trong WF-001: không đổi chặng, không bỏ cổng. Thông số do từng dự án quyết (FM chỉ ghi giá trị đã dùng).
Nguồn: thư mục Downloads/VIDEO PROJECTS + LR-000, tính đến 04/12/2026. Chưa có số liệu quảng cáo thật.

|Mã|Dạng|App từng làm|Thông số đã dùng|File|
|---|---|---|---|---|
|FM-01|Bumper app ads, dựng bằng code|ThemePik, VoiceTap|5,2–5,3s, 9:16 / 16:9 / 1:1, 30–60fps, lô 10–20|FM-01_bumper-app-ads.md|
|FM-02|Shorts gameplay quay màn hình|G1REC|25–27s, 9:16, 60fps, lô 10|FM-02_shorts-gameplay.md|
|FM-03|Gameplay + VO + endcard|G1REC|~45s, 9:16, 1 video/lần|FM-03_gameplay-vo-endcard.md|
|FM-04|Roblox dài cắt nhịp cao (kiểu Foltyn)|G1REC|16:9, dài|FM-04_roblox-dai-high-retention.md|
|FM-05|Motion giới thiệu tính năng theo thị trường|G1REC|45s, 16:9, chữ + VO bản địa|FM-05_motion-tinh-nang-thi-truong.md|
|FM-06|UGC người nói AI (persona)|G1REC|9:16 (+16:9), nhiều persona × V1–V5|FM-06_ugc-persona-ai.md|
|FM-07|Kể chuyện nhân vật AI "3 tình huống → giải pháp"|VoiceTap|55–73s, 9:16|FM-07_ke-chuyen-3-tinh-huong.md|
|FM-08|Hoạt hình cel TOON một cú máy|thử nghiệm|ngắn, 1 cú máy|FM-08_toon-cel.md|
|FM-09|Tutorial (gameplay/app quay thật + VO + endcard)|G1REC|46s, 9:16, 60fps, lô 6|FM-09_tutorial.md|

Chưa có dạng: V9SNAP. Thêm dạng mới: tạo FM-0x + thêm dòng ở bảng trên + dòng trong 00_INDEX.
Kỷ luật cập nhật: xong dự án → ghi lỗi mới vào mục "Kinh nghiệm" của FM đó và LR-000 (không ghi trùng nội dung dài).

## Skill dùng chung mọi dạng (đã kiểm tra tồn tại)
Dựng: video-motion (modules index/core/motion/audio/qa), hyperframes + hyperframes-core + hyperframes-audio, remotion-best-practices + remotion-render. QA: video-qa, video-review-loop, video-delivery-specs. Âm thanh: sound-design, audio-mastering-mixer, music-intelligence. Chữ: kinetic-typography, caption-word-reveal.
Luôn đọc: QA-006, QA-001, PL-001 + policy nền tảng đích. Công cụ AI trả phí: báo giá chờ đồng ý (WF-001 §0).

## Sự cố đã gặp (không lặp lại) — nguồn: comment bạn trả về, QA, LR-000, TP-10
CHUNG MỌI DẠNG:
- CTA/chữ quảng cáo/icon record: không khung, viền, pill, nút; chỉ cho shadow. CTA chữ thường (dễ dính policy UI giả)
- Chuyển động phải mượt, logic; vùng khoanh/layer vừa khít, không thừa không thiếu; đổi hiệu ứng không được làm headline nhấp nháy; bớt nháy (chói, policy hiển thị)
- Chữ và hình to, rõ, spacing đủ, trong safe-zone
- Mỗi video 1 style khác nhau (8 trục QA-006); template chung bị chê giống nhau
- Hỏi trước khi gen/dựng bằng selection box (bạn yêu cầu ≥10 câu; dự án UGC: ≥20 câu); bỏ bước chỉ khi bạn đồng ý rõ
- Nhạc: chỉ dùng thư mục được phép; Audio Library từng dính bản quyền; AI Music (no commercial rights) chưa xác nhận license
- Nhận ảnh góp ý: xác định đúng mã video trước khi sửa (từng sửa nhầm V20 thay V09); giữ bản cũ v1/v2/v3; script ghép audio lấy hình bản mới nhất
- Chưa nghe audio thật/xem real-time thì phải nói rõ
