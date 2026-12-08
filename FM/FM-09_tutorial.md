# FM-09 Creative dạng Tutorial (gameplay/app + VO + endcard)
Nguồn: G1REC_041226_AnimalHuntRec (6 video, 46s, 9:16, 60fps), 04/12/2026. Chưa có số liệu quảng cáo thật. Chỉ là công cụ trong WF-001. Đọc kèm QA-011 (kinh nghiệm), FM-03, QA-006, QA-001, PL-001/002.

## Footage
- Tutorial app: ưu tiên quay thật có tay cầm máy; thiếu mới dùng ảnh PNG UI và phải hỏi (QA-011)
- Lập bảng mốc sự kiện nguồn (±1s) trước storyboard; không dùng đoạn có màn hình cá nhân (chat, Gmail)
- Đoạn mở đầu không được tĩnh. Crop bỏ chữ UI thừa của game (ZOOM IN/OUT: crop chặt ~16%)

## Cấu trúc đã dùng ở lô 46s (tham khảo; chuẩn hiện tại: QA-011, ≤30s)
- 0–34.5s: Hook → soi/chọn → hành động → chờ → reveal
- 34.5–40s: lượt thứ 2 KHÔNG lộ kết quả, chớp trắng → đen "?"
- 40–46s: endcard (5s + giữ 1s), không phủ lớp nào. Thiếu lượt 2 hoặc endcard = bị chê ngắn
- Lớp xuyên suốt: 4 góc khung, REC + đồng hồ, floating menu đủ 5 icon mép phải, caption nảy từng từ (không viết hoa hết)

## Nhiều video trong một dự án
- Mỗi video khác: hook, tình huống, giọng VO, nhạc, style HUD, kiểu quét (đã dùng: LED 3D/sonar dọc, glitch/tia dọc, kính băng/sóng tròn, nhiệt/vạch đỏ, CRT/radar, vàng cảnh báo/dải chéo)
- VO có câu nhắc app tự nhiên: "Thanks to G1REC, I can record my game"

## Hiệu ứng người dùng thích / chê
- Không đoạn nào trống quá ~3s: mỗi câu VO phải có hành động trên hình
- Chọn mục tiêu: bracket thu vào + chớp + vòng sóng
- Dồn chú ý: zoom từng mục tiêu
- Loại mục tiêu: popup thẻ rồi xé toạc + nhãn (COMMON, BORING)
- Blur, làm tối, khoanh vùng: cấm; chỉ zoom (QA-011)
- Phóng HUD/thông tin đủ to để đọc

## Cấm / policy
- Không dấu X đỏ gạch lên hình; không hook xúc xắc/may rủi (thân video giữ nếu là gameplay gốc, đã được duyệt)
- Không CTA có khung
- Nhạc AURA FARM ghi "NO COMMERCIAL RIGHTS": nhắc trước khi chạy trả phí

## Chuyển động và âm thanh
- KHÔNG slow-motion, KHÔNG nội suy mượt (minterpolate). Nguồn ngắn hơn beat: phát 1×, giữ khung cuối + đẩy zoom nhẹ; nguồn dài hơn: tua nhanh
- 30fps bị chê giật: xuất 60fps
- Nhạc lấy đoạn bốc nhất (đo năng lượng), duck theo VO; game audio nhỏ; −14 LUFS, peak ≤ −1 dBTP
- Xuất 1080×1920, CBR 25000 kbps

## Dựng (bài học kỹ thuật)
- Dựng song song theo đoạn trên 8 lõi (mẫu: dự án trên, build/build3.py + build2.py); mỗi lúc 1 video
- Test khung hình các hiệu ứng trước khi dựng cả lô
- Không chạy 2 tiến trình cùng ghi 1 file (đã hỏng video); dừng task nền xong phải kiểm tra tiến trình còn sống
- Âm thanh phải apad đủ độ dài video, không mux bằng -shortest (đã mất 1s cuối)
- Kiểm ffprobe số khung (46s = 2760) trước khi gửi
- VO Creatify: viết số bằng chữ số, tránh từ đồng âm (roll/role, tick tock/TikTok) vì bị kiểm tra phiên âm loại; ~0.1 credit/câu
- Bản gửi xem: nén 720p (<30 MB)

## Làm việc với người dùng
- Dựng xong video nào gửi ngay video đó, gom feedback rồi sửa một đợt
- Tên file: theo WF-001 mục 2 (đọc lại mỗi lần)
