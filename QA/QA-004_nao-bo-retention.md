# QA-004
> Dùng ở Chặng 3 (storyboard) và QA. Là AI mô phỏng, không phải số đo thật. Số cổng/vòng hỏi theo WF-001, bỏ qua quy trình 13/15 bước nhắc trong bản gốc.
> Gốc: /Users/macbook/.claude/skills/creative-video/references/brain-simulation.md

# Giả lập não bộ người xem — dự đoán Retention

## 1. Dòng thời gian cảm nhận (mỗi giây t)
Từ khung hình + transcript + âm thanh + điểm cắt, ghi cho mỗi giây:

| Tín hiệu | Câu hỏi |
|---|---|
| Thay đổi hình | Có gì mới không? Shot đã đứng bao lâu? |
| Thông tin | Có thông tin mới hay lặp / dạo đầu? |
| Vòng tò mò | Câu hỏi nào đang treo? Vừa đóng vòng nào? |
| Cảm xúc | Bất ngờ, đồng cảm, buồn cười, căng thẳng, đẹp? |
| Độ rõ | Chữ đọc được? Nói quá nhanh? Thiếu ngữ cảnh? |
| Âm thanh | Lặng chết? Nhạc hụt? Giọng đều đều? |
| Tín hiệu quảng cáo | Lúc nào người xem nhận ra đây là quảng cáo? |

## 2. Chỉ số chú ý A(t) ∈ [0,100]
- **Hao mòn**: −5 đến −8/giây (Shorts/TikTok/Reels), −2 đến −3/giây (YouTube dài) nếu không có gì nạp lại.
- **Nạp lại**: cắt cảnh có nội dung mới +5..+10; thông tin/kết quả mới +8..+15; bất ngờ/cảm xúc mạnh +10..+20; mở vòng tò mò +10 và làm chậm hao mòn một nửa đến khi vòng đóng.
- **Phạt**: shot tĩnh > 3s −10; màn hình chờ/loading −15; lộ quảng cáo đột ngột −10 (người hoài nghi −20); chữ không đọc được −5; báo hiệu sắp hết ("tóm lại", end card) −10; im lặng > 0.5s −8.
- **Đóng vòng tò mò mà không mở vòng mới** → điểm rơi nguy hiểm.

## 3. Persona (trọng số mặc định, chỉnh theo learnings.md)
| Persona | Trọng số | Ngưỡng bỏ đi |
|---|---|---|
| Người lướt nhanh | 40% | A < 60, và đặc biệt khắt khe ở 0–3s |
| Người đúng đối tượng | 30% | A < 35 |
| Người hoài nghi | 20% | A < 50, bỏ ngay khi thấy claim phóng đại |
| Xem không tiếng | 10% | Chỉ tính tín hiệu hình + phụ đề |

## 4. Từ A(t) ra đường retention
Mỗi giây, xác suất bỏ của persona = hàm tăng theo (ngưỡng − A). Cộng theo trọng số → R(t). Hiệu chỉnh hình dạng theo chuẩn nền tảng: short-form thường mất 25–40% trong 3 giây đầu; giai đoạn 3–10s là "kiểm tra lời hứa".

## 5. Mẫu gây rơi cần quét có hệ thống
- Hook mở bằng chào hỏi / logo / ngữ cảnh dài
- Lời hứa ở hook không được thực hiện sớm
- Đoạn đệm trước nội dung chính
- Shot > 3s không chuyển động
- Màn hình chờ / loading trong demo
- Chuyển đột ngột sang "quảng cáo" mà không có cầu nối
- Trả lời câu hỏi chính quá sớm
- Bằng chứng không đọc được (chữ nhỏ)
- End card dài, tắt nhạc trước khi hết

## 6. Đầu ra bắt buộc
- Bảng dòng thời gian: giây · nội dung · A(t) · nhận định
- Đường R(t) mỗi giây (dùng cho biểu đồ)
- Danh sách điểm rơi: thời điểm · mức rơi · nguyên nhân · bằng chứng · mức tự tin
- Đường R'(t) của bản đã sửa (mô phỏng lại sau khi áp dụng đề xuất)
