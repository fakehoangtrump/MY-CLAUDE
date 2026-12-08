# TP-09 Review Play Store ThemePik (số liệu thật từ file người dùng đưa, lấy 2026-11-27)
Nguồn: ~/Downloads/content_column.csv (EN, 5.137 review, 2023-05 → 2026-11-24; file "(1)" trùng 100%) + content_column (2).csv (store tiếng Indonesia, 4.426 review, 2023-06 → 2026-11-25; ~55% tiếng Indonesia, ~45% tiếng Anh). Cột: ngày, nội dung, lượt thích. KHÔNG có sao, quốc gia, phiên bản → không tính được điểm sao.
Giới hạn: đếm theo từ khóa (có thể lệch ±), >50% review ≤15 ký tự ("good", "bagus"). Mẫu là review có chữ, không đại diện toàn bộ.
Phân bố theo năm: EN 2023:1.575 · 2024:2.160 · 2025:478 · 2026:924. ID 2023:749 · 2024:1.444 · 2025:340 · 2026:1.893 (ID tăng mạnh 2026).
## Tổng quan cảm xúc (từ khóa)
- Từ khen: EN 2.808/5.137 (55%), ID 3.117/4.426 (70%) · từ chê nặng: EN 171 (3,3%), ID 42 (0,9%). Rất thiên khen.
## Nỗi đau (số review khớp từ khóa, EN | ID)
|Chủ đề|EN|ID|Ghi chú|
|---|---|---|---|
|Chê quảng cáo nhiều/ép xem|141|154|ID: "iklan" ~8% review nhắc|
|Khen ít quảng cáo hơn app khác|176|22|EN: lợi thế cạnh tranh thật|
|Gói/đăng ký/trả phí|106|88|"harus bayar", "prabayar"|
|Coin/crown/điểm|62|16|theme có vương miện = xem quảng cáo 30s/icon|
|Pin/lag/nóng|24|68|ID nặng hơn (máy tầm thấp)|
|Icon không đổi hết app / thiếu icon|15|10|"chỉ YouTube được, còn lại không"|
|Icon thành widget/shortcut, nháy logo app|11|3|"logo app hiện nửa giây khi mở"|
|Widget biến mất/lỗi|12|3|"gagal membaca aplikasi"|
|Khó gỡ app|1|7|người dùng gỡ icon, app lại mở|
|Tiền bị trừ/hoàn tiền|17|21|⚠ ID: nhắc ví điện tử, trừ tiền sau khi xóa|
|Xin thanh tìm kiếm|18|0||
|Xin tùy chỉnh widget/ảnh thư viện/resize|26|3||
|Xin thêm theme/icon|22|16||
## Trích dẫn nổi bật (thích nhiều nhất)
- EN 1.142 like (2023-11): "no search bar, very few options, ads not annoying, easy to close"
- EN 826: "best icon changer… ads minimal… only wait a second or two… 95% options free"
- EN 388: "theme with a crown → watch 30s ad for each individual icon"
- EN 296: "when I install an icon it doesn't actually change the app, it just makes a widget, but I'm fine"
- EN 252: widget medium/large kích thước không vừa
- ID 249: "banyak iklannya tapi bagus"; ID 210: "harus pakai coin… beberapa iklan kuota langsung habis"
- ID: "icon nya ga semua berubah", "hilang saat dipindahkan", "logo aplikasi ini muncul sepersekian detik, tidak estetik"
- ID 2026-10: "tiap ada uang di e-wallet otomatis terbayar ke apk ini", "uang saya TF ke apk ini… tolong dikembalikan" (cần kiểm: đăng ký tự gia hạn/ trừ tiền)
## Kết luận cho UA/creative
1. Điểm bán thật: ít quảng cáo hơn đối thủ (EN), đẹp/aesthetic, miễn phí đa phần, dễ dùng, "app này chạy được, hầu hết app khác không".
2. Rủi ro claim: không nói "đổi icon thật/mọi app", "không quảng cáo", "miễn phí 100%" (có coin/crown, gói trả phí).
3. Kỳ vọng nên chỉnh trong video: ghi rõ icon tạo qua shortcut/widget; không che nháy logo; không hứa pin/không lag trên máy yếu.
4. ID: nhạy quảng cáo/kuota/giá, pin, máy yếu, và khiếu nại trừ tiền → cần thông điệp "xem quảng cáo ngắn để mở khóa" thay vì "free hoàn toàn"; tránh angle trả tiền.
5. EN: cơ hội nội dung: search bar thiếu, widget ảnh từ thư viện, resize widget → tính năng DIY/photo widget là điểm đáng khoe.
6. Tín hiệu mùa vụ/cá nhân: người dùng khen "bosan tema HP polos" (chán giao diện trơn) là insight Tệp 4.
## Cần làm tiếp
- Xuất thêm cột sao + quốc gia + version từ Play Console để tách theo sao/nước/phiên bản.
- Đọc review 1–2 sao riêng để xác nhận mức nghiêm trọng của "trừ tiền".
