# G1-40 số liệu camp, benchmark
Nguồn: https://app.notion.com/p/41de51c8943b81f6805ef0438251e620?pvs=204 · lấy 2026-11-27

## Hiện trạng UA nội bộ & Benchmark thị trường (Cơ sở chọn hướng đánh UA)

### 1. Tổng hợp dữ liệu chiến dịch thực tế **\[Dữ liệu nội bộ\]**

Tổng hợp từ <mention url="https://app.notion.com/p/423e51c8943b8020bee9c4350d1825d4">G1REC - ĐÁNH GIÁ CAMP</mention> và <mention url="https://app.notion.com/p/41ae51c8943b80f79759fe31aaee0f34">G1REC - CHECK CAMP</mention> (tháng 11/2026):

- **Camp Search BR–MX (tối ưu Trial):**
  - **Hiệu suất phễu rất thấp so với chuẩn ngành:** Trial rate dao động **0,33% – 0,46%** (24 Trial gần nhất); **Payrate trên Install cực thấp (\~0,06% trong khung 14 ngày)**.
  - **Phân hóa rõ rệt Mexico vs Brazil:** Brazil cắn ngân sách nhiều hơn và có CPI rẻ hơn, số Trial ngang Mexico nhưng **gần như không ra Convert (0 Convert trong 1 tuần)**; ngược lại, **Mexico có tỷ lệ Convert và Payrate vượt trội hơn hẳn**.
  - **Nhóm Angle Thắng vs Thua:**
    - **Thắng — Anti-lag / 60FPS (****<code>Smooth Recording</code>****):** Các text asset mang lại nhiều Trial, Cost/Trial rẻ và có Convert thật gồm: _"Grave em 60fps sem o vídeo ficar travado"_ (rẻ đột biến), _"Grave liso, sem travar durante a gravação"_, _"Grave sem o celular ficar lento"_ (BR); _"Cel Lento? Graba Súper Fluido"_, _"Graba la pantalla sin lag y sin trabarse"_, _"Graba liso, sin que se trabe al grabar"_ (MX — có Convert).
    - **Thắng — Audio không mất tiếng (****<code>BR_AUDIO</code>****):** _"Gravador de tela com áudio que não some"_ + video ngang là asset cắn tiền chính, Cost/Trial ổn định và kéo nhiều Trial nhất tại BR.
    - **Thua — Chỉnh sửa video (****<code>Edit</code>****):** Ra Trial chậm, **Cost/Trial cao gấp đôi** các nhóm khác → đã tắt để dồn ngân sách.
- **Camp Video CPI (US & GB) và Asset YouTube:**
  - **Video Bumper ngang (Unskippable):** Cắn tiền tốt trên YouTube nhưng **CPI tăng cao, CVR và View-through conversion đều thấp** hơn đáng kể so với asset truyền thống.
  - **Video dạng người đứng nói (Store Listing Video):** Hiệu suất rất tốt, **Cost/Trial thấp**; ghi nhận tín hiệu tích cực từ cả **Argentina và Mexico**.

### 2. Giải mã thị trường: Vì sao Brazil không Convert & Benchmark UA Android **\[Ước tính ngành\]**

- **Rào cản thanh toán tại Brazil (Yếu tố Pix):** Tại Brazil, 75–90% người trưởng thành thanh toán qua **Pix** (chuyển khoản tức thì một lần) và tỷ lệ người dùng Android phổ thông có thẻ tín dụng quốc tế để trả phí gia hạn định kỳ (recurring billing) trên Google Play thấp hơn kỳ vọng. Kết hợp với việc chưa tối ưu giá theo sức mua địa phương (PPP) và rào cản văn hóa mạng riêng biệt (tiếng Bồ Đào Nha bản địa khác hoàn toàn Mỹ Latin nói tiếng Tây Ban Nha), user Brazil bấm cài/thử nhiều nhưng rớt mạnh ở bước trừ tiền thật.
- **Khung tham chiếu Benchmark UA Android (Utilities & Video Editors):**

| Chỉ số (Android) | US | UK (GB) | Brazil / Mexico | Phần còn lại LATAM (AR, CO, CL...) |
| --- | --- | --- | --- | --- |
| **CPI Benchmark (Utilities)** | $2,00 – $4,50 | $1,50 – $3,20 | $0,30 – $0,80 | $0,20 – $0,50 |
| **CPI Benchmark (Video Editors)** | $2,50 – $5,50 | $2,00 – $4,00 | $0,45 – $1,10 | $0,30 – $0,75 |
| **Install-to-Trial (Utilities)** | 4,0% – 8,0% | 3,5% – 7,0% | 2,5% – 5,0% | 2,0% – 4,0% |
| **Install-to-Trial (Video Editors)** | 2,5% – 5,0% | 2,0% – 4,5% | 1,5% – 3,5% | 1,0% – 3,0% |
| **Trial-to-Paid (Ước tính)** | 30%+ | 25% – 30% | \< 15% (cần giá PPP) | \< 15% |

_Đối chiếu với G1REC:_ Trial rate hiện tại ở LATAM (**0,46%**) đang thấp hơn **3–6 lần** so với benchmark ngành (1,5%–3,5%). Điều này chứng tỏ **nút thắt lớn nhất hiện tại nằm ở phễu sau cài đặt (onboarding paywall + interstitial + 6 bước cấp quyền + giá chưa hợp PPP)** chứ không chỉ ở khâu chạy ads.

### 3. Chiến lược UA của đối thủ & Tính mùa vụ (Seasonality)

- **Cách đối thủ phân bổ kênh:** **Google App Campaigns (Search)** là trụ cột bắt nhu cầu có sẵn (high-intent); **Meta & TikTok (UGC/Spark Ads)** đánh tệp lạnh bằng hook giải quyết lỗi kỹ thuật hoặc mẹo điện thoại; **AppLovin / Mintegral / Unity Ads** (rewarded video trong game) dùng để scale volume giá rẻ đúng tệp game thủ.
- **Tính mùa vụ Q4 & Cửa sổ cuối năm:**
  - **Tháng 11 – giữa tháng 12:** Giá thầu (CPI) trên Meta/YouTube bị đẩy lên đỉnh điểm do ngành thương mại điện tử và game đốt ngân sách Black Friday/Giáng sinh.
  - **25/12 – 05/01 (Post-Christmas Device Spike):** Cửa sổ vàng của ngách Utilities/Video — ngân sách bán lẻ hạ nhiệt giúp CPI giảm, trong khi hàng triệu máy Android mới kích hoạt tìm cài app quay màn hình/chỉnh sửa video. G1REC đã có sẵn bộ asset paywall Giáng sinh trong APK để đón sóng này.

---
