# Bumper — kinh nghiệm làm video bumper (file duy nhất)
Đọc đầu mỗi dự án bumper, cùng WF-001, QA-006, PL-001/PL-002. Gộp 2026-12-07 từ comment của mọi đợt: ThemePik Apple Ads, Christmas, IceBreak, ThemeWidget, Cute (+ ảnh 9:16), VoiceTap bumper. Chưa có số liệu quảng cáo thật. Kinh nghiệm mới ghi vào đây.

## A. Quy tắc

## 1. Chốt ngay Chặng 1
- Nền tảng, thời lượng tối đa, khổ, fps, số video, ngôn ngữ/thị trường, VO, tông nhạc
- Nguồn nhạc được phép (Audio Library dính bản quyền). Kho cute: COMPONENTS/AUDIO TỔNG HỢP/NHẠC CUTE (CREATIFY). SFX: Envato Sound Effects
- Asset: đúng folder theme/widget được giao, mục loại trừ, ảnh gốc nét (720px zoom là mềm), quay màn hình thật, khung máy (Android: COMPONENTS/PHONE FRAME/6, 7)
- Quyền icon/ảnh bên thứ ba; CTA ~5s ngắn hơn 2,5s: xin chấp nhận ngoại lệ

## 2. Thông điệp và ý tưởng
- 1 video = ĐÚNG 1 thông điệp, 1 hook, 1 style, 1 CTA. Không nhồi
- ⛔ Các video trong lô khác nhau HOÀN TOÀN 100% (style, hook, CTA, hình, chuyển động, nhạc, chữ, chuyển cảnh); không dùng template chung. Theme không trùng trong 1 video
- Hook người dùng đã chọn dùng từ đầu đến end card; style phải khớp thông điệp (Mood phải ra mood)
- Ý tưởng phải hiểu ngay bằng hình (VoiceTap S8, S11 bị hỏi "trình bày gì"). Biến đổi phải thấy được: Audio → Text (sóng âm trái, chữ phải), nút record được bấm
- Tách lớp tính năng thì oneshot, zoom vào từng lớp; lớp chéo có chiều sâu, không để phẳng
- Mùa lễ/thị trường: bản địa lời, vật phẩm, màu, lớp phủ
- Thích: 3D, seamless, đáng yêu/lấp lánh (theme cute), kinetic kiểu Apple chữ biến thành UI, nhân vật to
- Đang cần style mới thì đừng bám khuôn cũ

## 3. Chữ, CTA, end card (⛔ policy)
- CTA là chữ tự do: không khung, pill, bo viền, nút, UI giả, vòng khoanh, dấu X
- Không "Download now / Try now", không chỉ tới Google Play; CTA khơi tò mò theo insight, mỗi video một câu, câu dưới logo khác câu end card
- Không viết hoa toàn bộ; không social proof rủi ro; không gợi tính năng app không có
- Chữ không đè điện thoại/nhân vật/hình, máy không đè chữ. Căn theo grid 3×3 hoặc 9×9, một hệ chữ, spacing chặt, font đậm/mảnh theo cảnh nhưng không che hình
- Nội dung chính (chữ, logo, CTA, tính năng trong UI) nằm trong vùng an toàn giữa khung
- Logo tách nền + tên app nổi bật; Logo + tên app CHỈ ở end card (~1–1,4s: logo + tên + CTA)
- End card gọn, không quá to; không đổi theme khi CTA đang hiện

## 4. Điện thoại, theme, nhân vật
- Máy 3D THẬT (cả thân có độ dày, phối cảnh), to, scale vào/ra thấy rõ UI; phẳng bị trả nhiều lần
- Theme khớp khung, không lòi; xoay ≤45°; bóng blur; đung đưa bất quy tắc
- Không khung viền/vòng trang trí quanh sản phẩm; không gì che màn hình
- Widget pop từ trong theme ra, bo góc, 3D, sáng
- Popup phóng chữ/UI: vẫn thấy máy phía sau, chuyển động có velocity + blur
- Nhân vật (khi dùng): xuất hiện từ đầu, to, tách nền có chuyển động, mỗi video một kiểu, không che chữ/UI, không cắt đầu/chân, cầm Android hiện đúng màn app
- Xóa chấm trang Home Screen thật sạch; transcript/status bar dùng dữ liệu giả, sạch
- Apple/iPhone: theme ngắn hơn màn → phóng máy, dồn theme lên trên, phần thừa ra ngoài khung

## 5. Edit và nhịp (5–5,3s)
- 0–1s hook, chữ hiện ≤1s, có chuyển động từ khung đầu · 1–3,9s khoe/cao trào · 3,9s+ CTA
- ⛔ Seamless: video chuyển động liên tục, cảnh nối nhau bằng element, KỂ CẢ từ hình chính sang end card; không cắt giật, headline không nhấp nháy
- 2–3 màn hình là thoải mái; chuyển theme blur ≤0,2s; toàn cảnh giữ ≥1s
- Kịch tính: tĩnh → to dần → đỉnh mới bùng nổ (băng vỡ: nhiều lớp mảnh, bụi tuyết blur)
- VoiceTap: vòng quanh nút Record xoay liên tục, sóng âm mờ chạy sau nút

## 6. Âm thanh
- Mặc định 60fps (phần B ghi 30fps là của đợt Cute). VO hỏi mỗi dự án; nhân vật tuỳ dự án
- Nhạc gen mới 60s hoặc kho sẵn; SFX BẮT BUỘC. Nhạc hợp style + SFX gắn mốc hình; -14…-16 LUFS, TP ≤ -1,5; chưa nghe thì báo
- Gen Creatify (Lyria 3 Pro) 60s, lưu tái dùng: prompt "no vocals, BPM, nhạc cụ, hook từ giây 0"; 4 task cùng lúc; 0,8 credit/bài. Lấy đoạn sáng trong 0–44s, bắt đầu tại onset
- Lưu stem SFX; đổi nhạc chỉ remux -c:v copy, kiểm md5 luồng hình
- Không nhái bài/giọng ca sĩ. Apple Ads không phát tiếng

## 7. Quy trình
- Đúng WF-001; sửa style ở bước xem trước rẻ hơn sửa video; V1 duyệt rồi mới dựng lô
- Style/storyboard phải là ảnh, có ô comment, tự mở được
- Việc dài: trang tiến độ HTML; xong video nào gửi ngay; xong thì báo
- Nhận góp ý: xác định đúng mã video trước khi sửa; chỉ sửa đúng phần được nêu
- Giữ bản cũ (v1, v2…); ghép audio lấy hình mới nhất; render chia khúc không dựa cache khung trước
- Xong: cho vào 1 folder trong Downloads (chia sub-folder theo nhóm/khổ), gửi/mở Finder
- Tên file: theo luật mới nhất ở WF-001 (tên app vị trí ngẫu nhiên, không đuôi V##)
- Sheet theo dõi: mã TPK-C### (kế tiếp C065), thư viện theo tuần, chi phí = % weekly × giá gói/tuần + credit AI
- Trả lời tiếng Việt, ngắn

## 8. QA trước khi giao
- Khung 0s, 1s, 3s, CTA cả lô đặt cạnh nhau; sheet 2fps + sheet dày đoạn nhanh
- Soi 100%: chữ đè, mép khung, phụ kiện cắt/che, frame đầu trống, mất hook lúc zoom, tương phản tên app
- ffprobe khổ/fps/thời lượng, khung đen/đứng, LUFS


## B. Kỹ thuật dựng 3D, ảnh, animation (từ ThemePik Cute)
Code: Downloads/VIDEO PROJECTS/ThemePik_011226_Cute/src/. Số mục dưới đây là số riêng của phần B.

### 0. Những lỗi 3D điện thoại đã bị người dùng trả về (đừng lặp lại)
Theo đúng thứ tự phản hồi:
1. Theme **lòi ra ngoài khung** điện thoại / vị trí theme trong khung sai.
2. Điện thoại **nhỏ, không rõ**; cần to và rõ.
3. Không **seamless** (hở, lệch giữa theme và khung).
4. **Không 3D**: phải như Bumper trước, điện thoại đung đưa như vật thể thật, zoom sâu vào theme.
5. Đung đưa **đều, có quy luật**; phải bất quy tắc, mỗi video một kiểu.
6. **Shadow cứng**; phải blur.
7. Thiếu **texture, chiều sâu, lấp lánh, ánh sáng, blur nền**.
8. Phụ kiện (nơ, khuyên tai) giống nhau; phải khác từng máy, tone hồng, hợp bạn nữ, lấp lánh hơn.
9. Phụ kiện **che màn hình** hoặc **bị cắt mép khung** khi zoom.
Gốc rễ chung (mình suy ra): làm bản đơn giản trước rồi vá từng lỗi qua nhiều vòng. Làm đúng thứ tự ở mục 1–4 từ đầu để khỏi bị trả về nhiều vòng.

### 1. Khung và màn hình (làm đầu tiên, lỗi 1–3)
Nguồn: `build_style.py → framed()`.
- Khung điện thoại lấy từ PNG khung (`PHONE FRAME/7.png`, `6.png`). Cắt theo bbox alpha, resize chiều cao 2000 px.
- **Tìm lỗ màn hình bằng flood-fill** từ tâm khung trên mặt nạ alpha (ngưỡng >40), rồi nở 7 px (MaxFilter) để màn hình ăn vào dưới viền, không hở chân tóc.
- Ảnh theme: **cắt (0,62,720,1500)** để bỏ status bar và thanh điều hướng. Co theo `min(w/t.width, h*.945/t.height)`, đặt lệch xuống `.72` phần dư. Theme không đủ phủ thì **kéo dãn màu cạnh trên/dưới** (lấy màu 6 px sát mép) để lấp, không để lộ nền đen.
- **Fade mép trên/dưới 48 px** của ảnh theme vào màu đệm, để không thấy đường cắt.
- Cạnh trái/phải nếu còn hở: chép cột pixel sát mép ra (đệm theo hàng).
- Assert alpha màn hình = 255 hết (không lỗ). Ghép: màn hình dán qua mặt nạ lỗ, **rồi mới đặt khung lên trên**. Theme không bao giờ nằm ngoài khung.
- Ảnh theme nguồn chỉ 720 px rộng: nét của màn hình bị chặn ở đây, xin ảnh gốc to hơn.

### 2. Làm điện thoại 3D thật bằng canvas 2D (lỗi 4–6)
Nguồn: `style.tpl.html → img()`. Không dùng engine 3D; giả 3D bằng cách cắt dải đứng có phối cảnh. Cách làm:
1. **Xoay trục dọc (yaw)**: `a` là góc, giới hạn `[-0.6, 0.6]` rad (≈34°) để **không bao giờ lộ lưng máy** (quy tắc: xoay ≤45°). Thân máy co theo `cos(a)`.
2. **Phối cảnh**: cắt ảnh thành 36 dải đứng; mỗi dải có tỉ lệ `p = f/(f + X·sin a)`, `f ≈ max(w, .6h)·2.6`. Dải gần camera cao hơn, dải xa thấp hơn: ra hình thang thật.
3. **Độ dày (cạnh bên)**: vẽ chồng ít nhất 4 lớp dải `side` (12 dải mỗi lớp) lệch dần theo `-sin(a)·depth` (depth ≈ 11% cạnh ngắn); lớp side là bản ảnh phủ gradient kim loại trắng hồng. Đây là thứ làm máy "dày", không phẳng.
4. **Ánh sáng theo góc**: các lớp `amb`, `shL/shR` (tối phía xa), `rimL/rimR` (viền sáng phía gần) cộng theo `|a|`. Thêm vệt **shine** quét qua mặt máy (`shine()`, chu kỳ 1,5 giây).
5. **Bóng blur** dưới máy: canvas bóng đã làm mờ, lệch phải-dưới theo `w·.1`, `si·w·.15`, alpha .4. Không dùng bóng cứng.
6. **Đung đưa bất quy tắc** (`sway`, `SWY`, `MOT`): mỗi style có 15 thông số: biên độ/tần số hai sóng yaw, góc nghiêng, trôi dọc, trôi ngang, thời điểm zoom, giữ zoom, hệ số pan. Mỗi hướng là **tổng 2 sóng sin khác tần số** (cộng sóng thứ ba khác pha), không phải 1 sóng. Mỗi video một dòng `MOT` khác nhau (T1–T8, W1–W8): biên độ yaw .18–.55, tần số 1,1–5,8, tilt .03–.12 rad.
7. **Zoom sâu**: `cam()` phóng 1+k·hệ số lúc `ZM()` (io mượt vào/ra), **pan lên/xuống** theo `MO[13]/[14]`, và đung đưa **giảm 85%** lúc zoom để thấy màn hình rõ. Máy phải to: cao ≈ 1421 px trên khung dọc 1920 (74%), 994 px trên ngang 1080.

### 3. Phụ kiện (lỗi 8–9)
- Mỗi style có bộ riêng, chọn bằng chỉ số style `DK` trong `charms()`: nơ + đai chân, tai thỏ, vương miện, tai nghe, hoa/dây charm, bướm, dâu, thiên thạch... Màu tone hồng, **mỗi máy một loại**; lấp lánh bằng `flare`/`star` nhấp nháy theo `sin^3`.
- **Đẩy phụ kiện ra ngoài rìa** (lệch u·0.5–1.75 sang trái/phải, trên): không che màn hình (`build_batch.py` vá các `corner(...)`).
- Khi zoom sâu phụ kiện/tiền cảnh **mờ và biến mất** (`front(zm)` nhân `k=1-2.5·zm`) để không dính màn hình hoặc bị cắt mép.
- Kiểm tra: soi ở 3 pose (yaw −.4, 0, +.4) và đúng lúc zoom cao nhất.

### 4. Texture, chiều sâu, lấp lánh (lỗi 7)
Xếp lớp từ sau ra trước: gradient nền 3 màu → tia sáng `rays` (screen) → nền họa tiết tim/sao `deco` (soft-light, trôi chậm) → mây/bokeh mờ → vật thể 3D → hạt `drift` (tim, cánh hoa, bọt) → `front()` (sprite mờ ở rìa + flare + glow, mờ khi zoom) → `grain` (overlay .16, kèm vignette hồng nhạt). Quy tắc: không để lấp lánh che chữ hay mặt máy; sprite tiền cảnh ở mép khung.

### 5. Chỉnh sửa ảnh
- **Xóa chấm trang Home Screen** (`remove_dots.py`): lấy dải nền ngay phía trên vùng xóa làm mẫu → vá vùng xóa → **chỉnh màu theo từng hàng**, nội suy từ hai phía, làm mờ BoxBlur 6 → mặt nạ chữ nhật thụt 8×7 px, Gaussian 2.8. Soi bằng **zoom 5× tăng tương phản** đến khi không thấy chấm hay vệt. Vá vội một lần sẽ để lại bóng ma hoặc mảng lem (đã bị trả về một lần).
- **Widget**: cắt đúng hộp, **bo góc dựng mặt nạ gấp 3 lần rồi thu nhỏ** để mép mịn, rồi dùng như vật thể riêng (xoay/nảy).
- **Chữ**: một hệ chữ, viền halo cùng tông nền, chữ tự co cho vừa chiều rộng tối đa (`txt` co theo maxW).

### 6. Animation theo thời gian
- Render **từng khung** `render(i) = frame(i/30)`, không dùng đồng hồ thực → chạy song song 4 luồng Chrome, dựng lại giống hệt.
- Nhịp 5,3 s: hook vào ≤0,7 s; sản phẩm nổi bật 1–3,9 s; CTA ≥3,9 s, không đổi màn hình khi CTA hiện. Dạng pop: rơi 0,35 s, nảy tắt dần `exp(-5q)·sin(22q)`, burst hạt.
- Chuyển cảnh/gạt theme: wipe chéo + vệt sáng, ≤0,45 s.

### 7. Ảnh quảng cáo tĩnh 9:16 từ cùng renderer
- Dùng `src/ad.js` (ghép sau `batch.js`): vẽ **đúng scene của video tại một thời điểm cố định** (trước khi zoom), thu 0,845 để chừa chỗ hook trên (y≈205) và CTA + tên dưới (y≈1688 / 1830).
- Video ngang → dựng lại bố cục dọc bằng cách tách code scene (sửa x,y, bán kính), không crop khung ngang.
- Xuất 2160×3840 bằng supersample (`SS=2`, `setTransform(SS,...)`); bọc lại `bg()` để nền phủ cả canvas khi scene bị thu nhỏ.

### 8. Quy trình soi chất lượng (bắt buộc trước khi gửi)
1. Render khung mốc trước (0 s, 1 s, 3 s, CTA), ghép sheet cả lô.
2. Soi ở **100%** vùng viền máy, phụ kiện, mép màn hình, chữ.
3. Đo: ffprobe khổ/fps/thời lượng, không khung đen/đứng hình, LUFS.
4. Chưa kiểm: nghe âm thanh, safe-zone, độ tương phản chữ — nói rõ là chưa kiểm.
5. Sửa đúng đoạn, giữ bản cũ.

### 8b. Âm thanh trong bumper (tóm tắt, chi tiết ở QA-007 mục 6)
- Nhạc: chọn đoạn 5,3 s sáng + không khoảng lặng, bắt đầu tại onset; SFX gắn mốc hình (whoosh, pop, knock); mix nhạc -17 LUFS, chỉnh cả video về -15 LUFS, TP ≤ -1,5.
- Lưu stem SFX riêng từng video để đổi nhạc chỉ cần remux, không dựng lại hình.

### 9. Thứ tự làm đúng lần sau
Ảnh theme sạch (bỏ chấm, icon rủi ro) → khung + màn hình seamless (mục 1) → 3D + shadow blur (mục 2) → phụ kiện từng máy (mục 3) → texture/lấp lánh (mục 4) → zoom + chuyển động bất quy tắc (mục 2.6–2.7) → soi 3 pose + lúc zoom cao nhất → mới dựng cả lô. Làm 1 video (V1) cho người dùng duyệt trước khi dựng 11 video còn lại.

## C. Công cụ khác
- Canvas 2D + headless Chrome + ffmpeg (chính); Python + Pillow; Blender EEVEE cho 3D thật (M1 ~17s/khung 1080×1920, render thử trước, kiểm ổ đĩa)
- Chi tiết từng đợt: SP/THEMEPIK/TP-10; lỗi tồn trong qa-report của từng dự án

## D. ⛔ Luật bắt buộc (người dùng "nhắc lần cuối", 2026-12-07) — vi phạm là không đạt, kể cả ở preview style
- Seamless cao
- Điện thoại phải là 3D thật (có thân, độ dày), cấm khung flat 2D; chuyển động scale to ↔ nhỏ để thấy rõ theme
- Quanh máy có phụ kiện trang trí đúng chủ đề chiến dịch; thông điệp chiến dịch phải rất rõ
- Video vuông: điện thoại to, rõ hơn nữa
- Mỗi video showcase ≥3 theme khác nhau
- Được dùng mọi tool cần thiết (Blender, Creatify, each::labs…)
- End card bắt buộc có logo thật + tên app
- Video 1:1: điện thoại to gần bằng 1/2 diện tích khung hình
- Nhiều lớp hiệu ứng/elements theo chủ đề mùa; chữ chủ đề (vd "Winter Break") là headline to, rõ ngay giây đầu
- Điện thoại là nhân vật có cảm xúc: đeo phụ kiện mùa, tay nét vẽ cử động (vẫy, cầm, kéo...); mỗi video một cơ chế chuyển động riêng, không chỉ máy bay vào rồi lắc
