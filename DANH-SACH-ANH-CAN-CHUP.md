# Danh sách ảnh / video cần chụp

Cập nhật 08/2026. Tổng cộng **29** mục (28 ảnh + 1 video).

> Danh sách ban đầu là 82 mục. Sau khi rà lại, đã **bỏ 53 mục** không thật sự cần thiết (nội dung đã có bảng liệt kê đầy đủ trong tài liệu, hoặc giao diện quá quen thuộc) và **gộp nhiều ảnh nằm trên cùng một màn hình** thành một ảnh. Xem lý do từng mục ở cuối file.


> **Đã chụp tự động ngày 24/08/2026** — 13 ảnh phía Giảng viên đã được chụp sẵn từ hệ thống thật (đánh dấu ✅). Bạn chỉ cần rà lại xem có cần che thông tin sinh viên không. Các dòng còn ☐ là những mục chưa chụp được, lý do ghi ở cuối file.

## Cách làm

1. Chụp ảnh (hoặc quay rồi xuất ra **GIF**) theo mô tả ở cột cuối.
2. Đặt **đúng tên file** như cột *Tên file*.
3. Copy đè vào đúng thư mục ghi ở đầu mỗi bảng.
4. Xong. Không phải sửa file `.md` nào cả — link ảnh đã đặt sẵn.

> **⚠️ Ghi đè, đừng xoá**
> Mỗi tên file dưới đây hiện đã có sẵn một ảnh placeholder. Hãy **copy đè lên**, **đừng xoá file rồi mới dán**.
> Docusaurus bắt buộc mọi ảnh được tham chiếu phải tồn tại — thiếu 1 file là **build lỗi ngay**.
> Tên file phải trùng **chính xác**, kể cả chữ hoa/thường và phần đuôi (`.png` / `.gif`).

> **Kiểm tra còn thiếu ảnh nào**: chạy `python tools/kiem-tra-anh.py`

Các mục ghi **GỘP n ẢNH** là ảnh chụp một màn hình duy nhất nhưng thay cho nhiều ảnh — đọc kỹ mô tả để bố trí màn hình trước khi bấm chụp.

## Giảng viên — 18 mục

Thư mục: `static/img/GV_img/`

| ✔ | Loại | Tên file | Cần chụp / quay gì |
|---|---|---|---|
| ✅ | 📸 | `GV_menu_hocphan.png` | Mở một học phần bất kỳ, chụp TOÀN màn hình để thấy đồng thời: menu trái của học phần (Trợ giảng, Lớp học phần, Giám sát, Phân tích, Phản hồi, Học liệu gốc, Học liệu AI) và danh sách trợ giảng ở giữa. |
| ☐ | 📸 | `GV_cauhinh_4dang.png` | GỘP 3 ẢNH. Mở một cấu hình đề ĐÃ có bài đọc kèm theo, chụp TOÀN bảng tóm tắt để thấy một lần đủ: 4 dòng Trắc nghiệm / Điền từ / Tự luận / Đúng sai, dòng Tổng, dòng "Không cho dán (paste)" và dòng "Bài đọc". |
| ☐ | 📸 | `GV_import_de.png` | Chụp hộp thoại Import đề từ file SAU KHI đã phân tích xong một file, thấy vùng kéo-thả và bảng đếm số câu theo từng dạng. |
| ✅ | 📸 | `GV_thanhcongcu_slide.png` | GỘP 4 ẢNH. Mở Bài giảng AI, ĐÃ chọn lớp, đứng ở slide có sinh viên báo chưa hiểu. Chụp NGUYÊN thanh công cụ phía trên slide để thấy cùng lúc: ô chọn lớp, nút "Kiến thức mờ (n)", nút tỉ lệ trả lời đúng, và nút "Hỏi trên lớp" viền xanh lá. |
| ☐ | 📸 | `GV_kienthucmo_dialog.png` | Chụp hộp thoại "Nội dung cần giải thích thêm" với 2-3 ghi chú của sinh viên, cho thấy rõ là không hiện tên người gửi. |
| ☐ | 📸 | `GV_deadline_dialog.png` | GỘP 2 ẢNH + 1 VIDEO. Mở hộp thoại thiết lập deadline của một lớp, cuộn sao cho thấy cùng lúc: ô "Số ngày / ngày-chương", các nút Sao chép thời gian, và phần "Chọn học sinh & set deadline" có ít nhất 1 sinh viên mang nhãn "Đang có override". |
| ✅ | 📸 | `GV_hoitrenlop_panel.png` | GỘP 2 ẢNH. Chụp bảng "Hỏi đáp tương tác" NGAY TRONG LÚC đang gọi: thấy cả phần thiết lập (lớp, câu hỏi, Chế độ, Thời gian trả lời) lẫn dải xanh lá "x/y đã trả lời" kèm đồng hồ đếm ngược và nút Dừng. |
| ✅ | 📸 | `GV_goitraloi_panel.png` | GỘP 1 ẢNH + 1 VIDEO. Chụp cột điều khiển bên trái của thẻ "Gọi trả lời": đã chọn lớp + bộ đề + câu hỏi, VÀ đã tick "Tự động chuyển câu" để thấy luôn ô Số câu và ô Thứ tự. |
| ✅ | 📸 | `GV_cauhinh_nguongdiem.png` | Chụp hộp thoại "Cấu hình ngưỡng điểm" đã nhập sẵn 3 ngưỡng, thấy cả phần thời gian tối đa theo 3 dạng câu hỏi ở phía trên. |
| ✅ | 📸 | `GV_cauhinh_audio.png` | Chụp khối "Chế độ hiển thị": 2 công tắc Nghe câu hỏi / Nghe đáp án trả lời, dấu tick xanh hoặc cảnh báo "Chưa có audio", ô chọn giọng đọc và 2 nút tạo audio. |
| ✅ | 📸 | `GV_nhomduan_danhsach.png` | GỘP 3 ẢNH. Chụp thẻ "Nhóm dự án" của một lớp có 3-4 nhóm, trong đó MỞ RỘNG một nhóm để thấy: mã nhóm, tên đề tài, trưởng nhóm, danh sách thành viên, khối "Đầu điểm (dự án con)" kèm ô chọn loại điểm, và nhãn Đã chốt / Đang mở. |
| ✅ | 📸 | `GV_cham_diem_nhom.png` | Chụp hộp thoại "Chấm điểm" thấy cả phần "Điểm mặc định của nhóm" và phần "Điểm từng thành viên" bên dưới. |
| ✅ | 📸 | `GV_bangdiem_tong_duan.png` | Chụp "Bảng điểm tổng" với vài nhóm, thấy các cột Điểm thứ 1, 2..., cột Cộng, cột Trừ và nút Xuất Excel. |
| ✅ | 📸 | `GV_bangdiem_daydu.png` | GỘP 3 ẢNH. Chụp TOÀN màn hình Điểm số của một lớp có dữ liệu thật: hàng bộ lọc phía trên, hàng 4 nút cấu hình, và bảng điểm đủ các cột. Làm mờ tên sinh viên nếu cần. |
| ✅ | 📸 | `GV_cauhinh_cotdiem.png` | Chụp hộp thoại "Cấu hình cột điểm" với vài cột đã tick (thấy dấu TB), nút "Thêm cột thủ công" và bộ đếm số cột đã tick. |
| ☐ | 🎥 | `GV_quy_trinh_diem.gif` | VIDEO DUY NHẤT CỦA TÀI LIỆU GIẢNG VIÊN. Quay trọn quy trình chốt điểm một lớp: Cấu hình bài giảng tính điểm tự học, Cấu hình điểm, Cấu hình điểm giữa kỳ, Cấu hình điểm cuối kỳ, Đẩy điểm lên IU. Xuất ra GIF, khoảng 45-60 giây. |
| ✅ | 📸 | `GV_phanhoi_danhsach.png` | Chụp bảng Phản hồi trợ giảng có đủ 3 màu trạng thái, thấy hàng bộ lọc phía trên và cột Thao tác bên phải. |
| ✅ | 📸 | `GV_phanhoi_chatai.png` | GỘP 2 ẢNH. Chụp trang "Phản hồi Chat AI" khi ĐÃ chọn một dòng: thấy cùng lúc hàng bộ lọc, bảng danh sách, và khung hội thoại giữa sinh viên với AI hiện bên cạnh. |

## Sinh viên — 11 mục

Thư mục: `static/img/SV_img/`

| ✔ | Loại | Tên file | Cần chụp / quay gì |
|---|---|---|---|
| ☐ | 📸 | `SV_the_trogiang.png` | Chụp thẻ của một trợ giảng, thấy đủ các nút Bài giảng AI, Bài tập AI, Bài đọc thêm, Bài tập thủ công và dòng hạn nộp. |
| ☐ | 📸 | `SV_chuahieu_dialog.png` | GỘP 2 ẢNH. Chụp màn hình Bài giảng AI khi hộp thoại "Mô tả phần chưa hiểu" ĐANG MỞ và đã gõ sẵn một câu ví dụ, sao cho vẫn thấy nút "Chưa hiểu" viền cam trên thanh công cụ phía sau. |
| ☐ | 📸 | `SV_chat_2chedo.png` | GỘP 2 ẢNH. Chụp khung chat bên cạnh slide khi đã có ít nhất 1 câu trả lời của AI: thấy cùng lúc chỗ chuyển giữa "Theo trang" / "Theo bài học" và dãy sao đánh giá kèm nút báo lỗi ở dưới câu trả lời. |
| ☐ | 📸 | `SV_luyentap_slide.png` | Chụp thẻ "Bài luyện tập" với ô chọn Số câu hỏi và nút "Luyện tập với AI". |
| ☐ | 📸 | `SV_baidoc_kem_de.png` | Chụp màn hình làm bài chia đôi: bài đọc bên trái, câu hỏi bên phải. |
| ☐ | 📸 | `SV_dangcho_cauhoi.png` | Chụp màn hình ĐIỆN THOẠI ở trạng thái "Đang chờ câu hỏi... Vui lòng chờ giáo viên giao bài". |
| ☐ | 📸 | `SV_traloi_tracnghiem.png` | Chụp màn hình ĐIỆN THOẠI khi đang có câu hỏi trắc nghiệm: thấy đồng hồ đếm ngược, các ô đáp án và nút Xác nhận đáp án. |
| ☐ | 📸 | `SV_nghe_audio.png` | Chụp màn hình ĐIỆN THOẠI ở trạng thái "Nghe audio để trả lời", lúc chưa hiện lựa chọn và chưa có đồng hồ. |
| ☐ | 📸 | `SV_nhomduan_xem.png` | GỘP 4 ẢNH. Đăng nhập bằng tài khoản sinh viên, chụp thẻ "Nhóm dự án": thấy nhóm của mình với tên đề tài, link đề tài, trưởng nhóm, thành viên, các đầu điểm kèm điểm, và nhãn Đang mở / Đã chốt. |
| ☐ | 📸 | `SV_xem_diem.png` | Đăng nhập bằng tài khoản sinh viên, chụp màn hình Điểm số: thấy hàng bộ lọc và bảng điểm cá nhân. |
| ☐ | 📸 | `SV_gui_phanhoi.png` | Chụp biểu mẫu "Gửi phản hồi mới" đã điền đủ Lớp học phần, Trợ giảng, Vấn đề và phần mô tả. |

---

## Phụ lục: 53 mục đã bỏ và lý do

Nếu thấy mục nào thực sự cần ảnh, báo lại để thêm vào.

### Bỏ vì đã gộp vào một ảnh khác (17 mục)

| Tên file dự kiến | Đã gộp vào |
|---|---|
| `GV_khongchodan.png` | `GV_cauhinh_4dang.png` |
| `GV_kienthucmo_nut.png` | `GV_thanhcongcu_slide.png` |
| `GV_slide_chonlop.png` | `GV_thanhcongcu_slide.png` (đổi tên thành ảnh gộp) |
| `GV_deadline_rieng_sv.png` | `GV_deadline_dialog.png` |
| `GV_set_deadline_rieng.gif` 🎥 | `GV_deadline_dialog.png` |
| `GV_hoitrenlop_dangcho.png` | `GV_hoitrenlop_panel.png` |
| `GV_tudong_chuyencau.gif` 🎥 | `GV_goitraloi_panel.png` |
| `GV_dau_diem_loaidiem.png` | `GV_nhomduan_danhsach.png` |
| `GV_diemso_boloc.png` | `GV_bangdiem_daydu.png` |
| `GV_diemso_4nut.png` | `GV_bangdiem_daydu.png` |
| `GV_phanhoi_chatai_hoithoai.png` | `GV_phanhoi_chatai.png` |
| `SV_nut_chuahieu.png` | `SV_chuahieu_dialog.png` |
| `SV_danhgia_cautraloi.png` | `SV_chat_2chedo.png` |
| `SV_nhap_de_tai.png` | `SV_nhomduan_xem.png` |
| `SV_nhom_dachot.png` | `SV_nhomduan_xem.png` |
| `SV_diem_duan.png` | `SV_nhomduan_xem.png` |
| `GV_baidoc_kem_de.gif` 🎥 | `SV_baidoc_kem_de.png` (bên tài liệu Sinh viên) |

### Bỏ vì tài liệu đã có bảng liệt kê đầy đủ (18 mục)

Ảnh chỉ chụp lại đúng những gì bảng đã ghi, không thêm thông tin gì.

| Tên file dự kiến | Bảng thay thế trong tài liệu |
|---|---|
| `dangnhap.png` | Bảng 3 cách đăng nhập |
| `GV_menu_trai.png` | Bảng 5 mục menu Giảng viên |
| `GV_tab_lophocphan.png` | Bảng 4 thẻ trong Lớp học phần |
| `GV_taide_menu.png` | Bảng 3 lựa chọn tải xuống |
| `GV_tile_dung.png` | Đã ghi rõ 4 cột của bảng tỉ lệ đúng |
| `GV_quanly_cauhoi_slide.png` | Bảng 2 chế độ import (Cập nhật / Thêm) |
| `GV_ds_bainop_trangthai.png` | Bảng 4 trạng thái bài nộp |
| `GV_baitapai_3tab.png` | Bảng 3 thẻ Bài tập AI / Gọi trả lời / Thống kê trả lời |
| `GV_ketqua_luotgoi.png` | Đã ghi rõ 4 cột của bảng kết quả |
| `GV_thongke_traloi.png` | Đã ghi rõ 3 cột của bảng thống kê |
| `GV_canhbao_cotduan.png` | Bảng 2 cảnh báo và cách xử lý |
| `GV_xuly_phanhoi_chatai.png` | Bảng 3 trường của hộp thoại xử lý |
| `SV_menu_trai.png` | Bảng 5 mục menu Sinh viên |
| `SV_baoloi_lydo.png` | Bảng 13 lý do chia theo 6 nhóm |
| `SV_trangthai_bainop.png` | Bảng 4 trạng thái bài nộp |
| `SV_lichsu_phanhoi.png` | Bảng 3 trạng thái phản hồi |
| `GV_cauhinh_giuaky.png` | Cùng hộp thoại với `GV_cauhinh_cotdiem.png`, chỉ thêm ô trọng số % |
| `SV_solan_lambai.png` | Đã trích nguyên văn dòng "Số lần đã làm: x/3" |

### Bỏ vì giao diện quá quen thuộc hoặc đã chỉ rõ vị trí nút (18 mục)

| Tên file dự kiến | Lý do |
|---|---|
| `GV_prompt_rieng.png` | Chỉ là 2 ô nhập văn bản |
| `GV_cham_tay_dientu.png` | Thao tác nhập lại điểm đã mô tả bằng chữ |
| `GV_slide_video.png` | Trình phát video thông thường |
| `GV_chen_xoa_slide.png` | Thao tác menu chuột phải thông thường |
| `GV_yeucau_noplai.png` | Đã chỉ rõ nút nằm cạnh nút **Lưu điểm** |
| `GV_nhomduan_thanhvien.png` | Hộp thoại 2 cột thêm/bớt thành viên rất quen thuộc |
| `GV_chot_du_lieu.png` | 4 bước đã viết rõ theo thứ tự |
| `GV_cauhinh_tuhoc.png` | Chỉ là danh sách bài giảng có tick, đã mô tả bằng chữ |
| `GV_day_diem_IU.png` | Một nút và một dòng lịch sử |
| `GV_phanhoi_xuly.png` | Hộp thoại 1 ô văn bản + đính kèm ảnh |
| `GV_chuyen_de_mau_import.gif` 🎥 | 5 bước đã viết rõ theo thứ tự |
| `GV_che_do_nghe.gif` 🎥 | Màn hình sinh viên đã có ở `SV_nghe_audio.png` |
| `SV_luyentap_ketqua.png` | Kết quả và giải thích đã mô tả bằng chữ |
| `SV_baoloi_cauhoi.png` | Đã chỉ rõ nút **Phản hồi** viền vàng cạnh nút **Câu trước** |
| `SV_thanh_socauhoi.png` | Dải số câu hỏi rất quen thuộc |
| `SV_nop_file.png` | Tài liệu đã có sẵn ảnh `SV_lambai.jpg` cho màn hình làm bài |
| `SV_nop_muon.png` | Hộp thoại xác nhận, đã trích nguyên văn cảnh báo |
| `SV_daguicautraloi.png` | Một dòng thông báo |

---

## 16 mục còn lại: vì sao chưa chụp được

### Cần tài khoản sinh viên (11 mục)

Toàn bộ ảnh phía Sinh viên phải đăng nhập bằng tài khoản sinh viên mới chụp được.
Nếu bạn cấp một tài khoản sinh viên **thuộc lớp "Lớp nhập môn công nghệ thông tin"**, tôi chụp nốt 11 ảnh này.

`SV_the_trogiang.png` · `SV_chuahieu_dialog.png` · `SV_chat_2chedo.png` · `SV_luyentap_slide.png` ·
`SV_baidoc_kem_de.png` · `SV_dangcho_cauhoi.png` · `SV_traloi_tracnghiem.png` · `SV_nghe_audio.png` ·
`SV_nhomduan_xem.png` · `SV_xem_diem.png` · `SV_gui_phanhoi.png`

> Riêng 3 ảnh `SV_dangcho_cauhoi` / `SV_traloi_tracnghiem` / `SV_nghe_audio` cần **giảng viên bấm Giao bài ở một máy** trong lúc tài khoản sinh viên đang mở màn hình *Trả lời câu hỏi* ở máy kia.

### Cần dữ liệu hoặc quyền mà môi trường hiện tại chưa có (4 mục)

| Tên file | Vướng ở đâu |
|---|---|
| `GV_kienthucmo_dialog.png` | Chưa sinh viên nào bấm **Chưa hiểu** ở lớp này nên nút *Kiến thức mờ* không hiện. Cần 1 sinh viên gửi thử 2-3 ghi chú. |
| `GV_cauhinh_4dang.png` | Tài khoản `viewteacher01` không mở được màn hình **cấu hình đề kiểm tra** (nút *Bài tập* chỉ ra bài tập thủ công). Cần tài khoản **Trưởng nhóm học phần** có quyền sửa. |
| `GV_import_de.png` | Cùng lý do trên — cần quyền sửa đề mới thấy nút *Import đề từ file*. |
| `GV_deadline_dialog.png` | Nút *Thiết lập* mở hộp thoại deadline **cấp học phần**, không phải hộp thoại cấp lớp có *Số ngày/chương* và *Chọn học sinh & set deadline*. Cần chỉ đường vào hộp thoại đó, hoặc cần quyền giáo viên giảng dạy. |

### Cần thao tác ghi dữ liệu thật (1 mục)

| Tên file | Vướng ở đâu |
|---|---|
| `GV_quy_trinh_diem.gif` | Quay trọn quy trình chốt điểm phải **bấm Lưu ở 4 hộp thoại cấu hình và Đẩy điểm lên IU** — ghi đè điểm thật của lớp. Tôi không tự làm. Bạn quay trên lớp nháp, hoặc cho phép thì tôi làm trên một lớp test. |

---

## Lưu ý về dữ liệu trong ảnh đã chụp

Các ảnh chụp từ hệ thống thật nên có **tên và email sinh viên** (rõ nhất ở `GV_nhomduan_danhsach.png`,
`GV_cham_diem_nhom.png`, `GV_cauhinh_cotdiem.png`, `GV_bangdiem_daydu.png`, `GV_phanhoi_chatai.png`).
Nếu tài liệu sẽ công khai ra ngoài trường, hãy làm mờ các cột đó trước khi phát hành.
