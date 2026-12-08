# QA-010 Kỹ năng hình ảnh, chỉnh sửa, animation (bumper app ads)
Đọc đầu dự án bumper/ảnh quảng cáo có điện thoại 3D, cùng QA-006 và QA-007. Nguồn: dự án ThemePik_011226_Cute (V01–V12 + 12 ảnh 9:16). Code tham chiếu nằm trong `ThemePik_011226_Cute/src/` (style.tpl.html, batch.js, ad.js, build_style.py, remove_dots.py).

## 0. Những lỗi 3D điện thoại đã bị người dùng trả về (đừng lặp lại)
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

## 1. Khung và màn hình (làm đầu tiên, lỗi 1–3)
Nguồn: `build_style.py → framed()`.
- Khung điện thoại lấy từ PNG khung (`PHONE FRAME/7.png`, `6.png`). Cắt theo bbox alpha, resize chiều cao 2000 px.
- **Tìm lỗ màn hình bằng flood-fill** từ tâm khung trên mặt nạ alpha (ngưỡng >40), rồi nở 7 px (MaxFilter) để màn hình ăn vào dưới viền, không hở chân tóc.
- Ảnh theme: **cắt (0,62,720,1500)** để bỏ status bar và thanh điều hướng. Co theo `min(w/t.width, h*.945/t.height)`, đặt lệch xuống `.72` phần dư. Theme không đủ phủ thì **kéo dãn màu cạnh trên/dưới** (lấy màu 6 px sát mép) để lấp, không để lộ nền đen.
- **Fade mép trên/dưới 48 px** của ảnh theme vào màu đệm, để không thấy đường cắt.
- Cạnh trái/phải nếu còn hở: chép cột pixel sát mép ra (đệm theo hàng).
- Assert alpha màn hình = 255 hết (không lỗ). Ghép: màn hình dán qua mặt nạ lỗ, **rồi mới đặt khung lên trên**. Theme không bao giờ nằm ngoài khung.
- Ảnh theme nguồn chỉ 720 px rộng: nét của màn hình bị chặn ở đây, xin ảnh gốc to hơn.

## 2. Làm điện thoại 3D thật bằng canvas 2D (lỗi 4–6)
Nguồn: `style.tpl.html → img()`. Không dùng engine 3D; giả 3D bằng cách cắt dải đứng có phối cảnh. Cách làm:
1. **Xoay trục dọc (yaw)**: `a` là góc, giới hạn `[-0.6, 0.6]` rad (≈34°) để **không bao giờ lộ lưng máy** (quy tắc: xoay ≤45°). Thân máy co theo `cos(a)`.
2. **Phối cảnh**: cắt ảnh thành 36 dải đứng; mỗi dải có tỉ lệ `p = f/(f + X·sin a)`, `f ≈ max(w, .6h)·2.6`. Dải gần camera cao hơn, dải xa thấp hơn: ra hình thang thật.
3. **Độ dày (cạnh bên)**: vẽ chồng ít nhất 4 lớp dải `side` (12 dải mỗi lớp) lệch dần theo `-sin(a)·depth` (depth ≈ 11% cạnh ngắn); lớp side là bản ảnh phủ gradient kim loại trắng hồng. Đây là thứ làm máy "dày", không phẳng.
4. **Ánh sáng theo góc**: các lớp `amb`, `shL/shR` (tối phía xa), `rimL/rimR` (viền sáng phía gần) cộng theo `|a|`. Thêm vệt **shine** quét qua mặt máy (`shine()`, chu kỳ 1,5 giây).
5. **Bóng blur** dưới máy: canvas bóng đã làm mờ, lệch phải-dưới theo `w·.1`, `si·w·.15`, alpha .4. Không dùng bóng cứng.
6. **Đung đưa bất quy tắc** (`sway`, `SWY`, `MOT`): mỗi style có 15 thông số: biên độ/tần số hai sóng yaw, góc nghiêng, trôi dọc, trôi ngang, thời điểm zoom, giữ zoom, hệ số pan. Mỗi hướng là **tổng 2 sóng sin khác tần số** (cộng sóng thứ ba khác pha), không phải 1 sóng. Mỗi video một dòng `MOT` khác nhau (T1–T8, W1–W8): biên độ yaw .18–.55, tần số 1,1–5,8, tilt .03–.12 rad.
7. **Zoom sâu**: `cam()` phóng 1+k·hệ số lúc `ZM()` (io mượt vào/ra), **pan lên/xuống** theo `MO[13]/[14]`, và đung đưa **giảm 85%** lúc zoom để thấy màn hình rõ. Máy phải to: cao ≈ 1421 px trên khung dọc 1920 (74%), 994 px trên ngang 1080.

## 3. Phụ kiện (lỗi 8–9)
- Mỗi style có bộ riêng, chọn bằng chỉ số style `DK` trong `charms()`: nơ + đai chân, tai thỏ, vương miện, tai nghe, hoa/dây charm, bướm, dâu, thiên thạch... Màu tone hồng, **mỗi máy một loại**; lấp lánh bằng `flare`/`star` nhấp nháy theo `sin^3`.
- **Đẩy phụ kiện ra ngoài rìa** (lệch u·0.5–1.75 sang trái/phải, trên): không che màn hình (`build_batch.py` vá các `corner(...)`).
- Khi zoom sâu phụ kiện/tiền cảnh **mờ và biến mất** (`front(zm)` nhân `k=1-2.5·zm`) để không dính màn hình hoặc bị cắt mép.
- Kiểm tra: soi ở 3 pose (yaw −.4, 0, +.4) và đúng lúc zoom cao nhất.

## 4. Texture, chiều sâu, lấp lánh (lỗi 7)
Xếp lớp từ sau ra trước: gradient nền 3 màu → tia sáng `rays` (screen) → nền họa tiết tim/sao `deco` (soft-light, trôi chậm) → mây/bokeh mờ → vật thể 3D → hạt `drift` (tim, cánh hoa, bọt) → `front()` (sprite mờ ở rìa + flare + glow, mờ khi zoom) → `grain` (overlay .16, kèm vignette hồng nhạt). Quy tắc: không để lấp lánh che chữ hay mặt máy; sprite tiền cảnh ở mép khung.

## 5. Chỉnh sửa ảnh
- **Xóa chấm trang Home Screen** (`remove_dots.py`): lấy dải nền ngay phía trên vùng xóa làm mẫu → vá vùng xóa → **chỉnh màu theo từng hàng**, nội suy từ hai phía, làm mờ BoxBlur 6 → mặt nạ chữ nhật thụt 8×7 px, Gaussian 2.8. Soi bằng **zoom 5× tăng tương phản** đến khi không thấy chấm hay vệt. Vá vội một lần sẽ để lại bóng ma hoặc mảng lem (đã bị trả về một lần).
- **Widget**: cắt đúng hộp, **bo góc dựng mặt nạ gấp 3 lần rồi thu nhỏ** để mép mịn, rồi dùng như vật thể riêng (xoay/nảy).
- **Chữ**: một hệ chữ, viền halo cùng tông nền, chữ tự co cho vừa chiều rộng tối đa (`txt` co theo maxW).

## 6. Animation theo thời gian
- Render **từng khung** `render(i) = frame(i/30)`, không dùng đồng hồ thực → chạy song song 4 luồng Chrome, dựng lại giống hệt.
- Nhịp 5,3 s: hook vào ≤0,7 s; sản phẩm nổi bật 1–3,9 s; CTA ≥3,9 s, không đổi màn hình khi CTA hiện. Dạng pop: rơi 0,35 s, nảy tắt dần `exp(-5q)·sin(22q)`, burst hạt.
- Chuyển cảnh/gạt theme: wipe chéo + vệt sáng, ≤0,45 s.

## 7. Ảnh quảng cáo tĩnh 9:16 từ cùng renderer
- Dùng `src/ad.js` (ghép sau `batch.js`): vẽ **đúng scene của video tại một thời điểm cố định** (trước khi zoom), thu 0,845 để chừa chỗ hook trên (y≈205) và CTA + tên dưới (y≈1688 / 1830).
- Video ngang → dựng lại bố cục dọc bằng cách tách code scene (sửa x,y, bán kính), không crop khung ngang.
- Xuất 2160×3840 bằng supersample (`SS=2`, `setTransform(SS,...)`); bọc lại `bg()` để nền phủ cả canvas khi scene bị thu nhỏ.

## 8. Quy trình soi chất lượng (bắt buộc trước khi gửi)
1. Render khung mốc trước (0 s, 1 s, 3 s, CTA), ghép sheet cả lô.
2. Soi ở **100%** vùng viền máy, phụ kiện, mép màn hình, chữ.
3. Đo: ffprobe khổ/fps/thời lượng, không khung đen/đứng hình, LUFS.
4. Chưa kiểm: nghe âm thanh, safe-zone, độ tương phản chữ — nói rõ là chưa kiểm.
5. Sửa đúng đoạn, giữ bản cũ.

## 8b. Âm thanh trong bumper (tóm tắt, chi tiết ở QA-007 mục 6)
- Nhạc: chọn đoạn 5,3 s sáng + không khoảng lặng, bắt đầu tại onset; SFX gắn mốc hình (whoosh, pop, knock); mix nhạc -17 LUFS, chỉnh cả video về -15 LUFS, TP ≤ -1,5.
- Lưu stem SFX riêng từng video để đổi nhạc chỉ cần remux, không dựng lại hình.

## 8c. Cách dùng file này liên tục
- Cuối mỗi dự án có hình 3D/animation: thêm lỗi mới vào mục 0 (kèm nguyên nhân) và cách đã sửa vào mục tương ứng; thêm dòng vào QA-007 mục 6 và LR-000.
- Đầu dự án: đọc mục 0 và 9 trước khi làm V1.

## 9. Thứ tự làm đúng lần sau
Ảnh theme sạch (bỏ chấm, icon rủi ro) → khung + màn hình seamless (mục 1) → 3D + shadow blur (mục 2) → phụ kiện từng máy (mục 3) → texture/lấp lánh (mục 4) → zoom + chuyển động bất quy tắc (mục 2.6–2.7) → soi 3 pose + lúc zoom cao nhất → mới dựng cả lô. Làm 1 video (V1) cho người dùng duyệt trước khi dựng 11 video còn lại.
