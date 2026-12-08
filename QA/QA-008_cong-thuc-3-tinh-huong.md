# QA-008 Kịch bản "3 tình huống → giải pháp" (lập 01/12/2026)
Dùng khi: muốn kể chuyện kịch tính về vấn đề rồi đưa app làm giải pháp. Đây là khuôn tham khảo trong WF-001, không thay cổng nào: Cổng 1 chọn style trước khi viết kịch bản; Cổng 2 "Duyệt" storyboard trước khi dựng. WF-001, QA-006, QA-001, PL-001 được ưu tiên.

## 1. Nguồn
Reel IG DgXPgDjNUCG (kaiea_b75), 97,5s, 9:16, bán sách dạy con gái kỹ năng an toàn. Phân tích từ khung hình + phụ đề, chưa nghe audio. Người dùng đánh giá convert tốt; chưa có số retention/CTR kiểm chứng. Học cấu trúc, không chép lời, cảnh, nhân vật.

|Mốc|% |Phần|Việc nó làm|
|---|---|---|---|
|0–19s|0–20|TH1: người lạ mời nước (hồ bơi)|vào thẳng cảnh căng; bé từ chối, rời đi; người lớn trách "vô ơn"|
|19–32s|20–33|TH2: nhờ mang vali vào (ngoài cửa)|đổi bối cảnh, cùng khuôn, lý do hợp lý hơn|
|32–47s|33–48|TH3: quên kính, nhờ đọc nhãn thuốc (mall)|bẫy khó nhận ra nhất|
|47–55s|48–56|Lộ sản phẩm (sách "quà từ bố mẹ")|trả lời "sao con bé biết làm vậy?"|
|55–77s|56–79|Hoạt hình liệt kê kỹ năng|đổi chất liệu, giữ mắt|
|77–93s|79–95|Tay lật sách thật; vai trò phụ huynh|bằng chứng + lý do cảm xúc|
|93–97s|95–100|CTA|một câu|

## 2. Công thức
[TH1 → TH2 → TH3] → Lộ giải pháp → Cách nó làm được → Bằng chứng thật → Lý do cảm xúc → CTA

Mỗi tình huống: **Kích hoạt** (lời đề nghị/sự cố) → **Áp lực** (người khác ép, hậu quả sắp đến) → **Hành động đúng** → **Kết quả thấy được**.

## 3. Tư duy viết (làm theo thứ tự)
1. **Chọn 1 tệp** mỗi video. Ghi rõ người mua và người trong cảnh (có thể khác nhau).
2. **Chọn 1 nỗi đau** cụ thể, có thật trong tài liệu sản phẩm; hậu quả nói được bằng 1 câu.
3. **Tìm 3 khoảnh khắc** cùng nỗi đau: đổi nơi, người, lý do; xếp khó dần, cái đau nhất để cuối.
4. **Mở giữa hành động:** 1–2s đầu đã có xung đột; không chào, không giới thiệu, không logo.
5. **Thắng trước, giải thích sau:** người xem thấy kết quả rồi mới biết nhờ đâu. App phải thật sự là thứ làm nên kết quả đó.
6. **Cho người xem tự đặt câu hỏi** ngay trước đoạn lộ giải pháp, rồi trả lời.
7. **Đổi chất liệu:** cảnh người → đồ hoạ/motion → quay màn hình thật.
8. **Kéo về cảm xúc:** "không phải lúc nào cũng... nhưng bạn có thể..." rồi mới CTA.
9. **Phụ đề** từng từ, giữa khung ở phần cảnh; không che mặt.
10. **Tự soát:** bỏ app đi mà chuyện vẫn giải quyết được → viết lại. Hai tình huống giống nhau → đổi. Chỉ hứa điều app đã xác minh.

## 4. Khi dùng cho quảng cáo app
- Thời lượng theo dự án; co giãn theo % ở bảng trên. Ngắn quá thì 2 hoặc 1 tình huống.
- Gần nửa video chưa nhắc sản phẩm là rủi ro với app ads: test bản lộ sớm và bản lộ muộn.
- Mức nguy cơ thấp hơn an toàn trẻ em: bù bằng hậu quả cụ thể, thấy ngay.
- Không phóng đại nỗi sợ, không lời chứng thực giả; soát PL-001 + policy nền tảng đích.

## 5. Bảng điền
|Mục|TH1|TH2|TH3|
|---|---|---|---|
|Nơi, ai| | | |
|Kích hoạt| | | |
|Áp lực/hậu quả| | | |
|App làm gì (tính năng đã xác minh)| | | |
|Kết quả thấy được| | | |

Chung: tệp · nỗi đau 1 câu · câu hỏi trước khi lộ app · 3 tính năng · cảnh màn hình thật · câu cảm xúc · CTA.
Có số liệu thật sau khi chạy → ghi LR-000.
