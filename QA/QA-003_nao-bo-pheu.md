# QA-003
> Dùng ở Chặng 3 (storyboard) và QA. Là AI mô phỏng, không phải số đo thật. Số cổng/vòng hỏi theo WF-001, bỏ qua quy trình 13/15 bước nhắc trong bản gốc.
> Gốc: /Users/macbook/.claude/skills/video-motion/pipeline/brain-sim.md

# Giả lập não bộ người xem — theo phễu marketing

Mục tiêu: trước khi đưa người dùng, tự đóng vai người xem ở TỪNG TẦNG của phễu marketing, "xem" nội dung
từng giây và đánh giá mức thuyết phục với từng tầng. Đây là ước đoán định tính, không thay cho test thật.

## Bước 1 — Dựng persona theo tầng phễu (từ `01-research/research.md`)
Mỗi tầng ít nhất 1 persona (tầng nào là tệp chính thì 2 persona: một dễ tính, một hoài nghi).
Mỗi persona ghi: tên, tuổi, nghề, nền tảng đang lướt, tâm trạng lúc lướt, nỗi đau, điều họ đã biết,
điều khiến họ nghi ngờ, câu họ nói trong đầu khi thấy quảng cáo.

| Tầng | Mức nhận biết | Họ là ai | Câu hỏi trong đầu | Nội dung phải làm được |
|---|---|---|---|---|
| T1 — Đầu phễu (TOFU) | Chưa biết vấn đề / chưa biết loại sản phẩm | Đang lướt giải trí, không tìm mua | "Cái này liên quan gì tới mình?" | Dừng lướt, nhận ra vấn đề của mình, tò mò |
| T2 — Đầu phễu | Biết vấn đề, chưa biết có giải pháp kiểu này | Có nỗi đau, chưa tìm hiểu | "Có cách nào xử lý không?" | Gọi đúng nỗi đau, giới thiệu loại giải pháp |
| T3 — Giữa phễu (MOFU) | Biết loại sản phẩm, chưa biết thương hiệu này | Đã xem đối thủ, đang so sánh | "Sao phải chọn bên này?" | Khác biệt rõ, bằng chứng, lý do tin |
| T4 — Cuối phễu (BOFU) | Biết tên thương hiệu nhưng còn phân vân | Đã xem fanpage/website, chưa mua | "Có đáng tiền không? Có rủi ro gì?" | Gỡ rào cản: giá, kết quả, cam kết, review thật |
| T5 — Cuối phễu | Sẵn sàng / khách cũ | Chỉ cần lý do để hành động ngay | "Mua ở đâu, ưu đãi gì, bao giờ hết?" | Offer, CTA rõ, khẩn cấp hợp lý |
| (Kiểm duyệt) | — | Người duyệt quảng cáo của nền tảng | "Có vi phạm gì không?" | Đối chiếu `policy-check.md` |

Ghi rõ video này đang nhắm tầng nào là CHÍNH (theo câu trả lời vòng 1). Một video không cần thắng mọi tầng,
nhưng phải thắng tầng chính và không làm tầng khác thấy khó chịu/lừa dối.

## Bước 2 — Chạy từng persona qua nội dung theo dòng thời gian
Mốc: 0–1s, 1–3s, 3–7s, giữa, trước CTA, CTA. Mỗi mốc ghi 1 câu độc thoại trong đầu persona và:
- Dừng lướt? (hook phá được nhịp lướt không — hình, chữ, âm thanh đầu tiên)
- Hiểu ngay khi tắt tiếng? (80%+ xem không bật âm)
- Thấy liên quan tới mình? (đúng tầng nhận biết — T1 không hiểu thuật ngữ sản phẩm; T4 chán nếu bị giải thích lại từ đầu)
- Tin không? (bằng chứng, người thật, cụ thể)
- Muốn xem tiếp? (câu hỏi treo, thay đổi thị giác mỗi 1.5–3s)
- Bước tiếp theo của họ là gì? (T1: theo dõi/ghi nhớ; T3: tìm hiểu thêm; T4–T5: nhắn tin/mua)

## Bước 3 — Chấm điểm 0–10 cho mỗi persona
| Tiêu chí | Ý nghĩa |
|---|---|
| Dừng lướt | 3 giây đầu |
| Rõ ràng | hiểu thông điệp không cần âm thanh |
| Liên quan | đúng nỗi đau và đúng mức nhận biết của tầng |
| Tin cậy | bằng chứng, giọng điệu không quá đà |
| Cảm xúc | tò mò, đồng cảm, thích thú |
| Giữ chân | dự đoán % xem đến cuối |
| Thuyết phục | mức tiến xuống tầng phễu tiếp theo (T1→T2… T5→mua) |
Ghi giây dự đoán persona bỏ đi và lý do.

## Bước 4 — Tổng hợp theo phễu và sửa
- Bảng tầng × tiêu chí, điểm trung bình mỗi tầng.
- Sơ đồ phễu: mỗi tầng ghi "bao nhiêu % persona tầng này tiến xuống tầng dưới" (ước đoán) + lý do rơi.
- Đường cong giữ chân dự đoán cho tầng chính: % còn lại ở 1s, 3s, 25%, 50%, 75%, 100%.
- Top 3 điểm yếu theo tầng + cách sửa cụ thể (viết lại câu, đổi hình, đổi nhịp, thêm bằng chứng).
- Ngưỡng đạt: tầng chính TB ≥ 7 và Dừng lướt ≥ 7; không tầng nào thấy bị lừa/khó chịu (Tin cậy ≥ 5);
  persona tầng chính không bỏ trước giây 3.
- Nếu một video cố phục vụ mọi tầng mà điểm tầng chính thấp → đề xuất tách thành các phiên bản theo tầng
  (ví dụ bản TOFU kể vấn đề, bản BOFU tập trung offer + review).
Sửa → chạy lại tối đa 3 vòng; sau đó báo người dùng điểm còn yếu.

## Với storyboard và video
- Storyboard: chấm theo từng frame (hình có tự kể không, chữ đọc kịp không: ≥ 0.3 s/từ, điểm nhìn có bị phân tán không).
- Video: xem snapshot thật + nghe audio/transcript, chú ý nhịp cắt, độ dài chữ, CTA.

## Lưu: `brain-sim.md` trong thư mục của cổng tương ứng.
