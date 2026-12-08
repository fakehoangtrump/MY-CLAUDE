# VT-21 Facebook, TikTok, Reddit
Nguồn: https://app.notion.com/p/41de51c8943b81d2a56ee263c39e72e4?pvs=204 · lấy 2026-11-27

## 3b. Dữ liệu mạng xã hội thật (Apify, 2026-11-19)

Nguồn: Reddit \~750+ bài/bình luận (đã phân tích mẫu 150), TikTok 60 video + 404 bình luận (đã đọc 170), Facebook 57 bài trong nhóm công khai (đã đọc 45). Mẫu nhỏ, không đại diện thống kê; dùng để kiểm chứng persona, không để đo tỉ lệ.<br />Dataset ID Apify: Reddit <code>qrSCj7AcAfKjalryV</code> · TikTok video <code>PuMJheFkhAy3OftVk</code> · TikTok comment <code>cwKWw7khGrhAyLeBC</code> · Facebook <code>iw7VAix0sHHINmXqH</code>.

### Facebook (nhóm công khai, US): người hỏi xin app "record + transcribe"

Nguồn khớp nhất với persona. Các nhóm xuất hiện: Community for the Deaf and Hard of Hearing, Living With Hearing Loss, Nursing Don't Gatekeep, Nursing school after 30, Parents of Class of 2026, Pre-PA, Women Entrepreneurs, Writers for Children, Authors Supporting Authors, Ehlers-Danlos Support, Mystery Shop Resources, Archivists Think Tank, Global Lions Forum, Bible Girls Who Journal.

| Nhóm người hỏi | Họ muốn gì | Trích (rút gọn) |
| --- | --- | --- |
| **Người điếc / nghe kém** (nhiều nhất, tương tác cao: 60 reaction/211 comment) | Transcript thời gian thực, đọc điện thoại/lecture/nhà thờ/cuộc gặp | "real time transcription of a teacher's live lectures… instructor has a very thick accent" · "Live Transcribe… $80/yr for just 5 hours a month" · "Wave AI… $140/year" · "makes quite a few mistakes in church… can't afford a subscription" |
| **Sinh viên điều dưỡng/y** | App ghi bài giảng rồi ra chữ, miễn phí | "free app I can record my professor in class… so I'm not totally dying while taking notes" · "classmate does this and passes all the time but doesn't tell me which app" |
| **Phụ huynh sinh viên** | App cho con (được trường duyệt ghi âm), lo hết dung lượng | "son got approved to record lectures… Apple notes works but afraid he'll run out of storage" · "daughter wants no AI… audio record and transcribe" |
| **Người đi làm / cộng đồng** | Biên bản họp, miễn phí | "record a meeting and transcribe the minutes in real time… direct links and cost are a plus" · "clubs use voice recording for minutes then AI" |
| **Tác giả / nhà văn** | Nói ý tưởng thành văn bản, sang Word | "record my voice and convert to Word Doc" · "get ideas while driving and would like to record" |
| **Bệnh nhân (bệnh mạn tính)** | Ghi lịch khám bác sĩ, đủ lâu cả buổi, miễn phí | "voice to text app for recording doctors appointments… free and can last the full visit" |
| **Nhà nghiên cứu / lưu trữ** | Chuyển phỏng vấn thành chữ, không lo rò rỉ dữ liệu | "free or low-cost… to transcribe audio interviews that don't raise data privacy concerns" (kết quả: Voice Memos trên Mac đủ dùng) |
| **Người làm khảo sát (mystery shop)** | Đọc lại thay vì nghe lại | "iPhone Voice Memo does a horrible job transcribing" |
| **Người đạo (nhà thờ)** | Ghi bài giảng thành chữ | "app to record sermons that would transfer to words" |

### TikTok (video 60, bình luận 404)

- Video thành công nhất là **video tiện ích cho sinh viên** (nhiều video 0,5–3,7 triệu view). Hashtag: #studytok, #college, #notetaking, #lecture.
- **Bình luận số 1 là hỏi giá**: "Do u have to pay" (7.735 like) · "it's not free" (55 like) · "it's free??" (75) · "give me the completely free and best one" (779) · tiếng Bồ Đào Nha: "é pago?", "essa função é paga". Bình luận phản ứng: "It has a limit after you upload one thing… asks you to subscribe", "why tf is it making me pay to record more lectures after I only recorded one".
- Người dùng so sánh liên tục: NotebookLM, StudyFetch, Ryne, Whiznote, Turbo AI, Kilonotes; Apple Notes/Voice Memos (iOS) được coi là "đủ tốt, miễn phí".
- Phản biện đạo đức/học tập: "writing notes helps retain info" (7.630 like), "double check with your school this is allowed", ghi âm giáo sư bị coi là có vấn đề bản quyền/quy định.
- Cũng có ghi chú: "no one download this app… it will delete all your hard work out of nowhere" (mất dữ liệu).

### Reddit (mẫu 150 mục: 23 bài, 127 bình luận)

- Subreddit chính: r/studytips, r/NoteTaking, r/ProductivityApps, r/SideProject, r/notebooklm, r/productivity.
- Chủ đề: "Best apps for recording lectures + taking notes?", "Free lecture recording app?", "Tools for recording and transcribing in-person and online meetings?", "Best app to record lectures and turn into study notes and quizzes?".
- Nội dung chính trong mẫu: **miễn phí** (36/150 nhắc giá), **bot/riêng tư/pháp lý ghi âm** (21/150), **tóm tắt** (49/150), **độ chính xác** (11), **giới hạn phút** (14).
- Công cụ được nhắc: Whisper (11), Gemini (7), NotebookLM (6), Otter (5), MacWhisper (3), Fathom, Descript.
- Lời khuyên đáng chú ý: "stay away from tools that force a bot into your Zoom calls… check recording consent laws in your state" · "my employer only allows ChatGPT and Zoom AI" · "dual-consent state… criminal charges" · "check with your disability office… get accommodations" · "who tells the person on the phone they're being recorded?".

### Kiểm chứng persona

| Persona | Kết quả kiểm chứng |
| --- | --- |
| P1 Văn phòng / họp | ✅ Xác nhận (Facebook, Reddit); nỗi lo lớn: bot, riêng tư, luật theo bang, chính sách công ty |
| P2 Sinh viên | ✅ **Mạnh nhất** (TikTok, Reddit, Facebook điều dưỡng/phụ huynh). Biến thể: sinh viên điều dưỡng/y; phụ huynh mua hộ; yêu cầu trường duyệt/accommodation |
| P3 Creator / tác giả | ✅ Một phần (tác giả, nhà văn, "ghi ý tưởng khi lái xe → Word") |
| P4 Người điếc / nghe kém | ✅ **Nâng lên bằng chứng mạnh** (hàng chục bài, tương tác cao nhất, đau về giá: $80/năm cho 5 giờ/tháng, $140/năm); cần transcript thời gian thực |
| P5 Song ngữ | ◐ Chưa thấy trong mạng xã hội mẫu; vẫn chỉ từ review Play |
| Mới: bệnh nhân / ghi lịch khám | ◐ Có bài (nhóm EDS), cần tìm thêm |
| Mới: nhà nghiên cứu / phỏng vấn / lưu trữ | ◐ Có bài (Archivists), lo riêng tư dữ liệu |
| Mới: người đạo / ghi bài giảng | ◐ 2 bài |

Bốn điểm xuyên suốt: **(1) "Miễn phí?" là câu hỏi số 1**; **(2) giá thuê bao gây sốc** với người dùng cần thật sự (điếc/nghe kém); **(3) riêng tư/đồng ý ghi âm** (bot, luật bang, trường học); **(4) Apple Voice Memos/Notes, Live Transcribe, NotebookLM là đối thủ "miễn phí đủ dùng"** mà VoiceTap phải thắng.
