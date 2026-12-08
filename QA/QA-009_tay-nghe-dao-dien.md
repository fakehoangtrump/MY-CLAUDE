# QA-009 Tay nghề đạo diễn (công cụ bên trong WF-001, không thêm bước)
Rút từ skill đạo diễn + video-motion (gói TRON-BO-SKILL, 2026-12-01). Chỉ dùng ở chặng 1, 3, 4, 5. Ngưỡng là quy ước lập kế hoạch, chưa đo; ghi kết quả thật vào LR-000.

## A. Brief như brief khách (chặng 1)
- Có: nơi đăng, thời lượng, mốc hiện từng phần, mỗi điểm giữ bao lâu, camera làm gì, màu nền + nhấn (#hex), font, nhịp, cách kết.
- 1 dòng **Điều chứng minh được** (1 thông điệp). Không bịa công dụng, số liệu, chứng thực.
- 1 dòng **Không: …** (chặn look mặc định: neon, gradient tím, glow vô cớ…), viết theo style đã chọn.
- Gắn nhãn đã biết / giả định / cần hỏi; chỉ hỏi điều làm đổi hướng (nhét vào form chặng 1).
- Chữ, số liệu, tên tách `copy.json`; sửa 1 dòng không dựng lại.
- Đoạn **cảm giác** cuối brief/style: mô tả như đạo diễn ("vào như có khối lượng", "đặt xuống như giấy rơi"), AI tự đổi ra easing/ms.

## B. Cấu trúc theo thời lượng (chặng 3)
- Social 6–15s: hook <1s, sản phẩm trước giây 3, 1 thông điệp, hiểu được khi tắt tiếng. Khung cuối quyết trước.
- Hero 15–30s: hook 2–3s → bối cảnh 3–6 → vấn đề 3–5 → sản phẩm vào 3–5 → payoff 3–5 → CTA 2–3.
- Mỗi Beat 1-1-1: 1 hành động, 1 chuyển động máy, 1 điểm chú ý. Mỗi Beat 1 **Read** (người xem hiểu gì, bao lâu).
- Không dùng chữ kể điều hình làm được.
- Chống slideshow: ranh giới cảnh có 1 vật đi xuyên qua (carry, không replace); độ dài shot chênh ≥4 lần; ≥1 quãng gần đứng yên; mỗi video nhịp riêng.

## C. Bảng điều phối đa lớp (mỗi video, chặng 3)
| Giây (ms) | Lớp dẫn | Hình/máy | Chữ | Motion | VFX | SFX | Nhạc | Giọng | Đồng bộ tại |
Luật: mỗi lúc 1 lớp dẫn, lớp khác lùi · chữ mới không trùng frame với cú máy mạnh/claim khác · mỗi điểm nhấn ghi frame đồng bộ · ô trống ghi "không" · thứ tự khóa: giọng/nhạc → mốc nhịp → hình → chữ+motion → VFX → SFX → mix · soát: tắt tiếng, chỉ nghe, xem trên điện thoại, tua chậm điểm nối.

## D. Ngân sách chữ (chặng 3)
Đọc tối thiểu = 0.3s/từ + 0.5s. Thẻ 3 từ 1.4s · 5 từ 2.0s · 7 từ 2.6s. Số thẻ tối đa: 6s → 4/3/2 · 15s → 10/7/5 · 30s → 21/15/11 (3/5/7 từ). Dùng ≈ một nửa trần. Thông tin bắt buộc theo luật tính trước; không vừa thì tăng thời lượng. ≤7 từ chính/khung.
Phụ đề VN: ≤42 ký tự/dòng, ≤2 dòng, ≤17 ký tự/giây; dấu hoa (Ề Ỗ Ự Ậ) không bị mặt nạ cắt; không chẻ từ ghép khi xuống dòng.

## E. Bảng điểm đạo diễn (chặng 3, trước Cổng 2; AI tự chấm, không phải số đo thật)
Móc 15 · Rõ ràng 15 · Sản phẩm 15 · Hình ảnh 15 · Ham muốn 15 · Cảm xúc 10 · Ghi nhớ 10 · Khả thi 5 = 100. ≥85 đưa bạn xem; 70–84 sửa; <70 làm lại ý. Ghi điểm + 3 lỗi nặng nhất đã sửa ở đầu storyboard.html.

## F. Lỗi video AI (chặng 3 phòng, chặng 4 sửa)
Mỗi triệu chứng 1 mã. 2 mã/clip → L5; ≥3 mã → đó là 3 shot.
| Mã | Triệu chứng | Sửa |
|---|---|---|
| F1 | mặt/đồ/màu thương hiệu trôi | clip 3–5s, keyframe gần hơn, tách; màu/logo chính xác thì ghép ảnh thật |
| F2 | slideshow | ≥2 lớp chuyển động (thân, vải/tóc, môi trường), chuyển trọng tâm |
| F3 | nhão, tan | bỏ máy hoặc chủ thể, 3–4s, vào gần |
| F4 | không làm động tác | 1 động từ nhìn thấy được |
| F5 | dừng giữa chừng | thêm câu "End with…", thời lượng khớp |
| F6 | máy loạn | 1 hành vi máy cho cả clip |
| F7 | lệch giữa shot | dùng last frame làm keyframe, cùng phiên |
| F8 | vật sai thời đại | sửa keyframe, nêu tên vật liệu cấm |
| F9 | người/vật thừa, nhân đôi | giới hạn số vật |
| F10 | tay, mắt, răng | vào gần/giấu, insert |
| F11 | chữ rác, watermark | dựng lại keyframe; thêm chữ ở hậu kỳ |
| F12 | sáng đổi | khóa hướng key trong keyframe |
| F13 | tốc độ sai/ramp | giảm motion, retime |
| F14 | lơ lửng, không trọng lượng | lập lại shot, chỉ cho thấy hậu quả |
| F15 | môi/âm lệch | 1 người 1 câu ≤6 từ, MCU+, ≤4s, hoặc giấu miệng |
| F16 | lệch look | khóa bảng màu, lens, cùng phiên |
| F17 | cắt đầu, sai khung | kiểm aspect, vào gần |
| F18 | khấc ở chỗ extend | che trong dựng |
| F19 | vật biến mất sau che khuất | tách, cắt ở che khuất |
Thang chi phí (rẻ → đắt): L1 sửa prompt · L2 tham số (giảm thời lượng/motion, khóa seed) · L3 sinh lại (tối đa 2) · L4 dựng lại keyframe · L4.5 video-to-video · L5 lập lại shot · L6 sửa dựng · L7 bỏ shot (nếu ngốn >~8% ngân sách).
**Ba gậy:** sau 3 lần hỏng đổi thiết kế, chọn đúng 1: ngắn 40–50% · vào gần 1–2 cỡ · chỉ giữ 1 chuyển động · tách 2 clip · first/last frame · thay bằng phản ứng/insert · đẩy hành động ra ngoài khung. Vẫn hỏng → dừng hỏi bạn (WF chặng 4).
Bất khả (đừng mua thêm lượt sinh): thao tác tay tinh kéo dài, tay thao tác sản phẩm có nhãn, chữ đọc được, tiếp xúc nhiều người, phản chiếu phức tạp, đám đông mặt nhất quán, đếm số chính xác. Cần thì dùng ảnh tĩnh + máy chạy, quay thật, hoặc viết lại Beat.
Một mã lặp 3 lần = lỗi quy trình: ghi vào LR-000 theo mã.

## G. Sửa ở Cổng 3 (V1)
Mỗi yêu cầu sửa kết bằng "giữ nguyên mọi thứ khác". Sửa đúng 1 phần tử (id/frame/cảnh); snapshot trước–sau chứng minh phần còn lại không đổi. Chuyển động nhanh >80 px/frame cần motion blur thật.

## H. Số chuẩn (nguồn: skill đạo diễn ref 29, rà 2026-12-01)
- Safe-zone 9:16 (1080×1920): quảng cáo hoặc chạy nhiều nơi x 65–940, y 270–1248 · chỉ đăng thường x 60–940, y 250–1470 · Meta Reels ads x 65–1015, y 270–1248 (nguồn bên thứ ba, xem trước trên nền tảng). Nền tràn khung; chỉ nội dung quan trọng phải trong vùng.
- Chữ trên khung 1080 ngang: tiêu đề ≥64px, phụ đề ≥44px, chú thích ≥32px; ≤2 họ font; font có bộ tiếng Việt.
- Âm: -14 LUFS (chấp nhận -16…-14), true peak ≤ -1 dBTP. Mix so với thoại=0: ambience -28..-18, foley -22..-14, SFX -16..-6, nhạc ≈-20 khi có thoại.
- Motion (30fps): phản hồi nhỏ 0.1–0.2s · chữ/thẻ vào 0.3–0.6s · ra = 65–75% thời lượng vào · di chuyển 0.4–0.8s · logo/cảnh lớn 0.8–1.5s rồi giữ ≥1s. Không nháy >3 lần/giây.

## I. QA thêm (chặng 4–5)
Giật frame (`ffmpeg -vf mpdecimate`, pts đều) · viền mask phóng to (không ám xanh, không mất tóc/tay) · chính tả + dấu tiếng Việt · so từng cảnh với storyboard (không placeholder) · VO không bị lấn, không cắt đột ngột cuối.

## J. Cờ rủi ro quảng cáo VN (nguồn thứ cấp 2026-12-01, không phải tư vấn pháp lý; tra văn bản gốc)
Chỉ khi dự án dính mỹ phẩm/sức khỏe: không claim hiệu quả khi chưa có hồ sơ chứng minh · không dựng trước/sau giả (kể cả bằng AI) · không dùng hình ảnh/tên cơ sở y tế, bác sĩ · KOL công khai tài trợ. Phương án thay: quay điều thấy được thật (kết cấu, thao tác, cảm giác dùng). Đi cùng PL-001.
