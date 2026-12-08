# FM-06 UGC người nói AI theo persona (G1REC Insights)
## Đọc trước
QA-006, QA-001, QA-003 (phễu/persona), PL-001, SP/G1REC (G1-11..G1-15 tệp, G1-41 đề xuất: 4–6 biến thể UGC/Presenter giữ cấu trúc Store Video, chỉ đổi 3s đầu).
## Skill
- ugc-ad-foundations, ugc-scripting, ugc-hooks, ugc-problem-solution, ugc-screen-demo, hook-variations
- Người nói: ai-presenter, talking-avatar-video (hoặc plugin creatify-ad-agent đã bật: skill ad-agent)
- Chữ/QA: caption-word-reveal, video-qa
## Thông số đã dùng
Thư mục Insights: 29 video, persona (Lucas, Valeria, Mateo, Emre, Jamal) × V1–V5, chủ yếu 9:16, một số 16:9; có ugc_scripts_v1/v2, ugc_storyboard_v1, copy.json.
## Kinh nghiệm
- Chỉ đổi 3 giây đầu theo insight (quay game không tụt FPS; ghi âm nội bộ không câm), giữ cấu trúc đáng tin
- Gen AI trả phí: báo giá chờ đồng ý
## Dự án mẫu
G1REC_011226_Insights

## Sự cố đã gặp (không lặp lại) — nguồn: comment bạn trả về, QA, LR-000, TP-10
- CTA có khung viền dễ dính policy → CTA chữ thường, bỏ khung; xem 5 CTA khác nhau, duyệt riêng phần CTA
- Ghép 5 video người với Body + CTA khác nhau + nhạc; trước khi gen phải hỏi ≥20 câu bằng selection box
- Chỉ đổi 3s đầu theo insight; mỗi persona khác nhau, không dùng lại footage
- Gen AI trả phí: báo giá chờ đồng ý
