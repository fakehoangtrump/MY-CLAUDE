# VT-50 VoiceTap × "3 tình huống → giải pháp" (lập 01/12/2026)
Đọc cùng: QA/QA-008 (công thức), VT-00, VT-32. Đây là đánh giá độ hợp, **chưa phải kịch bản** (qua Cổng 1 mới viết).

**Kết luận:** hợp. Vấn đề gốc: lời nói trôi mất rồi phải trả giá.

|Yếu tố gốc|Với VoiceTap|
|---|---|
|Nguy cơ rất cao|Thấp hơn (mất điểm, sót việc, bị trách): cần hậu quả thấy ngay|
|3 tình huống cùng khuôn|Hợp|
|Thắng trước, lộ sau|Được hỏi lại → trả lời đúng → mới lộ app|
|Lộ sản phẩm muộn|Rủi ro: test bản sớm/muộn|
|Hoạt hình + sản phẩm thật|Quay màn hình: bấm ghi → chữ → xuất PDF|

|Tệp (1 video 1 tệp)|3 tình huống gợi ý|Ưu tiên|
|---|---|---|
|Đi làm, họp trực tiếp (VT-11)|sếp giao việc nhanh; khách đổi yêu cầu miệng; cuối họp bị hỏi "ai nhận việc này?"|1: tài liệu ưu tiên, khoảng trống thị trường|
|Sinh viên (VT-12)|giảng quá nhanh; dặn phần thi cuối giờ; họp nhóm cãi nhau ai nhận gì|2|
|Khó tập trung (VT-16)|nghe câu sau quên câu trước, 3 bối cảnh|sau: dễ chạm policy sức khỏe|

## Tính năng dùng được (VT-00)
Ghi 1 chạm không giới hạn, ghi nền/tắt màn hình, widget, giảm ồn, transcribe 99+ ngôn ngữ, speaker labels, cắt, tag, xuất PDF/Word, backup Drive.

## Cấm / chưa được nói
- Ghi lén để "bắt bài": người trong cảnh phải thấy hoặc được báo đang ghi.
- Chính xác 100%, ghi cuộc gọi, hợp pháp mọi nơi, không ai biết.
- Tóm tắt AI/action items, offline, giới hạn free: **chưa xác minh**, kiểm trên app trước (có tóm tắt thì phần giải pháp mạnh hơn).

## Cần chốt khi mở dự án
Nền tảng, thời lượng, ngôn ngữ, số video → WF-001.
