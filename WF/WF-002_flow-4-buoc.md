# WF-002 Flow 4 bước (BẢN NHÁP, chưa áp dụng)
WF-001 vẫn là workflow chính cho tới khi người dùng duyệt file này.
Mục tiêu: kết quả cao nhất, ít token, nhanh. Áp dụng mọi dạng video.

## Làn
- Mới: Brief → Gói ý tưởng đầy đủ → 🛑 Duyệt gói → V1 → 🛑 Duyệt V1 → Hàng loạt → Lưu
- Biến thể: Brief → V1 → 🛑 Duyệt V1 → Hàng loạt → Lưu
- Sửa nhỏ: Brief → Sửa → 🛑 Duyệt bản sửa → Lưu

## Luôn đúng
- Mọi làn duyệt nội dung (PL-001) và policy nền tảng đích.
- Không suy "Duyệt" từ yêu cầu sửa hoặc dựng.
- Công cụ trả phí: báo giá, chờ đồng ý.
- Không báo "xong" khi còn lỗi nội dung, policy đỏ hoặc chưa đạt QA-001.
- Skill chỉ là công cụ: bỏ qua quy trình riêng của skill. Chỉ nạp skill khi tới bước.
- Mọi câu hỏi, đề xuất cần duyệt, cổng 🛑 đều hiện dạng selection box (AskUserQuestion), có lựa chọn gợi ý đứng đầu. Không hỏi bằng văn xuôi.
- Áp dụng skill caveman ở mọi cuộc hội thoại khi đang chạy WF-002. Mỗi cuộc hội thoại mới phải nạp skill caveman trước khi bắt đầu.

## 1. Nhận yêu cầu

### 1.1 Lập phiếu brief
Haiku 5.5 · Low | Skill: creative-brief
- App, dòng video
- Mục tiêu và chỉ số đo (hook rate, CTR, CPI)
- Người xem, thị trường, ngôn ngữ
- Nền tảng, khổ, thời lượng, FPS
- Số video, số biến thể
- Thông điệp chính, CTA
- Video tham khảo
- Asset có sẵn
- Hạn, trần chi phí gen

### 1.2 Hỏi bù một lần
Haiku 5.5 · Low | Skill: Không cần
- Mục còn thiếu làm đổi kết quả
- Lựa chọn gợi ý cho từng câu
- Giả định cho các mục không hỏi

### 1.3 Chọn làn
Haiku 5.5 · Low | Skill: Không cần
- Làn: Mới, Biến thể, Sửa nhỏ
- Video gốc (mã, phiên bản)
- Phần được đổi, phần giữ nguyên

### 1.4 Nạp đúng tài liệu
Haiku 5.5 · Low | Skill: Không cần
- Thẻ app
- File dòng video
- File kỹ thuật của dạng
- Policy nền tảng đích
- Skill cần nạp

### 1.5 Tạo thư mục, kiểm asset
Haiku 5.5 · Low | Skill: Không cần
- Tên thư mục dự án
- Logo, font, màu brand
- Footage, ảnh chụp app
- Nhạc, SFX, giọng và license
- Danh sách asset còn thiếu

## 2. Lên ý tưởng

### 2.1 Đọc bài học cũ
Haiku 5.5 · Low | Skill: Không cần
- Hook, style đã thắng
- Lỗi đã gặp
- Góp ý hay lặp của bạn
- Số liệu ads thật

### 2.2 Research khi cần
Haiku 5.5 · Low | Skill: video-breakdown, apify:apify-ultimate-scraper (tốn phí: báo giá trước)
- Link tham khảo, ngày đăng
- Hook 3 giây đầu
- Cấu trúc, nhịp cắt
- CTA
- Điều áp dụng được, điều tránh

### 2.3 Concept + kịch bản chữ
Opus 5.5 · Low | Skill: ugc-hooks, video-script
- Tên concept, insight, hook, style, lý do chọn
- Bảng beat: mốc giây, hình, chữ trên màn hình, lời đọc
- CTA, thời lượng tổng

### 2.4 Ảnh Storyboard từng frame
Opus 5.5 · Low | Skill: storyboard-shot-breakdown, frontend-design
- Mỗi frame một ảnh đúng khổ video
- Đủ frame đầu, đỉnh chuyển động, kết của mỗi beat
- Dựng bằng HTML/SVG; gen ảnh AI thì báo giá trước
- Mã frame, mốc ms, safe-zone, mô tả animation dưới ảnh

### 2.5 Animation Prompt chi tiết
Opus 5.5 · Low | Skill: motion-craft, canonical-motion-moves
- Mốc ms và số frame, từng phần tử
- Vị trí x, y, z, anchor, kích thước, scale, độ nghiêng, opacity
- Cubic-bezier, vận tốc, spacing px/frame
- Anticipation, overshoot, settle, hold, stagger
- Motion blur, camera, chuyển cảnh, thứ tự lớp
- Điều cấm, tiêu chí đạt

### 2.6 SFX + nhạc nền
Opus 5.5 · Low | Skill: sound-design, music-intelligence
- SFX: tên file, mốc ms, âm lượng, khớp hành động nào
- Nhạc: bài, BPM, đoạn cắt, mốc nhịp, fade, duck
- Lời đọc: giọng, tốc độ, mốc vào ra
- License từng file

### 2.7 Tự duyệt nội dung, policy
Haiku 5.5 · Low | Skill: precheck-content
- Claim có bằng chứng
- Bản quyền hình, nhạc, giọng
- UI giả, nút giả
- Safe-zone, nháy sáng
- Mức độ lỗi và cách sửa

### 2.8 🛑 Duyệt gói (1 lần)
Người dùng duyệt | Skill: Không cần
- Chữ “Duyệt”
- Concept, kịch bản, storyboard, animation, âm thanh
- Danh sách sửa theo mã frame

## 3. Thực thi

### 3.1 Chốt asset, báo chi phí
Sonnet 5.5 · Low | Skill: Không cần
- Tên asset, nguồn (có sẵn, code, gen)
- Công cụ, model gen
- Số lần gen
- Chi phí ước tính

### 3.2 Thử rẻ trước
Sonnet 5.5 · Low | Skill: image-gen, text-to-speech (tốn phí: báo giá trước)
- Keyframe ảnh tĩnh
- Mẫu giọng đọc
- Đoạn nhạc
- Kết quả chọn, chi phí đã dùng

### 3.3 Dựng V1
Sonnet 5.5 · Low | Skill: video-motion, remotion-best-practices
- Storyboard đã duyệt
- Dựng bằng Remotion
- Lập layout chữ theo QA/QA-012 (hộp bao, cỡ chữ, màu, mốc ms)
- Chạy python3 QA/text_layout_check.py layout.json, sửa đến khi PASS hết
- Template, component dùng lại
- Thông số xuất, mã phiên bản

### 3.4 QA hai lớp
Haiku 5.5 · Low | Skill: video-qa, safe-zone-qa
- Khổ, thời lượng, FPS
- Âm lượng, đỉnh âm
- Kết quả text_layout_check.py: không còn FAIL
- Chữ tràn, khung đen
- Tấm ghép khung hình
- Mục chưa kiểm được

### 3.5 🛑 Duyệt V1
Người dùng duyệt | Skill: video-review-loop
- Mã video, mốc thời gian cần sửa
- Nội dung sửa
- Duyệt hay chưa

### 3.6 Dựng hàng loạt
Sonnet 5.5 · Low | Skill: hook-variations
- Bảng biến: hook, chữ, nhạc, CTA
- Mã từng video
- Trạng thái, lỗi

### 3.7 QA cuối, xuất file
Haiku 5.5 · Low | Skill: video-delivery-specs, audio-mastering-mixer
- Kết quả QA từng video
- Tên file
- Trang HTML để xem
- Mục còn thiếu

## 4. Lưu trữ, học hỏi

### 4.1 Ghi nhật ký 5 dòng
Haiku 5.5 · Low | Skill: Không cần
- Đã làm gì
- Điều hiệu quả
- Lỗi và cách sửa
- Token, chi phí gen
- Thời gian

### 4.2 Cất đồ tái dùng
Haiku 5.5 · Low | Skill: Không cần
- Tên, loại
- Đường dẫn
- Dùng cho app, dòng nào
- Cách dùng

### 4.3 Rút thành quy tắc
Haiku 5.5 · Low | Skill: Không cần
- Lỗi, số lần lặp
- Quy tắc mới
- Phạm vi (dòng, app, mọi video)
- File ghi vào

### 4.4 Gắn số liệu ads thật
Haiku 5.5 · Low | Skill: ab-testing
- Mã video, hook, style
- Nền tảng, thời gian chạy, chi tiêu
- Hook rate, retention, CTR, CPI
- Kết luận: giữ, sửa, bỏ

### 4.5 Dọn quy tắc cũ
Haiku 5.5 · Low | Skill: Không cần
- Quy tắc trùng, mâu thuẫn
- Quy tắc lâu không dùng
- Đề xuất xóa chờ bạn đồng ý

### 4.6 Leo thang khi cần
Opus 5.5 · Low | Skill: systematic-debugging
- Vấn đề
- Các cách đã thử
- File, khung hình lỗi
- Kết quả mong muốn

## Tài liệu: App → Dòng video (chưa dựng cấu trúc)
Mỗi dự án đọc: CORE, APP.md, file dòng video; thêm file FORMAT nếu cần.
- CORE: flow, QA, policy. FORMAT: thông số, beat, kỹ thuật, template, lỗi.
- APP/G1REC: shorts-gameplay, gameplay-vo, roblox-dai, motion-tinh-nang, ugc-persona, tutorial
- APP/VOICETAP: bumper, ke-chuyen-3-tinh-huong
- APP/THEMEPIK: bumper
- APP.md: sản phẩm, link store, người xem, brand, claim được dùng, điều cấm, asset, bảng chọn dòng
- File dòng: mục tiêu, thông số đã dùng, hook, skill, template, lỗi, góp ý lặp, số liệu thật

## Chuẩn Animation Prompt (Sonnet dựng, không phải đoán)
Canvas và gốc tọa độ; anchor; safe-zone. Mỗi phần tử, mỗi đoạn: ms và frame, x/y/z, kích thước, scale, độ nghiêng, opacity, cubic-bezier, vận tốc, spacing px/frame, anticipation, overshoot, settle, hold, stagger, motion blur, camera, lớp, SFX (file, ms, dB). Nhạc: BPM, đoạn cắt, mốc nhịp, fade, duck. Điều cấm, tiêu chí đạt.

## Tiết kiệm
- Trạng thái dự án ở brief.md. Đổi model thì chạy subagent hoặc phiên mới.
- Script lo đo thông số và việc lặp. Việc độc lập chạy song song.

## Vị trí chữ (bắt buộc)
- Quy tắc theo khổ: QA/QA-012_quy-tac-vi-tri-chu.md (9:16, 16:9, 1:1).
- Mỗi dòng chữ trong Animation Prompt khai báo: id, nội dung, vai trò (head/body), x, y, w, h, cỡ chữ, màu chữ, màu nền, mốc start_ms và end_ms.
- Trước khi xem bằng mắt, chạy: python3 QA/text_layout_check.py layout.json. Có FAIL thì sửa rồi mới xem tấm ghép khung hình.
