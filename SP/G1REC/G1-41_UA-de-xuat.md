# G1-41 hướng UA tiếp theo
Nguồn: https://app.notion.com/p/41de51c8943b81f6805ef0438251e620?pvs=204 · lấy 2026-11-27

## Đề xuất hướng đánh UA tiếp theo (Actionable Roadmap)

### 1. Chiến lược Geo: Tách luồng tối ưu theo bản chất kiếm tiền

1. **Tách nhóm Tây Ban Nha LATAM (Mexico làm mũi nhọn, mở rộng test Argentina, Colombia, Chile):** Chạy tối ưu **tCPA (Trial) / tROAS (IAP)** vì Mexico đã chứng minh có Convert thật và Argentina có phản hồi tốt với video người nói.
2. **Tái cấu trúc Brazil (Không đốt ngân sách tối ưu IAP đơn thuần):** Do 61% doanh thu G1REC đến từ quảng cáo và Brazil gặp rào cản thẻ thanh toán/Pix, hãy tách Brazil sang hướng **tối ưu AdROAS / IAA (quảng cáo)** với CPI rẻ, đồng thời test ngôn ngữ bản địa hóa sâu tiếng Bồ Đào Nha cho use-case đời thường (không chỉ game). Chỉ quay lại scale IAP tại Brazil sau khi kiểm tra lại mức giá PPP (giảm 40–60% so với giá US).
3. **Dùng UK (GB) làm bãi test tiếng Anh trước khi scale US:** UK có CPI thấp hơn US khoảng **20%–35%** nhưng hành vi trả tiền gần tương đương. Chốt creative thắng ở GB trước rồi mới đẩy ngân sách sang US.

### 2. Chiến lược Creative & Kênh: Đánh vào 3 trụ cột đã kiểm chứng

1. **Dồn lực vào 2 Angle đang Win (Search & Video):**
   - **Angle 1 — Anti-lag / 60FPS cho máy yếu:** _"Máy chậm vẫn quay mượt 60FPS, không giật lag"_ (nhân rộng từ khóa và kịch bản từ nhóm <code>Smooth Recording</code>).
   - **Angle 2 — Âm thanh nội bộ rõ, không mất tiếng:** _"Quay màn hình có tiếng rõ, không bao giờ mất âm thanh"_ (nhân rộng từ nhóm <code>BR_AUDIO</code>).
   - _Tiếp tục tắt/không đầu tư_ vào angle <code>Edit</code> thuần túy (đã chứng minh Cost/Trial gấp 2 lần và cạnh tranh trực diện với CapCut).
2. **Nhân bản Format đang Win (Talking-head / Store Listing Video) & Cắt giảm Bumper ngang:**
   - Tạo thêm **4–6 biến thể video người đứng nói thật (UGC / Presenter)** giữ nguyên cấu trúc dễ tin cậy như Store Video đang chạy tốt, chỉ thay đổi 3 giây đầu theo các insight: (1) Quay game không tụt FPS, (2) Ghi âm thanh nội bộ không bị câm, (3) Đổi giọng Voice Changer hài hước, (4) Không logo, dùng miễn phí.
   - Hạn chế đẩy ngân sách cho Bumper ngang (CPI cao, CVR thấp); nếu muốn test Bumper chỉ chạy ngân sách nhỏ bản **dọc 9:16**.
3. **Mở kênh mới cho Angle khác biệt hóa (Voice Changer):**
   - Vì **XRecorder và Vidma không có Voice Changer tích hợp**, hãy đưa angle _"1 clip – 7 giọng (Monster/Chipmunk/Baby)"_ sang test trên **TikTok / Reels (Meta)** và **mạng quảng cáo in-app game (AppLovin / Unity Ads / Mintegral)** — nơi bắt đúng tệp game thủ và có CPI rẻ hơn YouTube trong mùa Q4.

### 3. Điều kiện cần từ Product trước khi nhân ngân sách (Để nâng Trial Rate từ 0,46% lên > 1,5%)

- **Gỡ nghẽn phiên đầu:** Bỏ quảng cáo interstitial ngay sau khi thoát paywall onboarding; cho phép người dùng trải nghiệm quay xong ít nhất 1 clip mượt rồi mới đẩy đề nghị nâng cấp mạnh.
- **Sửa 3 lỗi làm mất niềm tin:** Bỏ mặc định xuất 480P khi người dùng chọn High; sửa lỗi paywall hiển thị tiếng Nhật trên máy tiếng Anh; đồng bộ Data Safety & kiểm tra rủi ro Families Policy.
- **Tối ưu lịch ngân sách Q4:** Từ cuối tháng 11 đến giữa tháng 12 ưu tiên **GAC Search (high-intent)** và test creative quy mô nhỏ để tránh bão giá thầu; dồn lực scale mạnh vào cửa sổ **25/12 – 05/01** kèm paywall Giáng sinh/Năm mới.

### 4. Bốn chỉ số nội bộ cần đội Product/BI bổ sung để chốt KPI Scale

1. **Retention D1 / D7 và Crash / ANR rate** thực tế trên máy Android tầm trung/thấp (Galaxy A, Xiaomi, Oppo).
2. **Bảng giá IAP thực tế theo từng Geo** (US, GB, MX, BR, JP, TR, VN) và **LTV D30 tách riêng IAP vs IAA** để tính trần CPI/tCPA chuẩn.
3. **Tỷ lệ rớt từng bước (Funnel Drop-off):** Install → Mở app → Qua Onboarding/Paywall → Bấm Quay → Xuất clip thành công.
4. **Hiệu quả ASO & Cross-promo:** Tỷ trọng Organic vs Paid, CVR trang Store từng Geo và lượng cài đặt kéo chéo từ hệ sinh thái Eco Mobile.
