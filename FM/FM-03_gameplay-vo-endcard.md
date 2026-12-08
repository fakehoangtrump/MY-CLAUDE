# FM-03 Gameplay + VO + endcard (G1REC, 1 video/lần)
## Đọc trước
QA-006, QA-001, QA-002, PL-001 + PL-002, SP/G1REC.
## Skill
- Ch.1–3: creative-brief, storyboard-shot-breakdown
- Ch.4: remotion-best-practices + remotion-multimedia hoặc hyperframes; elevenlabs, voiceover (VO); caption-animation; sound-design
- QA: video-qa, video-review-loop
## Thông số đã dùng
~45s gồm endcard 5s có sẵn; 9:16 1080×1920; Shorts+TikTok+Reels (safe-zone x65–940, y270–1248); audio gốc game + VO ElevenLabs. V1 chạy thử trước.
## Kinh nghiệm
- Brief ghi: "Điều chứng minh được" + dòng "Không:" (không logo Roblox, không claim "không lag/không quảng cáo", không nhắm trẻ em, không CTA có khung)
- Chữ/số liệu tách copy.json; Animation Prompt từng Beat trước khi dựng
- V1 trình duyệt cổng 3 trước khi nhân bản
## Dự án mẫu
G1REC_041226_AnimalHuntRec, G1REC_041226_RobloxTutorial

## Sự cố đã gặp (không lặp lại) — nguồn: comment bạn trả về, QA, LR-000, TP-10
- Aura/glow quanh avatar Roblox là rủi ro policy lớn nhất; matte rách tóc/súng (F19) → dùng glow dạng plate + viền sáng
- Không lộ kết quả (số xúc xắc/Luck/mục tiêu) ở bất kỳ frame nào — kiểm từng frame; không che chữ "Legendary" của game; nháy ≤3 lần/s
- Không thêm khung/nút/"Download"/CTA có khung vào endcard có sẵn; không claim "không lag/không quảng cáo"/logo Roblox; tệp mục tiêu <13 tuổi nhạy policy
- HUD/panel không được giống nút bấm; mốc thời gian từ sheet có sai số ±1s → xác nhận khung đầu/cuối trước khi cắt
- Điểm đạo diễn storyboard ≥85; ghi 3 lỗi nặng đã sửa (hook yếu, cắt rời rạc, sản phẩm chỉ ở endcard)
