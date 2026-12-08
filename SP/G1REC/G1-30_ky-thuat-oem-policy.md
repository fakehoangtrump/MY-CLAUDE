# G1-30 kỹ thuật, OEM, rủi ro policy
Nguồn: https://app.notion.com/p/41de51c8943b81f6805ef0438251e620?pvs=204 · lấy 2026-11-27

## Bổ sung kỹ thuật app, OEM đối thủ & rủi ro chính sách

### Nền tảng, dung lượng & phạm vi bản địa hóa

- **Nền tảng:** G1REC hiện phân phối **thuần Android** (Google Play); chưa có bản iOS cùng tên trên App Store (Eco Mobile chỉ phát hành các app tiện ích ảnh/PDF khác trên iOS) **\[Xác minh\]**.
- **Dung lượng cài đặt (APK/AAB):** Khoảng **76,1 MB – 96,9 MB** tùy kiến trúc thiết bị **\[Ước tính từ kho APK\]** — mức dung lượng tương đối nặng đối với tệp máy Android phổ thông 32–64GB tại LATAM và SEA, dễ ảnh hưởng tới tỷ lệ cài đặt (Install rate) qua mạng di động.
- **Bản địa hóa (Localization):** Ngoài tiếng Anh và tiếng Việt, dữ liệu nội bộ cho thấy app đã triển khai nội dung/SKU cho **Bồ Đào Nha (Brazil), Tây Ban Nha (Mexico/Argentina), Thổ Nhĩ Kỳ** (<mention url="https://app.notion.com/p/3fbe51c8943b803d99b5de7f294c38ab">G1REC - STORE VIDEO SCRIPT</mention>) và **Nhật Bản** (có SKU riêng và lỗi hiển thị paywall tiếng Nhật).

### Đối thủ trình quay tích hợp trên OEM Trung Quốc (Xiaomi, Oppo, Vivo, Realme)

Tại các thị trường trọng điểm Android (VN, SEA, LATAM), đối thủ lớn nhất không chỉ là Samsung One UI mà là trình quay sẵn của nhóm hãng Trung Quốc:

| Hãng / Hệ điều hành | Hỗ trợ 60FPS | Âm thanh nội bộ | Hạn chế thực tế (Cơ hội cho G1REC) |
| --- | --- | --- | --- |
| **Xiaomi (HyperOS/MIUI)** | Có (bị ép về 30FPS trên chip giá rẻ) | Hệ thống / Mic / Cả hai | Quản lý RAM nền cực gắt, dễ tự tắt khi quay dài. |
| **Oppo (ColorOS)** | Có (1080p/60FPS) | Hệ thống / Mic / Cả hai | Giảm xung khi nóng máy gây tụt khung hình biến thiên (VFR stutter). |
| **Realme (Realme UI)** | Có (tùy chip) | Hệ thống / Mic | Nhiều bản cũ không cho thu đồng thời Mic + Tiếng game. |
| **Vivo (Funtouch OS)** | Có | Có | Dễ lệch tiếng (audio drift) với clip dài; chặn ghi âm VoIP. |

_Điểm rút ra:_ Dù OEM đã có trình quay sẵn, nhóm người dùng **máy yếu/đời cũ (Android 9–10, Samsung A-series không có sẵn quay màn hình)** hoặc cần **quay mượt 60FPS không tụt khung hình + thu song song tiếng game & mic + đổi giọng + facecam** vẫn là khoảng trống khai thác tốt.

### Rủi ro chính sách Google Play (Families Policy & Data Safety)

- **Mâu thuẫn Data Safety & ****<code>AD_ID</code>**** / Topics API:** Màn hình xin quyền trong app cam kết _"not to collect or share your personal data to any third parties"_, nhưng manifest lại khai báo <code>AD_ID</code> và <code>Topics API</code>. Theo quy định Google Play, ứng dụng chỉ được khai báo _"Does not collect or share data"_ khi **không có bất kỳ SDK nào** truyền định danh thiết bị hay telemetry ra ngoài **\[Xác minh quy định\]**.
- **Rủi ro Families Policy (Mixed Audience):** Do tệp người dùng cốt lõi có lượng lớn trẻ em 8–15 tuổi (Roblox, Toca Boca, Minecraft), nếu Google Play xếp G1REC vào nhóm _Mixed Audience_ hoặc _Child-directed_, việc sử dụng <code>AD_ID</code> và <code>Topics API</code> mà **không có màn hình hỏi tuổi trung lập (Neutral Age Screen)** và **Self-Certified Ads SDK** sẽ dẫn đến nguy cơ **từ chối cập nhật hoặc gỡ app**.
- **Nguyên tắc bắt buộc cho UA:** Không nhắm mục tiêu theo độ tuổi dưới 13, không dùng hình ảnh/nhân vật game trẻ em (Roblox/Toca Boca) làm yếu tố nhận diện chính trên Store Listing hoặc Creative nếu không muốn bị gắn cờ Families Policy.

---
