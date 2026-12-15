---
sidebar_position: 2
---

# Chức năng của Quản trị viên

:::info

Quản trị viên quản lý toàn bộ hệ thống: danh mục đào tạo (khoa, chuyên ngành, CTĐT, học phần), lớp học phần, người dùng, cấu hình AI, phản hồi của sinh viên và cảnh báo bảo mật. Quản trị viên cũng có toàn quyền với nội dung của mọi học phần, gồm trợ giảng, bài giảng, bài tập và tài liệu.

:::

## 1. Menu của Quản trị viên

| Mục menu | Dùng để |
|---|---|
| **Khoa** | Danh sách khoa, trưởng khoa |
| **Chuyên ngành** | Danh sách chuyên ngành theo khoa |
| **Chương trình đào tạo** | Danh sách CTĐT, gán chuyên ngành và giám đốc CTĐT |
| **Học phần** | Danh sách học phần; vào từng học phần để quản lý trợ giảng, học liệu |
| **Điểm số** | Bảng điểm của mọi lớp học phần |
| **Lớp học phần** | Danh sách lớp, thành viên, điểm, dự án nhóm |
| **Người dùng** | Tạo, sửa, phân quyền tài khoản; nhập từ Excel |
| **Phản hồi** | 5 mục con: Phản hồi Chat AI, Phản hồi trợ giảng, Thông báo cho sinh viên, Báo lỗi câu hỏi, Cảnh báo bảo mật |
| **Phân tích** | Biểu đồ tổng hợp theo Khoa, Ngành, CTĐT, Lớp và Báo cáo |
| **Nhập dữ liệu** | Đồng bộ danh mục từ hệ thống quản lý đào tạo IU |
| **Cấu hình AI** | Bật/tắt chatbot, chọn model AI, xem báo cáo token, giá model, giới hạn token |

:::tip
Nếu tài khoản có cả vai trò Giảng viên, dùng **Chuyển vai trò** ở menu tài khoản (góc dưới bên trái) để chuyển qua lại. Xem trang [Tổng quan](./overrall#chuyển-vai-trò).
:::

## 2. Danh mục đào tạo

Bốn màn hình **Khoa**, **Chuyên ngành**, **Chương trình đào tạo**, **Học phần** dùng chung một cách thao tác:

- **Ô tìm kiếm** ở thanh trên để tìm theo tên.
- Nút **Tạo mới** (màu xanh lá, góc trên bên phải) để thêm mới.
- Nút **⋮** trên từng thẻ để **chỉnh sửa** hoặc **xóa**.

| Màn hình | Thông tin chính khi tạo / sửa | Bộ lọc |
|---|---|---|
| **Khoa** | Tên khoa, trưởng khoa, mô tả | — |
| **Chuyên ngành** | Tên chuyên ngành, thuộc khoa, mô tả | Theo khoa |
| **Chương trình đào tạo** | Tên CTĐT, chuyên ngành, giám đốc CTĐT, mô tả | — |
| **Học phần** | Mã học phần, tên, CTĐT, học kỳ, mô tả, người được sửa (trưởng nhóm học phần) | Học kỳ, CTĐT |

![Danh sách Khoa](/img/Admin_img/v2_khoa.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách Khoa.</em>
</p>

![Danh sách Chương trình đào tạo](/img/Admin_img/v2_ctdt.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách Chương trình đào tạo, mỗi CTĐT có nhãn chuyên ngành.</em>
</p>

![Danh sách Học phần](/img/Admin_img/v2_hocphan.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách Học phần. Mỗi thẻ ghi mã học phần, học kỳ, số trợ giảng và số học liệu AI.</em>
</p>

:::note
**Trưởng nhóm học phần** là giảng viên được thêm vào danh sách người được sửa của học phần. Chỉ trưởng nhóm học phần và quản trị viên mới tạo, sửa, xóa được trợ giảng của học phần đó.
:::

## 3. Bên trong một Học phần

Bấm vào một học phần để mở. Thanh menu bên trái đổi thành:

| Mục | Nội dung |
|---|---|
| **Trợ giảng** | Danh sách trợ giảng, nhóm theo chương |
| **Giám sát** | Bảng chi tiết tiến độ, điểm, trạng thái làm bài của từng sinh viên |
| **Học liệu** | Hai mục con: **Học liệu gốc** (file tải lên) và **Học liệu AI** (nội dung AI trích xuất từ học liệu gốc) |
| **Phân tích** | Biểu đồ tổng quan học phần |

Trên thanh trên cùng có bộ lọc **năm học / kỳ / đợt**, nút **Quản lý chương** và nút **Tạo mới** (tạo trợ giảng).

![Học phần với trợ giảng nhóm theo chương](/img/GV_img/v2_hocphan_chuong.png)

<p style={{ textAlign: 'center' }}>
  <em>Học phần với các trợ giảng được nhóm theo chương.</em>
</p>

Mỗi thẻ trợ giảng có:

- Các nút nội dung: **Bài giảng AI**, **Blended Learning**, **Bài tập AI**, **Bài tập**, **Tài liệu HT**. Nút chỉ hiện khi trợ giảng đã có nội dung đó.
- **Công tắc bật/tắt** ở góc phải: bật thì sinh viên mới thấy trợ giảng.
- Nút **…**: **Chỉnh sửa** hoặc **Xóa** trợ giảng.

Cách tạo trợ giảng và soạn từng loại nội dung được hướng dẫn chi tiết ở trang **[Giảng viên, mục 2](./teacher#2-trưởng-nhóm-học-phần-xây-dựng-nội-dung)**. Quản trị viên thao tác giống hệt trưởng nhóm học phần.

:::caution Công tắc bật/tắt áp dụng cho cả học phần
Bật một trợ giảng thì sinh viên của **tất cả các lớp** thuộc học phần đều thấy trợ giảng đó. Trợ giảng mới tạo luôn ở trạng thái **tắt**. Chỉ bật khi nội dung đã được kiểm tra xong.
:::

## 4. Điểm số

Xem được bảng điểm của mọi lớp học phần. Cách dùng giống màn hình **Điểm số** của giảng viên, xem [Giảng viên, mục 7](./teacher#7-điểm-số).

![Màn hình Điểm số](/img/Admin_img/v2_diemso.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình Điểm số (thông tin sinh viên đã được làm mờ).</em>
</p>

## 5. Lớp học phần

Danh sách tất cả lớp học phần, có ô tìm kiếm và bộ lọc. Hai nút ở góc trên bên phải:

- **Nhập từ IU**: lấy danh sách lớp từ hệ thống quản lý đào tạo IU.
- **Tạo mới**: tạo lớp thủ công.

![Danh sách Lớp học phần](/img/Admin_img/v2_lophocphan.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách Lớp học phần.</em>
</p>

Bấm vào một lớp để mở. Menu của lớp gồm 4 mục:

| Mục | Nội dung |
|---|---|
| **Phân tích** | Biểu đồ của lớp: thẻ **Tổng quan** (sĩ số, danh sách điểm trung bình) và thẻ **Lớp** |
| **Thành viên** | Danh sách sinh viên của lớp, tìm theo tên hoặc email |
| **Điểm** | Bảng điểm của lớp |
| **Dự án nhóm** | Chia nhóm, đề tài, chấm điểm dự án, gửi danh sách đề tài cho Phòng khảo thí |

![Phân tích của một lớp học phần](/img/Admin_img/v2_lop_phantich.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ Phân tích của một lớp học phần (dữ liệu sinh viên đã được làm mờ).</em>
</p>

## 6. Người dùng

Bảng người dùng gồm các cột: **Email · Tên · Loại người dùng · Chương trình đào tạo · Ngày tạo · Hành động**.

- **Ô tìm kiếm** theo tên hoặc email. Ô **Tất cả người dùng** lọc theo vai trò.
- **Tạo mới**: tạo một tài khoản (email + mật khẩu).
- **Nhập excel**: tạo nhiều tài khoản cùng lúc từ file Excel.
- Cột **Hành động**: sửa thông tin, phân quyền (biểu tượng khiên).
- Nhãn **+1** cạnh loại người dùng nghĩa là tài khoản có thêm vai trò khác.

![Danh sách Người dùng](/img/Admin_img/v2_nguoidung.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách Người dùng (email và tên đã được làm mờ).</em>
</p>

## 7. Phản hồi

Menu **Phản hồi** có 5 mục con. Bốn mục đầu giống phía giảng viên, nhưng quản trị viên xem được dữ liệu **của toàn hệ thống**.

| Mục con | Nội dung | Hướng dẫn chi tiết |
|---|---|---|
| **Phản hồi Chat AI** | Sinh viên chấm sao hoặc báo lỗi một câu trả lời của AI | [Giảng viên, 8.2](./teacher#82-phản-hồi-chat-ai) |
| **Phản hồi trợ giảng** | Sinh viên báo lỗi nội dung hoặc xin nghỉ | [Giảng viên, 8.1](./teacher#81-phản-hồi-trợ-giảng) |
| **Thông báo cho sinh viên** | Thông báo giảng viên gửi cho lớp | [Giảng viên, 8.3](./teacher#83-thông-báo-cho-sinh-viên) |
| **Báo lỗi câu hỏi** | Câu hỏi bị sinh viên báo lỗi trong Bài tập AI, Bài giảng AI, Tài liệu HT | [Giảng viên, 8.4](./teacher#84-báo-lỗi-câu-hỏi) |
| **Cảnh báo bảo mật** | Hành vi bất thường do hệ thống tự phát hiện | Mục 7.1 bên dưới |

![Phản hồi Chat AI](/img/Admin_img/v2_phanhoi_chatai.png)

<p style={{ textAlign: 'center' }}>
  <em>Phản hồi Chat AI của toàn hệ thống (tên người gửi đã được làm mờ).</em>
</p>

![Phản hồi trợ giảng](/img/Admin_img/v2_phanhoi_trogiang.png)

<p style={{ textAlign: 'center' }}>
  <em>Phản hồi trợ giảng. Cột Vấn đề có thể là Bài tập AI, Bài tập, Xin nghỉ, Khác...</em>
</p>

![Báo lỗi câu hỏi](/img/Admin_img/v2_baoloi_cauhoi.png)

<p style={{ textAlign: 'center' }}>
  <em>Báo lỗi câu hỏi, chia 3 thẻ: Bài tập AI, Bài giảng AI, Tài liệu HT.</em>
</p>

### 7.1. Cảnh báo bảo mật

Chỉ quản trị viên xem được mục này. Hệ thống tự quét và ghi lại các hành vi bất thường. Số cảnh báo **chưa xử lý** hiện ở nhãn đỏ cạnh tiêu đề.

**12 loại cảnh báo:**

| Loại | Loại |
|---|---|
| Spam gọi API | Dò mật khẩu đăng nhập |
| Bị chặn 429 liên tục | Gọi API trái quyền liên tục |
| Tự tạo API key | Dò tài nguyên (404 liên tục) |
| Tạo model bất thường | Tài khoản đăng nhập nhiều IP |
| Tạo tài khoản hàng loạt | Thao tác quản trị nhạy cảm |
| Bắt đầu thi bất thường | Tài khoản còn mật khẩu mặc định |

Bảng gồm: **Thời điểm xảy ra · Loại · Đối tượng** (email, vai trò) **· Mô tả · Trạng thái · Thao tác**.

- Lọc theo loại cảnh báo và trạng thái: **Chưa xử lý** (mặc định), **Đã xử lý**, **Bỏ qua**, **Tất cả trạng thái**.
- Thao tác trên từng dòng: **xem chi tiết** hoặc **đánh dấu đã xử lý**.
- Nút **Quét & tải lại**: chạy quét ngay thay vì đợi lần quét tự động.
- Nút **Cài đặt mail**: chọn quản trị viên nhận email khi có cảnh báo mới.

![Cảnh báo bảo mật](/img/Admin_img/v2_canhbao_baomat.png)

<p style={{ textAlign: 'center' }}>
  <em>Cảnh báo bảo mật (email và IP đã được làm mờ).</em>
</p>

:::tip
Loại **Tài khoản còn mật khẩu mặc định** nên được xử lý sớm: nhắc người dùng đổi mật khẩu qua menu tài khoản → **Đổi mật khẩu**.
:::

## 8. Phân tích

Màn hình **Phân tích tổng quan** có 5 thẻ: **Khoa**, **Ngành**, **CTĐT**, **Lớp**, **Báo cáo**. Mỗi thẻ là một bảng biểu đồ, ví dụ thẻ Khoa có: số sinh viên, số chuyên ngành, số trợ giảng theo từng khoa và top sinh viên hoạt động tích cực nhất.

- Dùng các ô lọc phía trên biểu đồ để thu hẹp dữ liệu.
- Nút **…** trên từng biểu đồ để xem chi tiết hoặc tải dữ liệu.

![Phân tích tổng quan, thẻ Khoa](/img/Admin_img/v2_phantich.png)

<p style={{ textAlign: 'center' }}>
  <em>Phân tích tổng quan, thẻ Khoa (tên và email sinh viên đã được làm mờ).</em>
</p>

## 9. Nhập dữ liệu từ IU

Đồng bộ danh mục từ hệ thống quản lý đào tạo IU. Có 4 thẻ: **Khoa**, **Chuyên ngành**, **CTĐT**, **Học phần**.

Mỗi thẻ hiện danh sách lấy từ IU, kèm cột **Trạng thái**:

| Trạng thái | Nghĩa |
|---|---|
| **Đã tồn tại** | Đã có trong hệ thống. Bấm **Sửa** để cập nhật thông tin |
| **Chưa đồng bộ** | Chưa có. Tick ô đầu dòng để chọn |

**Cách đồng bộ:**

1. Bấm **Tải lại** để lấy dữ liệu mới nhất từ IU.
2. Tick các dòng **Chưa đồng bộ** cần đưa vào, chọn thêm thông tin còn thiếu (ví dụ trưởng khoa).
3. Bấm **Cập nhật**.

Dòng tóm tắt phía trên cho biết tổng số, số đã tồn tại, số đang chọn và số đang sửa.

![Nhập dữ liệu từ IU, thẻ Khoa](/img/Admin_img/v2_nhapdulieu.png)

<p style={{ textAlign: 'center' }}>
  <em>Nhập dữ liệu từ IU, thẻ Khoa.</em>
</p>

:::caution
Bấm **Cập nhật** sẽ ghi thẳng vào danh mục đang dùng. Kiểm tra kỹ các dòng đã chọn trước khi bấm.
:::

## 10. Cấu hình AI

Có 4 thẻ.

### 10.1. Cài đặt

- **Chatbot AI CMC University**: công tắc bật/tắt chatbot hỗ trợ cho mọi người dùng đã đăng nhập.
- **Model GPT cho gen / chấm AI**: chọn model cho từng việc:

| Việc | Ghi chú |
|---|---|
| **Bài giảng AI** | Sinh nội dung slide và câu hỏi theo slide |
| **Tạo đề bài tập AI** | Sinh đề kiểm tra từ tài liệu |
| **Chấm đề & chấm FIB** | Chấm bài kiểm tra và câu điền khuyết |
| **Giáo trình AI (Tài liệu HT)** | Lập dàn ý, sinh chương tương tác |

- **Thêm model mới**: nhập tên model (ví dụ `gpt-4.1-mini`), bấm **Thêm model**. Model mới sẽ có trong các ô chọn ở trên.
- Bấm **Lưu cấu hình model** để áp dụng.

![Cấu hình AI, thẻ Cài đặt](/img/Admin_img/v2_cauhinhai.png)

<p style={{ textAlign: 'center' }}>
  <em>Cấu hình AI, thẻ Cài đặt.</em>
</p>

### 10.2. Báo cáo token AI

Thống kê lượng token và chi phí ước tính theo khoảng thời gian (7 ngày, 30 ngày, 90 ngày, tháng này, tháng trước, tùy chọn). Có các thẻ **Tổng quan**, **Xu hướng theo ngày**, **Người dùng**; bảng chi tiết theo model và theo tính năng; mục **Nhận xét nhanh** chỉ ra điểm bất thường. Bấm **Xuất Excel** để tải báo cáo.

### 10.3. Giá model

Bảng giá token vào và token ra (USD / 1 triệu token) của từng model, dùng để tính chi phí trong báo cáo.

- **Thêm model**: thêm một dòng giá mới.
- **Điền giá trống từ OpenRouter**: tự điền giá cho các model chưa có giá.
- Sửa giá trực tiếp trong bảng rồi bấm **Lưu**.

![Cấu hình AI, thẻ Giá model](/img/Admin_img/v2_gia_model.png)

<p style={{ textAlign: 'center' }}>
  <em>Cấu hình AI, thẻ Giá model.</em>
</p>

### 10.4. Giới hạn token

Đặt hạn mức sử dụng AI:

- **Hạn mức chung (mọi người dùng)**: bấm **Thêm hạn mức chung**, chọn chức năng, chu kỳ, hạn mức token.
- **Hạn mức riêng từng người**: bấm **Thêm cho một người** để đặt hạn mức khác cho một tài khoản cụ thể.

Khi chưa đặt hạn mức nào, mọi người dùng AI không giới hạn.

![Cấu hình AI, thẻ Giới hạn token](/img/Admin_img/v2_gioihan_token.png)

<p style={{ textAlign: 'center' }}>
  <em>Cấu hình AI, thẻ Giới hạn token.</em>
</p>
