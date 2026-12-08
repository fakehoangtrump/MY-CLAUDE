# FM-02 Shorts gameplay quay màn hình (G1REC)
## Đọc trước
QA-006, QA-001, PL-001 + PL-002 (Google/YouTube), LR-000 (dòng 28/11 G1REC + công thức Foltyn), SP/G1REC (G1-00, G1-20, G1-30, G1-41).
## Skill
- Ch.3: storyboard-shot-breakdown, hook-splitter
- Ch.4–5: youtube-shorts-factory, short-form-video, jump-cut-pacing, text-over-footage, caption-word-reveal, remotion-captions, beat-sync-editing, ffmpeg
- Âm: sound-effects, audio-mastering-mixer. QA: video-qa
## Thông số đã dùng
25–27s, 9:16, 60fps, lô 10 (Dandy's World V01–05, Don't Splash V06–10); style YT-01..13. Cần bạn cung cấp quay màn hình (WF Ch.1).
## Kinh nghiệm (nguồn LR-000)
- Nêu tên game hot ngay giây đầu + Visual Hook 0.0s
- Dual Audio chỉ hiện ~1,3s rồi tắt (bỏ thẻ Internal riêng); Floating Button pop to giữa rồi về dock phải
- Caption đặt viền trên/dưới gọn để không che game
- Angle thắng của G1REC: Anti-lag/60FPS và âm thanh nội bộ rõ; không đầu tư angle Edit thuần (G1-41)
## Dự án mẫu
G1REC_271126_DandySplash, G1REC_281126_Roblox3Games

## Sự cố đã gặp (không lặp lại) — nguồn: comment bạn trả về, QA, LR-000, TP-10
- Còn dính UI app Roblox desktop/UI game → scale/crop video để bỏ UI; bỏ đoạn tôn giáo, nhạy cảm; coi chừng policy misleading và quảng cáo quá lố
- Video "bình bình": cần nhiều cảnh hành động/ném, zoom in-out, cut scale gần xa liên tục, VFX, effect; mỗi video 1 màu chữ + 1 font khác
- Floating Button hiện xuyên suốt (không dùng icon nhỏ cạnh bên); Dual Audio chỉ ~1,3s; cụm REC góc trên-trái và endcard: bạn đã chỉnh (REC khung trắng chữ đen nút đỏ; endcard bỏ chữ "Screen Recorder App"); bỏ dòng mờ ở đáy màn hình
- Sticker/crop: che giá Robux, chữ nhạy cảm (V02 Roblox3Games crop y=645)
- Cân âm theo LUFS từng stem (VO -14,5, game -22 + ducking), không nhân cố định; chỉ sửa audio thì remux -c:v copy
- Quái vật cần Jump Scare VFX + crop cận + đổi scale liên tục
