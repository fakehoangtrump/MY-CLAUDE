# Playbook: Sản xuất Video Quảng cáo Pixar 3D Short-Drama & Insight ADHD (VoiceTap)

> **Nguồn:** Đúc kết thực chiến từ dự án `VoiceTap_021226_ADHD_Insight1` (9:16, 768P, Pixar 3D animated short-drama, 73s).
> **Áp dụng cho:** Các video creative kể chuyện cảm xúc (short-drama 3D/AI) cho app ghi âm/ghi chú/năng suất nhắm tới nhóm người dùng ADHD hoặc quá tải thông tin trong công việc.

---

## 1. Insight ADHD #1 & Cấu trúc Kể chuyện (6 Cục)

### 1.1. Insight cốt lõi
- **Nỗi đau thật:** *"Vừa nghe vừa ghi = mất cả hai"* — khi cố chép tay từng chữ trong cuộc họp, não ADHD bị quá tải tải nhận thức (cognitive overload), bỏ lỡ mạch nói chuyện ngay trước mắt; đến lúc bị gọi tên thì đơ người, xấu hổ và sợ bị đồng nghiệp đánh giá.
- **Tâm lý bẫy:** Ảo tưởng *"mình sẽ nhớ"* hoặc cố dùng sổ tay truyền thống nhưng chữ viết bị đứt quãng khi nhiều người nói chồng chéo.
- **Giải pháp chạm cảm xúc:** Không bán tính năng khô khan ngay từ đầu — bán **cảm giác được giải phóng khỏi áp lực ghi chép** để *thực sự lắng nghe và tỏa sáng* trong cuộc họp.

### 1.2. Cấu trúc kịch bản 6 Cục đã kiểm chứng
1. **Cục 1 — Hook & Quá tải (0:00–0:13):** Mở thẳng vào cuộc họp thực tế, sếp & đồng nghiệp nói dồn dập → Maya vừa cắm cúi ghi sổ tay vừa hụt hơi → âm thanh chồng chéo hỗn loạn → cắt đột ngột → Maya giật mình: *"Wait... did I just miss something?"*.
2. **Cục 2 — Đỉnh điểm xấu hổ (0:13–0:23):** Sếp hỏi đột ngột (*"Maya, what's your take?"*) → Maya đơ cứng (*"Uh... I..."*) → xấu hổ → chia đôi 50/50 (trên: đồng nghiệp xì xào; dưới: cận mặt Maya tự ti).
3. **Cục 3 — Khám phá tự nhiên (0:23–0:34):** Maya bước ra khỏi phòng họp, gục xuống bàn → đồng nghiệp thân (Chloe) vỗ vai đồng cảm (*"Hey, rough meeting?"*) → đưa điện thoại (*"Try this."*) → chia đôi 50/50 (trên: tay cầm điện thoại hiện UI app thật đang ghi âm → transcribe → ra text; dưới: Chloe giải thích ngắn). **Lưu ý:** Không nhắc tên app trong lời thoại Cục 3 để giữ cảm giác tự nhiên, không bị "bán hàng" quá sớm.
4. **Cục 4 — Thử nghiệm an toàn (0:34–0:42):** Phòng ngủ buổi tối → Maya bật đèn, tự test thử 1 câu ngắn (*"Testing... Q3 deliverables due Thursday."*) → ánh sáng ấm từ màn hình chiếu lên mặt (tạo cảm giác hy vọng, làm chủ công cụ).
5. **Cục 5 — Lội ngược dòng trong cuộc họp thật (0:42–1:00):** Tuần sau, Maya bước vào phòng họp tự tin → vừa đặt điện thoại xuống bàn vừa xin phép lịch sự (*"Mind if I record this?"*) → Sếp gật đầu (*"Sure, go for it!"*) → chia đôi 50/50 (trên: điện thoại đặt trên bàn phòng họp hiện sóng âm thật, phía sau là sếp & đồng nghiệp đang họp; dưới: Maya chăm chú lắng nghe, không cần cầm bút) → Maya tự tin đóng góp ý tưởng sắc bén → khung 4 ô (bàn bạc công việc nghiêm túc, không hú hét) → zoom chậm vào chiếc điện thoại (L-cut giọng họp fade mờ dần, bỏ HUD thừa).
6. **Cục 6 — Thành quả, Chia sẻ & Endcard (1:00–1:13):** Sếp và đồng nghiệp vỗ vai khen (*"Great call today, Maya!"*) → Jake hỏi xin memo (*"Did you get the memo from the meeting?"*) → Maya giơ điện thoại (*"Sure, I will share it to you."*) → chia đôi 50/50 (trên: tay cầm điện thoại hiện **đầy đủ text đã transcribe** + nút **Share** popup; dưới: Maya mỉm cười) → Endcard.

---

## 2. Quy tắc Kỹ thuật Sản xuất Pixar 3D Short-Drama (Creatify `r2v` + FFmpeg)

### 2.1. Đồng nhất nhân vật & bối cảnh
- Tạo bộ ảnh reference (character sheet + environment sheet) trước khi gen video.
- **Khóa cứng các đặc điểm dễ bị AI tự thêm/đổi** trong mọi prompt (ví dụ: `strictly NO glasses`, màu áo cố định, kiểu tóc cố định).
- Cảnh có nhiều nhân vật cần nêu rõ số lượng và vị trí từng người để tránh lỗi AI nhân bản nhân vật (vd: lỗi 2 Jake trong cùng 1 khung hình).
- Cảnh bàn bạc công việc phải mô tả rõ `serious focused business discussion` để tránh AI tự gen cảnh hú hét, ăn mừng quá đà.

### 2.2. Giọng nói (Voice) & Lip-sync
- Khóa **1 Voice ID cố định** cho từng nhân vật xuyên suốt toàn bộ video.
- **Quy tắc sống còn với Creatify `r2v`:** Luôn gen file `composer_voice_line` **ngắn đúng 1 câu (`0.1 cr`)** làm audio reference cho từng clip. **Tuyệt đối không** đưa file WAV dài nhiều câu vào clip 5s vì model sẽ tự nói thêm câu rác hoặc lặp thoại.
- **Không viết lệnh phủ định trong ngoặc gần thoại** (vd: `(Do NOT say ...)`), vì model AI video có thể đọc luôn dòng đó thành tiếng.
- **BẮT BUỘC kiểm tra timestamp thoại trước khi cắt:** Model H3 thường chừa `1.0–3.5s` im lặng ở đầu hoặc tự chêm từ rác ở cuối. Luôn chạy `ffmpeg silencedetect` hoặc `composer_transcribe` (lấy timestamp từng từ) rồi mới trim — **không bao giờ cắt mù `0–2.6s`**.

### 2.3. Quy tắc Điện thoại & Ghép UI App thật
- **Trong clip AI:** Chỉ cho nhân vật cầm và để lộ **mặt lưng điện thoại**. Không bao giờ để AI tự vẽ UI mặt trước.
- **Ghép UI thật từ Screen Record:**
  - Chọn đúng mốc thời gian đã hiển thị **đầy đủ nội dung thật** (tránh mốc đang loading/skeleton mờ).
  - Khi tách nền xanh (`colorkey`) khung điện thoại cầm tay, phải **khóa bounding box chính xác trong vùng màn hình** (tránh bắt nhầm pixel xanh từ cây cối/giấy note ngoài nền làm sai kích thước màn hình).
  - Dùng `scale=...:force_original_aspect_ratio=decrease` + pad trắng để giữ **100% giao diện** (header, đủ chiều ngang text, thanh công cụ bên dưới), không dùng `increase + crop` làm cắt cụt chữ.
  - Khi vẽ nút popup (như nút `Share`), vẽ icon bằng **vector/hình học** (PIL line/ellipse) thay vì ký tự Unicode dễ vỡ thành ô vuông `□`.

### 2.4. Dựng nhịp (Pacing) & Xử lý Âm thanh (Audio)
- **Chốt hình + thoại trước, xử lý BGM sau:** Nên hoàn thiện toàn bộ hình ảnh và thoại sạch không nhạc nền trước khi quyết định có mix BGM hay không.
- **Chuỗi Denoise & làm sạch thoại bằng FFmpeg:**
  ```
  highpass=f=85,lowpass=f=11000,afftdn=nf=-25:tn=1,acompressor=threshold=-20dB:ratio=2.8:attack=5:release=50,loudnorm=I=-15:TP=-1.5:LRA=9
  ```
- **Cắt gọn khoảng chết:** Các cảnh không thoại (bước ra cửa, gục đầu, im lặng nhìn điện thoại, hold cuối cảnh) chỉ nên giữ `1.4–2.4s`, đủ truyền cảm xúc nhưng không kéo lê nhịp video (thực tế rút từ `82.3s` xuống `73.2s` giúp video chặt và cuốn hơn hẳn).
- Dùng **L-cut** mượt mà giữa các cảnh họp (giọng họp nối sang cảnh zoom điện thoại rồi fade mờ dần) thay vì cắt cụt âm thanh.

### 2.5. Endcard & Policy
- **Policy:** Không đặt nút/chữ `"Try [App] Free"` trên Endcard để tránh vi phạm chính sách quảng cáo.
- **Thiết kế Endcard:** Nền **Moving Abstract** chuyển động nhẹ, font **Geometric** hiện đại tối giản (`Avenir Next`), tên thương hiệu (`VoiceTap`) để **màu trắng tinh (`#FFFFFF`)** nổi bật trên nền tối, animation xuất hiện có thứ tự (Logo → Brand Name → Headline → Subline + gạch nhấn).

### 2.6. Quy trình QA & Quản lý Chi phí (Credits)
- **QA bằng mắt trước khi gửi:** Luôn xuất contact sheet (`fps=1` hoặc `2`) và đọc trực tiếp bằng `read_file` để tự phát hiện lỗi (mất đầu nhân vật khi crop, lỗi màu nền, lỗi icon, lỗi cắt chữ UI) trước khi gửi người dùng.
- **Theo dõi Credit minh bạch:** Đối chiếu chi phí thực tế theo từng `task_id` trong phiên làm việc (tránh nhầm lẫn giữa credit phiên chat hiện tại tiêu và phần credit do phiên/người khác dùng chung tài khoản tiêu song song).
