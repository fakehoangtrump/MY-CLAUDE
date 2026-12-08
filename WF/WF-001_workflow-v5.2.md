# WF-001 Workflow video v5.2 (v5.1 chốt 2026-11-27; v5.2 thêm QA-009 2026-12-02; 2026-12-04 thêm Chặng 3b storyboard ảnh bắt buộc + Cổng 2a/2b; đánh số B#-F# + dòng chuyển cảnh, học từ skill saas-animation; 2026-12-07 thêm Chặng 5b đúc kết kinh nghiệm)
Đọc 00_INDEX.md trước, chỉ mở file cần.

## 0. Luật chung
- Trả lời ngắn nhất, đơn giản nhất, chỉ output
- ⛔ Đọc QA/QA-006 (quy tắc yêu cầu) đầu dự án; chép vào lời giao việc cho subagent; soát ở storyboard, dựng, QA
- Dự án bumper: đọc thêm QA/Bumper.md; xong dự án ghi bài học mới vào đó
- Mọi đầu ra là HTML: xem trong app, comment, bấm Copy
- Mỗi bước tự gọi skill video-motion phù hợp, ghi 1 dòng tên skill đã dùng
- Gần 300k tokens: AI nhắc gõ /compact
- Chỉ dùng Claude: Haiku (việc theo khuôn), Opus Low (storyboard, Animation Prompt), Sonnet Low (dựng, QA)
- Gen AI trả phí: báo giá dự tính, chờ đồng ý
- Mọi phần cần bạn quyết (chọn phương án, đồng ý chi phí, xác nhận giả định, thiếu footage…) hỏi bằng SELECTION BOX (AskUserQuestion: 2–4 lựa chọn, có "(Recommended)" + mô tả hệ quả), không hỏi bằng văn xuôi. Nhiều câu thì gộp 1 form (tối đa 4 câu/lần). Câu cần số/chữ tự do thì để bạn nhập ở "Other"
- Cuối mỗi task: hỏi bạn "Đã hoàn thành chưa?"
- Khi bạn xác nhận xong: chạy Chặng 5b (đúc kết kinh nghiệm, ≥20 câu selection box), rồi báo tổng token, tiền quy đổi so với giá gói, tiền gen AI đã chi (số đo được ghi rõ, số ước tính gắn nhãn "ước tính")

## 1. Kho tài liệu: /Users/macbook/CLAUDE DOCUMENTS
- 00_INDEX.md: Mã → đường dẫn → 1 dòng mô tả. AI đọc trước, chỉ mở đúng file cần
- SP/<sản phẩm>/ (nghiên cứu) · ST/ (style) · REF/ (video tham chiếu) · PL/ (policy) · QA/ (checklist) · LR/ (số liệu, bài học)
- Tên file: MÃ_Tên-app_Nội-dung.md. Thêm file thì cập nhật INDEX

## 2. Thư mục dự án: Downloads/VIDEO PROJECTS
- Mỗi dự án 1 thư mục: TênApp_271126_NộiDung
- Bên trong: brief.html, style.html, storyboard.html, storyboard-anh.html, v1.html, final.html, assets/, video/
- File video đặt tên như TITLE YOUTUBE: ≤15 từ, có tên App, nội dung/hook theo đúng video, LUÔN bằng tiếng Anh, không mã, không ký tự cấm (/ : ? " * < > |). Tên App đặt ở vị trí ngẫu nhiên trong câu (đầu, giữa hoặc cuối), KHÔNG tự động dồn lên đầu; các video cùng dự án đặt ở các vị trí khác nhau. KHÔNG thêm hậu tố phiên bản (V01, V02…) hay bất kỳ phần V nào ở cuối. Dùng thẳng làm title khi đăng và làm khóa đọc performance hàng tuần (ghi vào LR/ đúng tên file)
  - Ví dụ: `Turn Voice Notes Into Text in One Tap With VoiceTap.mp4`, `I Tried VoiceTap and My Notes Wrote Themselves.mp4`
  - Title KHÔNG được trùng title cũ: trước khi đặt, đối chiếu tên file trong VIDEO PROJECTS/ và LR/; trùng hoặc gần giống (chỉ đổi 1–2 từ) thì đổi lại. Mỗi video trong cùng dự án có title riêng
- Thư mục dự án và file html nội bộ giữ tên cũ

## Chặng 1. Nhận yêu cầu (Haiku)
- 1 form selection: dạng video, thời lượng, khổ, ngôn ngữ, VO, số video, giá gói đang dùng
- Chọn dạng video → đọc FM/FM-000 rồi file FM của dạng đó (tài liệu cần đọc, skill nạp, kinh nghiệm). FM chỉ là công cụ bên trong WF-001, không đổi chặng/cổng
- Đọc INDEX → lấy app, nghiên cứu có sẵn (không research mới)
- Reference: bạn gửi; không có thì lấy từ REF/
- Liệt kê quay màn hình cần bạn cung cấp (tên cảnh, độ dài). Thiếu thì dừng
- Brief viết như brief khách (QA-009 A): điều chứng minh được, dòng "Không: …", màu #hex, font, nhịp; mục gắn nhãn đã biết/giả định/cần hỏi (chỉ hỏi trong form); chữ/số liệu tách copy.json
- Đầu ra: brief.html

## Chặng 2. Chọn style (Opus Low)
- Hiện (số video + 4) style xem trước bằng HTML động: kho có sẵn + AI sáng tạo (gắn nhãn)
- Mỗi style kèm 1 đoạn cảm giác + danh sách "Không" riêng (QA-009 A)
- Đầu ra: style.html

## 🛑 Cổng 1: Style
- Bạn chọn mỗi video 1 style khác nhau, comment, Copy, dán chat
- Chọn xong mới viết kịch bản và storyboard

## Chặng 3. Kịch bản + Storyboard (Opus Low)
- Gộp 1 file cho tất cả video, mỗi video 1 Hook; khác nhau về hook, màu, style, nhịp, cấu trúc, nhạc
- Animation Prompt từng Beat, theo đúng style đã chọn, chi tiết từng hành động và effect: phần tử, vị trí và kích thước đầu/cuối (px), mốc bắt đầu/kết thúc (ms), easing, quỹ đạo, opacity/scale/xoay, thông số effect, camera, chuyển cảnh, SFX khớp mốc, lớp trên/dưới, điều cấm. Sonnet dựng không phải tự đoán
- Đọc QA-009: cấu trúc theo thời lượng (B), bảng điều phối đa lớp mỗi video (C), ngân sách chữ (D); mỗi Beat thêm Read, lớp dẫn, trạng thái vào/ra, đồng bộ (QA-002)
- Chấm bảng điểm đạo diễn (QA-009 E): ≥85 mới đưa bạn xem, ghi điểm + 3 lỗi nặng đã sửa đầu storyboard.html
- Giả lập não bộ người xem từng giây: chú ý, cảm xúc, tải nhận thức, điểm dễ lướt → sửa trước khi đưa bạn xem (là AI mô phỏng, không phải số đo thật)
- Duyệt policy Google/YouTube
- Mỗi Beat 1 ô comment
- Beat đánh số B1, B2… kèm khoảng thời gian (vd 0.0–2.0s); số này dùng xuyên suốt sang storyboard ảnh (Chặng 3b)
- Đầu ra: storyboard.html

## 🛑 Cổng 2a: Kịch bản chữ
- Bạn comment storyboard.html (kịch bản chữ + Animation Prompt) → AI sửa đúng Beat
- Bạn chốt kịch bản chữ xong mới làm Chặng 3b

## Chặng 3b. Storyboard ảnh từng frame (BẮT BUỘC, từ 2026-12-04)
- Chỉ làm sau khi kịch bản chữ được chốt (Cổng 2a). Không được bỏ, không được dựng khi chưa có
- Đánh số bắt buộc, khớp 1-1 với storyboard.html: Beat = B1, B2…; frame = B1-F1, B1-F2… (số to, nổi bật góc ảnh). Mọi comment, sửa, báo cáo gọi theo số này ("B4-F2 lệch", "chuyển từ B4 sang B5 chưa mượt")
- Bố cục: lưới ảnh theo thứ tự thời gian, đọc từ trái sang phải; mỗi Beat 1 hàng, đủ khổ thật (9:16/16:9) và safe-zone vẽ sẵn
- Mỗi Beat tối thiểu 3 frame (đầu, giữa, cuối); Beat có nhiều trạng thái UI/đổi ý thì mỗi trạng thái 1 frame
- Ảnh dùng khung thật trích từ footage/asset đã có (ffmpeg, 0 chi phí); cảnh chưa có footage thì ảnh gen/mockup gắn nhãn "ảnh minh hoạ" và chờ đồng ý chi phí (mục 0)
- Dưới mỗi frame ghi: số, mốc ms (khoảng thời gian của Beat), mức zoom/crop đã áp lên ảnh, caption/chữ trên màn hình xem trước đúng vị trí, dòng VO, vùng che/làm mờ, safe-zone
- Dưới mỗi Beat ghi 3 dòng màu: VO (xanh dương) · Cái gì chuyển động + easing + mốc chữ + SFX (vàng) · Chuyển sang Beat sau thế nào: cái gì biến thành cái gì, tránh cắt cứng/mờ chồng không lý do (xanh lá)
- Nhìn riêng 1 trang ảnh (không đọc chữ) phải hiểu được câu chuyện và nhịp; nếu không, sửa trước khi đưa bạn xem
- Mỗi frame/Beat có ô comment
- Sửa sau comment: đổi số Beat, thứ tự hoặc kiểu chuyển cảnh → cập nhật cả storyboard.html và storyboard-anh.html, xin "Duyệt" lại (Cổng 2b); chỉnh nhỏ về nhịp/màu thì không cần duyệt lại
- Đầu ra: storyboard-anh.html (+ assets/frames/)

## 🛑 Cổng 2b: Storyboard ảnh
- Bạn comment → AI sửa đúng Beat/frame
- Chỉ dựng khi bạn gõ "Duyệt" cho storyboard ảnh. Không suy "Duyệt" từ việc đã chốt kịch bản chữ

## Chặng 4. Dựng V1 (Sonnet Low, subagent)
- Chỉ dựng V1
- Công cụ: AI chọn theo style (Remotion / HyperFrames). Nhạc, SFX: AI chọn. VO theo brief
- QA: trích 2 frame/giây ghép sheet, soi toàn bộ video, tự sửa đến khi đạt
- Lỗi gen AI gọi theo mã F1–F19, sửa theo thang L1–L7 (QA-009 F)
- 1 lỗi sửa 3 lần không hết: đổi thiết kế theo "ba gậy" (QA-009 F); vẫn hỏng thì dừng hỏi bạn
- Duyệt policy caption + video
- Đầu ra: v1.html (video nhúng, comment theo giây)

## 🛑 Cổng 3: V1
- Bạn comment theo giây → sửa đúng đoạn → QA đoạn đó + 1s trước/sau → bạn duyệt V1
- Mỗi lần sửa kết bằng "giữ nguyên mọi thứ khác", sửa đúng 1 phần tử, so snapshot trước–sau (QA-009 G)
- Mọi lỗi đã sửa ghi thành danh sách "lỗi cần tránh"

## Chặng 5. Dựng các video còn lại (Sonnet Low)
- Chỉ dựng khi V1 đã duyệt
- Không clone V1: mỗi video đúng style và storyboard riêng, áp dụng danh sách lỗi cần tránh
- Cập nhật Animation Prompt các video còn lại nếu lỗi ở V1 liên quan
- Dùng chung phần quay demo app
- QA + policy từng video như V1
- Kiểm trùng: 2 video bất kỳ khác nhau ≥4/6 mục; mỗi video nhịp shot riêng (QA-009 B)
- Đầu ra: final.html

## Chặng 5b. Đúc kết kinh nghiệm (BẮT BUỘC sau MỖI task, từ 2026-12-07)
- Làm sau khi bạn chốt render xong video final, trước Chặng 6. Không được bỏ, gộp
- AI gom kinh nghiệm của task: comment đã sửa, thứ được duyệt/bị chê, lỗi dựng, lỗi quy trình, chỗ tốn token/thời gian
- ⛔ Hỏi lại bạn bằng SELECTION BOX, tối thiểu 20 câu về kinh nghiệm của dạng video đó (AskUserQuestion tối đa 4 câu/lần → ít nhất 5 form liên tiếp). Mỗi câu chốt 1 kinh nghiệm: giữ thành luật / chỉ áp cho dự án này / bỏ / sửa (Other), hoặc chọn giữa các cách làm
- Chỉ ghi điều bạn đã chốt vào file md của đúng dạng video: file FM/FM-0x của dạng đó (hoặc file kinh nghiệm riêng FM trỏ tới, vd tutorial: QA/QA-011). Dạng chưa có file: tạo mới + thêm vào FM-000 và 00_INDEX
- Sửa/thay dòng cũ khi trái nhau, không ghi trùng. LR-000 thêm 1 dòng dẫn tới
- Đầu ra: file kinh nghiệm đã cập nhật, báo lại bạn danh sách thay đổi

## Chặng 6. Kết thúc (Haiku)
- Hỏi xác nhận hoàn thành → báo token, tiền, chi phí gen AI
- Chặng 5b phải xong trước. Lưu thư mục dự án, ghi bài học vào LR/
- Khi bạn đưa số liệu thật: ghi vào LR/, dùng cho dự án sau

## Checklist đạt (đạt 100% mới được báo xong)
- Hook: chữ/chuyển động chính xuất hiện ≤1s
- Demo app thật trước giây 7; CTA ≥2.5s cuối
- Chữ trong safe-zone, đủ lớn, tương phản ≥4.5:1, đủ thời gian đọc (số cụ thể: QA-001, QA-009 H)
- Có storyboard ảnh từng frame, đánh số B#-F# (kèm ghi chú Animation + chuyển cảnh) đã được bạn duyệt trước khi dựng
- Điểm đạo diễn storyboard ≥85/100; true peak ≤ -1 dBTP
- Animation khớp Animation Prompt, không giật, không khung đen/trống
- Đúng khổ, thời lượng, fps; âm thanh -14…-16 LUFS
- Không còn lỗi policy
- Không vi phạm QA-006 (không CTA có khung, không hình giống nút/UI in-app)
