---
sidebar_position: 3
---
# Chức năng của Giảng viên

import GoalBox from '@site/src/components/GoalBox';

<GoalBox>
Hệ thống AI-Native Learning Ecosystem được thiết kế để **hỗ trợ Giảng viên nâng cao hiệu quả giảng dạy mà không tăng thêm gánh nặng thao tác**, với các chức năng thiết thực như:
  - **Soạn nội dung nhanh với AI:** tải slide lên là có bài giảng AI kèm câu hỏi; tải tài liệu lên là có giáo trình tương tác; AI sinh đề kiểm tra và chấm tự động.
  - **Tổ chức dạy học linh hoạt:** giao bài học trước để sinh viên tự học, thời gian trên lớp tập trung giải đáp, thảo luận, luyện tập nâng cao. Hỗ trợ cả bài giảng Blended xuất từ iSpring.
  - **Tương tác ngay tại lớp:** gọi cả lớp trả lời câu hỏi trên điện thoại, chấm và thống kê tức thì.
  - **Theo dõi và chấm điểm tập trung:** tiến độ tự học, điểm chuyên cần, bài tập, dự án nhóm, đẩy điểm lên IU.
  - **Tái sử dụng học liệu:** trợ giảng, bài giảng, đề thi dùng lại được cho các lớp và học kỳ sau.
</GoalBox>

:::info Ba nhóm quyền của giảng viên

| Nhóm quyền | Được làm gì |
|---|---|
| **Trưởng nhóm học phần** | Giảng viên được quản trị viên thêm vào danh sách người được sửa của học phần. Tạo, sửa, xóa trợ giảng và mọi nội dung của học phần: bài giảng AI, tài liệu HT, bài giảng Blended, bài tập AI, bài tập. |
| **Giảng viên giảng dạy** | Giảng viên dạy một lớp học phần. Đặt deadline cho lớp mình, gán đề bài tập cho lớp, chấm bài, quản lý điểm, gửi thông báo, gọi trả lời trên lớp. |
| **Giám sát** | Được gán theo dõi một lớp nhưng không dạy. Xem được nội dung, deadline, bài nộp và điểm của lớp nhưng **không sửa, không chấm**. Lớp đó hiện nhãn **Giám sát** trong danh sách lớp. |

Một giảng viên có thể vừa là trưởng nhóm học phần, vừa dạy một số lớp, vừa giám sát lớp khác. Mục 2 dành cho trưởng nhóm học phần, mục 3 trở đi dành cho giảng viên giảng dạy.

:::

## 1. Giới thiệu chung

### 1.1. Menu của Giảng viên

Sau khi đăng nhập, thanh menu bên trái có **5 mục**:

| Mục menu | Dùng để làm gì |
|---|---|
| **Học phần** | Vào học phần được phân công, quản lý trợ giảng và nội dung |
| **Điểm số** | Bảng điểm lớp học phần, cấu hình cột điểm, đẩy điểm lên IU |
| **Lớp học phần** | Danh sách lớp, thành viên, điểm và **Dự án nhóm** |
| **Phản hồi** | 4 mục con: *Phản hồi Chat AI*, *Phản hồi trợ giảng*, *Thông báo cho sinh viên*, *Báo lỗi câu hỏi* |
| **Phân tích** | Biểu đồ tổng hợp |

![Danh sách Học phần của giảng viên](/img/GV_img/v2_ds_hocphan.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách Học phần. Mỗi thẻ ghi mã học phần, học kỳ, số trợ giảng và số học liệu AI.</em>
</p>

### 1.2. Bên trong một Học phần

Bấm vào một học phần để mở. Menu bên trái đổi thành:

| Mục | Nội dung |
|---|---|
| **Trợ giảng** | Danh sách trợ giảng, nhóm theo **chương** |
| **Lớp học phần** | Các lớp của học phần mà giảng viên dạy hoặc giám sát |
| **Giám sát** | Bảng chi tiết tiến độ, điểm, trạng thái làm bài từng sinh viên |
| **Học liệu** | **Học liệu gốc** (file tải lên) và **Học liệu AI** (nội dung AI trích từ học liệu gốc) |
| **Phân tích** | Biểu đồ tổng quan học phần |

Thanh trên cùng có ô tìm kiếm, bộ lọc **năm học / kỳ / đợt**, và:

- Với trưởng nhóm học phần: nút **Quản lý chương** và **Tạo mới** (tạo trợ giảng).
- Với giảng viên giảng dạy: nút **Thiết lập** (thời gian đợt học, xem mục 3.1).

![Học phần nhìn từ giảng viên giảng dạy](/img/GV_img/v2_hocphan_gv.png)

<p style={{ textAlign: 'center' }}>
  <em>Học phần nhìn từ giảng viên giảng dạy: nút Thiết lập ở góc trên, biểu tượng đồng hồ (deadline) trên từng trợ giảng.</em>
</p>

### 1.3. Thẻ trợ giảng

Mỗi trợ giảng là một thẻ, có tối đa **5 nút nội dung**. Nút chỉ hiện khi trợ giảng đã có loại nội dung đó.

| Nút | Nội dung |
|---|---|
| **Bài giảng AI** | Slide bài giảng, nội dung giải thích AI viết cho từng slide, câu hỏi theo slide |
| **Blended Learning** | Bài giảng tương tác xuất từ iSpring (HTML5) |
| **Bài tập AI** | Đề kiểm tra do AI sinh từ học liệu, chấm tự động |
| **Bài tập** | Bài tập tự luận/nộp file do giảng viên ra đề và chấm tay |
| **Tài liệu HT** | Tài liệu học tập: giáo trình tương tác do AI soạn, hoặc tài liệu Markdown |

Ở góc phải thẻ:

- **Công tắc bật/tắt** (trưởng nhóm học phần): bật thì sinh viên mới thấy trợ giảng.
- Nút **…**: **Chỉnh sửa** / **Xóa** (trưởng nhóm học phần).
- Biểu tượng **đồng hồ**: đặt deadline cho lớp (giảng viên giảng dạy).

![Thẻ trợ giảng](/img/GV_img/v2_the_trogiang.png)

<p style={{ textAlign: 'center' }}>
  <em>Các trợ giảng nhóm theo chương, mỗi thẻ có các nút nội dung và công tắc bật/tắt.</em>
</p>

### 1.4. Bên trong một Lớp học phần

Mở menu **Lớp học phần** → chọn một lớp. Lớp có 4 mục:

| Mục | Nội dung |
|---|---|
| **Phân tích** | Biểu đồ của riêng lớp đó |
| **Thành viên** | Danh sách sinh viên trong lớp |
| **Điểm** | Bảng điểm của lớp |
| **Dự án nhóm** | Chia nhóm, đề tài, chấm điểm dự án, gửi danh sách đề tài cho Phòng khảo thí |

![Danh sách lớp học phần của giảng viên](/img/GV_img/v2_ds_lop.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách lớp trong học phần. Lớp mà giảng viên chỉ giám sát có nhãn Giám sát.</em>
</p>

---

## 2. Trưởng nhóm học phần: xây dựng nội dung

Phần này dành cho việc tạo trợ giảng và soạn nội dung trước khi lớp học bắt đầu.

:::caution Quy tắc an toàn khi soạn nội dung
Trợ giảng mới tạo luôn ở trạng thái **tắt**. Khi bật công tắc, sinh viên của **tất cả các lớp** trong học phần đều thấy trợ giảng. Hãy soạn và kiểm tra xong toàn bộ nội dung rồi mới bật.
:::

### 2.1. Quản lý chương

Chương dùng để nhóm các trợ giảng cho dễ theo dõi (ví dụ *Chương 1 đến Chương 3*). Trợ giảng chưa gán chương nằm trong nhóm **Chưa phân chương** ở cuối danh sách.

Bấm **Quản lý chương** ở thanh trên:

1. Nhập tên ở ô **Thêm chương mới**, bấm **Thêm chương**.
2. Dùng mũi tên **lên/xuống** để sắp xếp thứ tự chương. Thứ tự này là thứ tự hiển thị cho sinh viên.
3. Bấm **Chọn trợ giảng** trên từng chương để gán trợ giảng vào chương.
4. Biểu tượng bút để đổi tên, thùng rác để xóa chương.

![Hộp thoại Quản lý chương](/img/GV_img/v2_quanly_chuong.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Quản lý chương.</em>
</p>

:::note
Xóa chương **không xóa trợ giảng**. Các trợ giảng trong chương đó chuyển về *Chưa phân chương*.
:::

### 2.2. Tạo trợ giảng

Bấm **Tạo mới** ở thanh trên. Hộp thoại **Tạo mới trợ giảng** gồm:

| Trường | Ghi chú |
|---|---|
| **Tên trợ giảng** *(bắt buộc)* | Danh sách trợ giảng được sắp theo thứ tự ABC, nên đặt số thứ tự ở đầu, ví dụ `01. Giới thiệu chung` |
| **Học liệu** *(bắt buộc)* | Chọn học liệu có sẵn của học phần, hoặc chọn **Tạo mới học liệu** để tải file lên |
| **Tạo bài tập AI** + **Số lượng đề** | Tick nếu muốn AI sinh đề ngay khi tạo. Có thể tạo thêm đề sau |
| **Cấu trúc đề và thang điểm** | Số câu và tổng điểm cho từng dạng: **Trắc nghiệm, Điền từ, Tự luận, Đúng sai**. Cột *Tổng* tự cộng |
| **Ngôn ngữ** | Ngôn ngữ của đề (10 ngôn ngữ) |
| **Không cho dán (paste)** | Mặc định bật: sinh viên không dán được vào câu tự luận và điền khuyết |
| **Đoạn lệnh (prompt) bổ sung để AI tạo đề** | Yêu cầu riêng cho AI khi ra đề |

![Hộp thoại Tạo mới trợ giảng](/img/GV_img/v2_tao_trogiang.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Tạo mới trợ giảng, đã điền cấu trúc đề 20 câu / 10 điểm.</em>
</p>

Tick **Nâng cao** ở góc dưới để hiện thêm:

| Trường | Ghi chú |
|---|---|
| **Đoạn lệnh (prompt) bổ sung để hỏi đáp với AI** | Quy định cách AI trả lời sinh viên khi chat. Đã có sẵn prompt mẫu của trường |
| **Chọn mô hình gốc** *(bắt buộc)* | Model AI dùng cho chat |
| **Gợi ý câu hỏi** | Tối đa 10 câu gợi ý hiện cho sinh viên khi mở chat |
| **Mô tả** | Mô tả ngắn về trợ giảng |

![Phần Nâng cao của hộp thoại tạo trợ giảng](/img/GV_img/v2_tao_trogiang_nangcao.png)

<p style={{ textAlign: 'center' }}>
  <em>Phần Nâng cao của hộp thoại tạo trợ giảng.</em>
</p>

Bấm **Tạo mới**. Hệ thống thông báo trợ giảng đã được tạo ở trạng thái tắt. Bài giảng AI, Tài liệu HT, Bài giảng Blended và Bài tập thủ công được thêm sau, trong hộp thoại **Chỉnh sửa**.

### 2.3. Hộp thoại Chỉnh sửa trợ giảng

Trên thẻ trợ giảng, bấm **…** → **Chỉnh sửa**. Hộp thoại có **6 thẻ**:

| Thẻ | Nội dung | Mục |
|---|---|---|
| **Cơ bản** | Tên, học liệu, phần Nâng cao (prompt chat, model, gợi ý câu hỏi, mô tả) | — |
| **Tài liệu HT** | Giáo trình tương tác do AI soạn, hoặc tài liệu Markdown | 2.4 |
| **Bài tập AI** | Cấu hình đề, tạo đề, import đề, danh sách đề | 2.5 |
| **Bài tập** | Bài tập tự luận / nộp file do giảng viên ra đề | 2.6 |
| **Bài giảng AI** | Tải slide lên, AI viết nội dung và câu hỏi cho từng slide | 2.7 |
| **Bài giảng Blended** | Tải bài giảng iSpring (HTML5) lên | 2.8 |

![Thẻ Cơ bản của hộp thoại Chỉnh sửa](/img/GV_img/v2_sua_coban.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ Cơ bản. Sửa xong bấm Cập nhật.</em>
</p>

### 2.4. Tài liệu HT (Tài liệu học tập)

Thẻ **Tài liệu HT** có 2 chế độ ở góc trên bên trái:

- **Giáo trình tương tác**: AI soạn một chương học có xen kẽ hoạt động (trắc nghiệm, điền khuyết, thẻ ghi nhớ...). Sinh viên học từng phần và làm hoạt động ngay trong bài.
- **Tài liệu (Markdown)**: tự soạn văn bản bằng Markdown (thay cho mục *Bài đọc* trước đây).

Giáo trình tương tác được làm qua **3 bước**: **1. Tài liệu → 2. Dàn ý → 3. Xem & xuất bản**.

#### Bước 1: Tài liệu nguồn và thiết lập chương

**Tài liệu nguồn**, chọn một trong ba cách:

- Dán nội dung vào ô lớn.
- **Tải file** `.docx`, `.pptx`, `.pdf`, `.txt`.
- **Chọn từ Học liệu AI** của học phần.

Tối đa **60.000 ký tự**. Bộ đếm ở góc dưới ô nhập.

**Thiết lập chương** (cột bên phải):

| Thiết lập | Ghi chú |
|---|---|
| **Tên chương** | Để trống thì AI tự đặt |
| **Người học** | Mặc định *Sinh viên đại học* |
| **Ngôn ngữ nội dung** | AI soạn toàn bộ chương bằng ngôn ngữ này, kể cả khi tài liệu nguồn viết bằng ngôn ngữ khác |
| **Độ khó câu hỏi** | **Cơ bản** (hiểu khái niệm), **Vận dụng** (tình huống mới, 2 bước suy luận), **Nâng cao** (nhiều dữ kiện, phân tích, đánh giá) |
| **Số câu hỏi kiểm tra cuối chương** | Mặc định 8 |
| **Mức tương tác** | **Vừa** (~40% hoạt động), **Cao** (~55%), **Rất cao** (~70%) |

**Loại hoạt động**, tick những loại muốn có:

| | |
|---|---|
| Trắc nghiệm, đúng/sai | Sơ đồ quy trình, bản đồ khái niệm |
| Điền khuyết | Bảng so sánh |
| Ghép cặp, sắp xếp | Tình huống |
| Thẻ ghi nhớ | Câu hỏi suy ngẫm |
| Ví dụ giải mẫu | Đoạn mã (môn lập trình) |

Ô **Chỉ dẫn riêng cho AI** để thêm yêu cầu riêng, ví dụ *"Lấy ví dụ trong ngành ngân hàng"*.

![Bước 1: Tài liệu nguồn và thiết lập chương](/img/GV_img/v2_tlht_b1.png)

<p style={{ textAlign: 'center' }}>
  <em>Bước 1: Tài liệu nguồn và Thiết lập chương.</em>
</p>

Bấm **Lập dàn ý bằng AI**.

#### Bước 2: Duyệt dàn ý

AI đề xuất dàn ý gồm nhiều phần (thường khoảng 6 phần). Mỗi phần có tên và đoạn mô tả trọng tâm. Giảng viên có thể:

- Sửa tên và nội dung từng phần.
- Đổi thứ tự bằng mũi tên **lên/xuống**, xóa bằng thùng rác, **Thêm phần**.
- Sửa **Thông tin chương** ở cột phải: tên chương, câu dẫn, mục tiêu học tập (mỗi dòng một mục tiêu), câu hỏi khởi động.

![Bước 2: Duyệt dàn ý](/img/GV_img/v2_tlht_b2_danyi.png)

<p style={{ textAlign: 'center' }}>
  <em>Bước 2: Duyệt dàn ý.</em>
</p>

Bấm **Sinh chương tương tác**. Việc sinh chạy trên máy chủ, mất vài phút. **Có thể đóng trang** rồi quay lại sau.

#### Bước 3: Xem, chỉnh sửa và xuất bản

Chương hoàn chỉnh hiện ra với mục lục bên trái (Giới thiệu, các phần, Tổng kết & kiểm tra, Thuật ngữ). Thanh công cụ có:

- **Chỉnh sửa**: sửa trực tiếp chữ và hoạt động trong chương.
- **Xem như sinh viên**: xem đúng giao diện sinh viên sẽ thấy.
- **↶ ↷**: hoàn tác / làm lại.
- **Xuất bản**: đưa chương cho sinh viên học.

![Bước 3: Xem chương đã sinh](/img/GV_img/v2_tlht_b3_xem.png)

<p style={{ textAlign: 'center' }}>
  <em>Bước 3: Chương tương tác đã sinh xong, đang ở chế độ Chỉnh sửa.</em>
</p>

Khi bấm **Xuất bản**, hệ thống hỏi xác nhận trạng thái kiểm duyệt:

| Lựa chọn | Kết quả |
|---|---|
| **Tôi đã kiểm tra toàn bộ nội dung do AI tạo ra** | Chương xuất bản bình thường |
| **Tôi chưa kiểm tra đầy đủ nhưng vẫn muốn xuất bản** | Chương có nhãn **Chưa kiểm duyệt đủ**, sinh viên thấy dải cảnh báo vàng *"Nội dung do AI tạo, chưa được kiểm duyệt đầy đủ"* |

Phải tick ô **Xác nhận trách nhiệm** rồi mới bấm được **Xác nhận và xuất bản**.

![Xác nhận trước khi xuất bản](/img/GV_img/v2_tlht_xuatban.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại xác nhận trước khi xuất bản.</em>
</p>

Sau khi xuất bản, góc trên hiện nhãn **Đã xuất bản** (và *Chưa kiểm duyệt đủ* nếu chọn lựa chọn thứ hai). Bấm **Về bản nháp** để thu hồi chương về bản nháp, sinh viên sẽ không thấy nữa.

![Chương đã xuất bản](/img/GV_img/v2_tlht_daxuatban.png)

<p style={{ textAlign: 'center' }}>
  <em>Chương đã xuất bản, có nhãn Chưa kiểm duyệt đủ và nút Về bản nháp.</em>
</p>

:::tip
Nên chọn **Tôi đã kiểm tra toàn bộ nội dung** sau khi đã đọc hết chương bằng **Xem như sinh viên**. Dải cảnh báo vàng khiến sinh viên ít tin tưởng nội dung hơn.
:::

### 2.5. Bài tập AI

Thẻ **Bài tập AI** gồm:

- **Thông tin cấu hình**: tiêu đề, thời gian làm bài (phút). Biểu tượng bút để sửa, thùng rác để xóa cấu hình.
- **Bố cục câu hỏi**: số câu và điểm của từng dạng, tùy chọn *Không cho dán*, tổng cộng.
- **Tạo đề mới**: AI sinh thêm một đề theo cấu hình.
- **Import đề**: nhập đề từ file (xem 2.5.5).
- **Danh sách đề**: mỗi đề có công tắc bật/tắt, nút tải xuống, sửa, xóa.

![Thẻ Bài tập AI](/img/GV_img/v2_baitapai_tab.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ Bài tập AI với cấu hình 20 câu / 10 điểm và một đề đã tạo.</em>
</p>

#### 2.5.1. Bốn dạng câu hỏi

| Dạng câu hỏi | AI chấm thế nào |
|---|---|
| **Trắc nghiệm** | So khớp đáp án đã chọn |
| **Điền từ** | AI so khớp ngữ nghĩa với đáp án mẫu, giảng viên có thể chấm lại tay |
| **Tự luận** | AI chấm theo tiêu chí và trọng số % giảng viên đặt |
| **Đúng/Sai** | So khớp lựa chọn Đúng hoặc Sai của từng ý |

#### 2.5.2. Kiểm tra câu hỏi và đáp án

Bấm biểu tượng bút trên một đề để mở chi tiết và rà soát từng câu:

**1. Trắc nghiệm**: sửa câu hỏi, các phương án A, B, C, D; bấm vào ký tự để chọn đáp án đúng (màu xanh lá); đặt điểm cho câu.

![Chỉnh sửa câu hỏi trắc nghiệm](/img/GV_img/GV_tracnghiem.png)

<p style={{ textAlign: 'center' }}>
  <em>Chỉnh sửa câu hỏi Trắc nghiệm.</em>
</p>

**2. Điền từ**: sửa câu dẫn có chỗ trống và đáp án mẫu.

![Chỉnh sửa câu hỏi điền từ](/img/GV_img/GV_dientu.png)

<p style={{ textAlign: 'center' }}>
  <em>Chỉnh sửa câu hỏi Điền từ.</em>
</p>

**3. Tự luận**: nhập **đáp án mẫu** và **tiêu chí chấm điểm**, mỗi tiêu chí một dòng kèm trọng số %.

> **Cơ chế tính điểm:** điểm của sinh viên bằng tổng trọng số các tiêu chí đạt được nhân với điểm câu hỏi.
> *Ví dụ:* câu hỏi 0,6 điểm, sinh viên đạt tiêu chí *"Clarity of explanation (40%)"* thì được `40% × 0,6 = 0,24 điểm` cho tiêu chí đó.

![Chỉnh sửa câu hỏi tự luận](/img/GV_img/GV_tuluan.png)

<p style={{ textAlign: 'center' }}>
  <em>Chỉnh sửa câu hỏi Tự luận và tiêu chí chấm điểm.</em>
</p>

**4. Duyệt câu hỏi**: bấm **nút màu vàng (biểu tượng khiên)** ở góc trên bên phải mỗi câu để đánh dấu **Đã kiểm duyệt**. Nút thùng rác màu đỏ để xóa câu.

![Câu hỏi đã được kiểm duyệt](/img/GV_img/GV_cauhoikiemduyet.png)

<p style={{ textAlign: 'center' }}>
  <em>Ví dụ câu hỏi đã được kiểm duyệt.</em>
</p>

#### 2.5.3. Sửa điểm bài làm của sinh viên

Khi AI chấm chưa đúng, giảng viên sửa tay:

1. Trên thẻ trợ giảng, bấm **Bài tập AI**, tìm đến **lịch sử làm bài** của sinh viên.
2. Bấm **Chỉnh sửa** ở dòng lượt làm bài cần sửa.
3. Nhập lại điểm cho câu bị chấm sai, lưu lại.

Câu **Điền từ** do AI chấm theo ngữ nghĩa nên đôi khi sai. Bảng kết quả chi tiết có riêng phần câu Điền từ để đối chiếu nhanh đáp án mẫu và câu trả lời của sinh viên.

![Sửa điểm sinh viên](/img/gif-new/suadiemsvien.gif)

<p style={{ textAlign: 'center' }}>
  <em>Thao tác sửa điểm bài làm của sinh viên.</em>
</p>

#### 2.5.4. Các tùy chọn khác của đề

- **Ngôn ngữ đề**: 10 ngôn ngữ (Việt, Anh, Trung, Nhật, Hàn, Pháp, Đức, Tây Ban Nha, Nga, Thái).
- **Không cho dán (paste)**: *Có* (mặc định) thì sinh viên phải tự gõ câu Tự luận và Điền từ.
- **Bài đọc kèm đề**: gắn một tệp bài đọc vào đề; khi làm bài, màn hình chia đôi, bên trái là bài đọc, bên phải là câu hỏi. Chọn tệp ở ô **`-- Chọn tệp bài đọc --`** (lấy từ học liệu của trợ giảng).
- **Prompt tùy chỉnh**: ví dụ *"Nội dung câu hỏi bằng tiếng Đức"*, *"Tập trung vào kỹ năng phân tích"*.
- **Số lượt làm bài**: mỗi sinh viên làm tối đa **3 lượt** một bài tập AI. Thẻ bài tập hiện *"Số lần đã làm: x/3"*.

#### 2.5.5. Xuất và nhập đề

**Tải đề ra file**: mỗi đề có nút **Tải xuống** với 3 lựa chọn:

| Lựa chọn | Kết quả |
|---|---|
| **Tải đề kiểm tra** | File `.docx` đề bài (không đáp án), dùng để in |
| **Tải đáp án** | File `.docx` đề bài kèm đáp án và giải thích |
| **Tải file .md để sửa** | File Markdown đúng mẫu import, sửa xong import ngược lại |

**Import đề từ file**, khi đã có sẵn ngân hàng câu hỏi:

1. Bấm **Import đề**.
2. Kéo–thả hoặc chọn file `.md`, `.docx`, `.txt`.
3. Hệ thống đếm số câu theo từng dạng. Nếu chưa khớp cấu hình đề, hệ thống báo **"Chưa đủ theo cấu hình đề"** và chưa cho import.
4. Bấm **Import**.

![Hộp thoại Import đề từ file](/img/GV_img/GV_import_de.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Import đề từ file.</em>
</p>

**Chuyển đề về mẫu import**, khi file câu hỏi chưa đúng mẫu:

1. Mở **Chuyển đề về mẫu import**.
2. Dán câu hỏi thô vào ô **Nhập câu hỏi thô của bạn**, hoặc bấm **Tải file câu hỏi**.
3. Bấm **Lấy prompt** → **Copy prompt**.
4. Dán prompt vào một công cụ AI bất kỳ, lưu kết quả thành file `.md`.
5. Import file đó như trên.

### 2.6. Bài tập (bài tập thủ công)

Dùng cho bài tập tự luận hoặc nộp file (ảnh, PDF, Excel) do giảng viên ra đề và chấm tay.

**Bước 1: Tạo cấu hình.** Ở thẻ **Bài tập**, bấm **Tạo cấu hình mới**, nhập:

- **Tên cấu hình** *(bắt buộc)*, **Mô tả**
- **Số câu hỏi** *(bắt buộc)*: mọi đề của trợ giảng này đều có đúng số câu này
- **Tổng điểm** *(bắt buộc)*

Bấm **Lưu cấu hình**.

![Tạo cấu hình bài tập](/img/GV_img/v2_baitap_cauhinh.png)

<p style={{ textAlign: 'center' }}>
  <em>Thiết lập cấu hình bài tập: 2 câu, 10 điểm.</em>
</p>

**Bước 2: Tạo đề.** Bấm **Tạo đề mới**, hộp thoại **Tạo đề bài tự luận** mở ra:

| Trường | Ghi chú |
|---|---|
| **Tiêu đề đề bài** *(bắt buộc)* | |
| **Mô tả** | Hướng dẫn chung cho sinh viên |
| **Chọn lớp** | Chọn được nhiều lớp. Chỉ lớp được chọn mới thấy đề này |
| **Câu 1, Câu 2, ...** | Nội dung câu hỏi và **Điểm** của từng câu |
| **Đính kèm file** | Mỗi câu đính kèm được ảnh, PDF hoặc Excel, tối đa 5 MB |

Bấm **Lưu đề bài**.

![Hộp thoại Tạo đề bài tự luận](/img/GV_img/v2_baitap_taode.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Tạo đề bài tự luận.</em>
</p>

Đề vừa tạo hiện trong **Danh sách đề**, có công tắc bật/tắt, nút sửa và xóa. Nếu có nhiều đề cho cùng một lớp, mỗi sinh viên được **chọn ngẫu nhiên một đề**.

![Danh sách đề bài tập](/img/GV_img/v2_baitap_dsde.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách đề của bài tập thủ công.</em>
</p>

:::note Ai làm bước nào
Trưởng nhóm học phần soạn cấu hình và đề. Giảng viên giảng dạy mở **Bài tập** trên thẻ trợ giảng, thẻ **Đề bài** để **gán đề cho lớp mình**, và chấm bài ở thẻ **Danh sách sinh viên** (xem mục 3.3).
:::

### 2.7. Bài giảng AI

Ở thẻ **Bài giảng AI**:

1. Kéo–thả hoặc bấm **Chọn tệp** để tải slide lên. Hỗ trợ **JPEG, PNG, JPG, PPTX, PDF**, tối đa **10 MB**.
2. AI tách từng slide, viết **nội dung giải thích** và **câu hỏi** cho mỗi slide. Hộp tiến trình hiện *"Đang tạo nội dung... x/y"*. Bấm **Ẩn tiến trình** để làm việc khác trong lúc chờ.

![Tải slide lên cho Bài giảng AI](/img/GV_img/v2_bgai_tailen.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ Bài giảng AI khi chưa có bài giảng.</em>
</p>

![AI đang tạo nội dung cho từng slide](/img/GV_img/v2_bgai_dangtao.png)

<p style={{ textAlign: 'center' }}>
  <em>AI đang tạo nội dung cho từng slide.</em>
</p>

Sau khi tạo xong, màn hình chia 3 phần:

- **Cột trái**: danh sách slide. Nút **+** để chèn slide mới.
- **Giữa**: hình slide.
- **Phải**: nội dung AI viết (Nội dung chính, Ví dụ, Tóm tắt). Nút **↻** để AI viết lại, nút bút để sửa tay.

Thanh dưới cùng có **Trang trước / Trang sau**, **Danh sách câu hỏi**, **Xuất/Nhập câu hỏi**. Dòng *"Để tiếp tục bài học, cần trả lời: N câu hỏi"* cho biết sinh viên phải trả lời đúng bao nhiêu câu mới sang được slide sau.

![Một slide của Bài giảng AI](/img/GV_img/v2_bgai_slide.png)

<p style={{ textAlign: 'center' }}>
  <em>Một slide của Bài giảng AI: hình slide và nội dung AI viết.</em>
</p>

Bấm **Danh sách câu hỏi** để xem và sửa câu hỏi của slide: nội dung, các lựa chọn, đáp án đúng, giải thích. Có nút **Thêm câu hỏi**, **Xóa tất cả**, và trên từng câu có nút duyệt, ẩn/hiện, khóa, xóa.

![Danh sách câu hỏi của slide](/img/GV_img/v2_bgai_cauhoi.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách câu hỏi của một slide.</em>
</p>

Các công cụ khác khi soạn:

- **Số câu cần trả lời để qua slide**: đổi trong phần chỉnh sửa.
- **Xuất / nhập câu hỏi hàng loạt** (hộp thoại **Quản lý câu hỏi slide**): tick slide muốn xuất, hệ thống tạo file Markdown theo mẫu `## Slide X: Tiêu đề`. Khi nhập, chọn **Cập nhật** (ghi đè câu cũ) hoặc **Thêm** (giữ câu cũ). Slide không tồn tại sẽ bị bỏ qua.
- **Nhúng video vào slide**: gắn link video, trình phát có nút lùi/tới 10 giây và phóng to. Nguồn chặn nhúng sẽ hiện link *"Video không hiển thị?"* để mở tab mới.
- **Chèn / xóa slide ở giữa bài**, không chỉ thêm ở cuối.

### 2.8. Bài giảng Blended

Dùng cho bài giảng tương tác soạn bằng **iSpring** và xuất ra **HTML5**.

:::info Chuẩn bị file
Trong iSpring chọn **Publish → HTML5**. iSpring tạo một thư mục tên *"&lt;tên bài&gt; (Published)"*. Có 2 cách tải lên:
- Kéo thả **cả thư mục** đó vào ô *Chọn cả thư mục (Published)*. Không cần nén.
- Hoặc nén thư mục thành **.zip** rồi chọn ở ô *Chọn file .zip*. Nên dùng cách này khi mạng chậm hoặc thư mục có rất nhiều file (trên khoảng 900 file).

Hệ thống chỉ nhận bản xuất HTML5 của iSpring. **Không hỗ trợ file .h5p.**
:::

Các bước:

1. Nhập **Tên bài giảng** *(bắt buộc)*. Đây là tên sinh viên nhìn thấy.
2. **Yêu cầu hoàn thành trước** (tùy chọn): chọn một bài giảng Blended khác mà sinh viên phải học xong mới mở được bài này. Mặc định *Không yêu cầu — vào được ngay*.
3. Chọn thư mục hoặc file .zip. Hệ thống tải lên và kiểm tra.

![Thẻ Bài giảng Blended](/img/GV_img/v2_blended_tailen.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ Bài giảng Blended khi chưa tải bài.</em>
</p>

Tải xong, thẻ hiện số file, dung lượng, số slide và trạng thái **Sẵn sàng**. Các thao tác:

| Thao tác | Tác dụng |
|---|---|
| **Hiển thị cho sinh viên** | Công tắc, **mặc định tắt**. Bật thì sinh viên mới thấy nút *Blended Learning* |
| **Xem thử** | Mở bài giảng như sinh viên |
| **Thay bằng bài giảng khác** | Tải bản mới thay bản cũ. **Tiến độ của sinh viên sẽ bắt đầu lại từ đầu** |
| Biểu tượng bút | Đổi tên bài giảng |
| Thùng rác | Xóa bài giảng |

![Bài giảng Blended đã tải lên](/img/GV_img/v2_blended_xong.png)

<p style={{ textAlign: 'center' }}>
  <em>Bài giảng Blended đã tải lên, trạng thái Sẵn sàng.</em>
</p>

:::note
*Số slide* chỉ hiện sau khi có người mở bài giảng lần đầu. Tiến độ Blended được tính vào cột **Blended** (Đạt / Không đạt) trong bảng điểm nếu giảng viên bật cột đó (xem mục 7).
:::

---

## 3. Giảng viên giảng dạy: vận hành lớp học

### 3.1. Thiết lập thời gian đợt học

Trong học phần, bấm **Thiết lập** ở góc trên bên phải. Hộp thoại **Thiết lập thời gian học** cho năm học, kỳ, đợt đang chọn:

- **Thời gian bắt đầu đợt học** và **Thời gian kết thúc đợt học**.
- Danh sách **các lớp học phần bạn đang dạy trong đợt này**. Thời gian được áp dụng cho tất cả các lớp đó.

Bấm **Lưu**.

![Hộp thoại Thiết lập thời gian học](/img/GV_img/v2_thietlap_dothoc.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Thiết lập thời gian học, áp dụng cho 3 lớp giảng viên đang dạy.</em>
</p>

### 3.2. Đặt deadline cho trợ giảng

Bấm **biểu tượng đồng hồ** trên thẻ trợ giảng. Hộp thoại deadline có các thẻ theo nội dung của trợ giảng: **Bài giảng**, **Bài tập AI**, **Bài tập**, **Bài giảng Blended** (thẻ chỉ hiện khi trợ giảng có nội dung đó).

Với mỗi lớp trong danh sách:

| Mục | Ghi chú |
|---|---|
| **Bắt đầu** / **Kết thúc** | Thời gian mở và hạn hoàn thành. Nút bên cạnh để sao chép nhanh sang lớp khác |
| **Tự động lên lịch cho các chương tiếp theo** | Tick rồi nhập **Số ngày** (ngày/chương): hệ thống tự tính deadline cho các trợ giảng tiếp theo theo khoảng cách đó |
| **Deadline riêng** | Bấm **Thêm** để đặt deadline khác cho một vài sinh viên (xem 3.4) |

Bấm **Lưu thay đổi (n)** (n là số thay đổi chưa lưu). **Khôi phục** để bỏ các thay đổi.

![Hộp thoại đặt deadline](/img/GV_img/v2_deadline.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại đặt deadline, thẻ Bài giảng, cho 3 lớp.</em>
</p>

:::caution
- Lớp mà giảng viên chỉ **giám sát** hiện nhãn *Giám sát · chỉ xem* và không sửa được.
- Hộp thoại **không đóng** khi bấm ra ngoài. Nếu còn thay đổi chưa lưu mà bấm ✕, hệ thống hỏi lại; chọn **Tiếp tục chỉnh sửa** để quay lại.
:::

### 3.3. Chấm bài tập thủ công

Trên thẻ trợ giảng, bấm **Bài tập**. Giảng viên thấy 2 thẻ:

- **Đề bài**: xem đề, gán đề cho lớp mình dạy.
- **Danh sách sinh viên**: danh sách bài nộp.

**Danh sách bài nộp** gồm các cột: *Sinh viên · Email · Lớp · Đề bài · Trạng thái · Nộp lúc · Điểm · Lần nộp · Người chấm · Thao tác*. Lọc theo lớp ở ô **Tất cả lớp**.

![Danh sách bài nộp](/img/GV_img/v2_baitap_dsnop.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách bài nộp, có một bài đang Chờ chấm.</em>
</p>

Bấm **Chấm bài**. Màn hình chấm gồm:

- Thông tin sinh viên, lớp, bài tập, **thời gian nộp**, **tình trạng nộp** (*Đúng hạn* hoặc nộp muộn bao lâu).
- Từng câu: đề bài, **câu trả lời của sinh viên**, **file đính kèm** (bấm để xem trước ngay bên cạnh, không cần tải về), ô **Điểm** (tối đa theo điểm câu) và ô **Nhận xét**.
- Ô **Nhận xét chung**.
- Dòng **Tổng điểm đã chấm** tự cộng.

Bấm **Lưu điểm**. Trạng thái bài chuyển sang **Đã chấm**, sinh viên thấy điểm và nhận xét.

![Màn hình chấm bài](/img/GV_img/v2_baitap_chamdiem.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình chấm bài: đã chấm 8,5/10 điểm, cột trái chuyển sang Đã chấm.</em>
</p>

**Yêu cầu nộp lại**: khi bài sai yêu cầu hoặc file hỏng, bấm **Yêu cầu nộp lại**. Sinh viên thấy thông báo *"Giáo viên yêu cầu nộp lại"* và được nộp lại.

| Trạng thái | Ý nghĩa |
|---|---|
| **Đang làm** | Sinh viên đã mở bài, chưa nộp |
| **Chờ chấm** | Đã nộp, đang đợi giảng viên |
| **Đã chấm** | Đã có điểm |
| **Yêu cầu nộp lại** | Giảng viên trả bài, chờ sinh viên nộp lại |

:::note
- Sinh viên nộp file **JPG, PNG, PDF, XLSX**, tối đa **5 MB mỗi câu**.
- Trước khi giảng viên chấm, sinh viên có thể **Rút bài để sửa lại**.
- Nộp quá hạn, sinh viên phải xác nhận qua hộp thoại **Nộp bài muộn**.
- Giảng viên giám sát thấy dòng *"Bạn là giám sát lớp này · chỉ xem, không chấm điểm"*.
:::

### 3.4. Deadline riêng cho từng sinh viên

Dùng khi một vài sinh viên được gia hạn (ốm, đi thi đấu, học bù...) mà không muốn đổi deadline của cả lớp.

1. Trong hộp thoại deadline, ở lớp cần chỉnh, mở **Deadline riêng** → **Thêm**.
2. Chọn sinh viên.
3. Nhập **Bắt đầu** và **Kết thúc** riêng.
4. **Lưu thay đổi**.

Sinh viên có deadline riêng được đánh dấu chấm vàng (*Đang có override*). Mọi tính toán của sinh viên đó (điểm tự học, nộp đúng hạn/muộn) dùng deadline riêng.

### 3.5. Nhắc hạn nộp tự động

Hệ thống tự gửi nhắc khi gần đến hạn của **bài tập AI** và **bài tập thủ công**, với điều kiện trợ giảng đang bật và lớp đã có deadline. Thẻ bài tập của sinh viên hiện **Sắp tới hạn nộp** hoặc **Đã quá hạn**.

### 3.6. Công cụ khi đang giảng trên slide

Đây là các công cụ dùng **trong lúc đứng lớp**, trên màn hình **Bài giảng AI**.

**Chọn lớp trước khi giảng.** Ở góc trên bên phải có ô **chọn lớp**. Mọi số liệu dưới đây đều tính theo lớp. Chưa chọn lớp thì các nút mờ đi và hiện nhắc *"Chọn lớp trước khi giảng bài"*.

![Màn hình Bài giảng AI khi đang giảng](/img/GV_img/GV_thanhcongcu_slide.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình Bài giảng AI: ô chọn lớp ở trên, các nút thao tác ở thanh dưới.</em>
</p>

**Kiến thức mờ.** Khi tự học, sinh viên bấm **Chưa hiểu** ở slide và mô tả phần chưa nắm được. Nút **Kiến thức mờ (n)** trên thanh công cụ hiện số ghi chú của slide hiện tại; bấm vào để xem hộp thoại **Nội dung cần giải thích thêm**. Danh sách này **ẩn danh tính** sinh viên. Trước buổi học, lướt các slide có nhiều Kiến thức mờ để biết cần giảng kỹ chỗ nào.

![Hộp thoại Nội dung cần giải thích thêm](/img/GV_img/GV_kienthucmo_dialog.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Nội dung cần giải thích thêm.</em>
</p>

**Tỉ lệ trả lời đúng theo slide.** Nút này hiện tỉ lệ trả lời đúng của cả lớp ở slide hiện tại, màu thay đổi theo tỉ lệ. Bấm vào để xem bảng *Sinh viên · Đúng · Tổng · Tỉ lệ*.

---

## 4. Theo dõi lớp học

### 4.1. Lớp học và thành viên

Menu **Lớp học phần** liệt kê các lớp giảng viên dạy hoặc giám sát. Mở lớp → **Thành viên** để xem danh sách sinh viên.

### 4.2. Phân tích

Biểu đồ trực quan theo học phần hoặc theo lớp: phân bổ điểm, tiến độ học theo trợ giảng, tỉ lệ làm bài, điểm trung bình giữa các lớp. Dùng các ô lọc phía trên (mã phân tích, nhóm, học phần, lớp, trợ giảng) để thu hẹp dữ liệu.

![Dashboard Phân tích học phần](/img/GV_img/GV_phantichhocphan.png)

<p style={{ textAlign: 'center' }}>
  <em>Dashboard Phân tích học phần.</em>
</p>

### 4.3. Giám sát

Khác với Phân tích (biểu đồ), mục **Giám sát** trong học phần cho dữ liệu dạng bảng của từng sinh viên:

- **Kết quả bài tập**: sinh viên đã làm (điểm cao nhất, các lần làm, trạng thái) và sinh viên chưa làm.
- **Bảng tổng kết điểm**: điểm từng bài và trung bình.
- **Tự học**: số slide đã xem, thời gian học so với deadline.

Lọc theo tên, email, lớp, trợ giảng, học phần.

![Giao diện Giám sát](/img/GV_img/GV_giamsat.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện Giám sát tiến độ và điểm số.</em>
</p>

---

## 5. Hỏi – đáp trực tiếp trên lớp

Cho phép giảng viên **gọi cả lớp trả lời câu hỏi ngay trong giờ học** trên điện thoại/máy tính của sinh viên, hệ thống chấm và thống kê tự động.

Có **2 nơi** khởi động hỏi đáp trên lớp:

| Nơi khởi động | Nguồn câu hỏi | Dùng khi |
|---|---|---|
| Nút **Hỏi trên lớp** trên thanh công cụ slide | Câu hỏi gắn theo từng slide | Đang trình chiếu bài giảng, muốn kiểm tra ngay slide vừa dạy |
| Thẻ **Gọi trả lời** trong Bài tập AI | Câu hỏi trong bộ đề của trợ giảng | Muốn dùng ngân hàng đề có sẵn, nhiều tính năng hơn (audio, tự động chuyển câu) |

Phía sinh viên, cả hai trường hợp đều vào cùng một chỗ: menu **Trả lời câu hỏi**.

:::tip
Lượt gọi trả lời được dùng để tính **Điểm trợ giảng** trong điểm chuyên cần (xem mục 7.3). Sinh viên được gọi mà không trả lời lần nào sẽ bị tính là *không tham gia* trợ giảng đó.
:::

### 5.1. Hỏi từ slide bài giảng

1. Mở **Bài giảng AI** của trợ giảng, chọn lớp ở ô góc trên bên phải, rồi chuyển đến slide muốn hỏi.
2. Bấm nút **Hỏi trên lớp** (viền xanh lá) ở thanh dưới cùng. Màn hình chuyển sang chế độ hỏi đáp toàn màn hình.
3. Cột điều khiển bên trái:
   - **Ô chọn lớp**: lớp sẽ nhận câu hỏi.
   - **Ô chọn đối tượng**: mặc định **Tất cả (n sinh viên)**; mở ra để chỉ định một sinh viên, hoặc bấm 🔄 để **bốc ngẫu nhiên**.
   - **Thời gian**: thời gian trả lời. Bấm ⚙ để mở **Cấu hình ngưỡng điểm**, bấm 🔊 để bật/tắt âm thanh.
   - **Tự động**: tick để tự chuyển sang câu tiếp theo sau mỗi lượt.
   - Khối **CHẾ ĐỘ HIỂN THỊ**: cấu hình nghe audio, xem mục 5.4.
4. Bấm **Giao bài** để phát câu hỏi xuống máy sinh viên.
5. Trong lúc chờ, màn hình hiện số sinh viên đã trả lời kèm đồng hồ đếm ngược.
6. Hết lượt, kết quả từng sinh viên hiện ngay bên dưới. Bấm **Đổi câu hỏi** để chuyển câu khác, hoặc **Phản hồi** để báo lỗi câu hỏi.

![Bảng Hỏi đáp tương tác trên slide](/img/GV_img/GV_hoitrenlop_panel.png)

<p style={{ textAlign: 'center' }}>
  <em>Bảng Hỏi đáp tương tác trên slide, đang trong một lượt gọi.</em>
</p>

### 5.2. Gọi trả lời từ Bài tập AI

Mở **Bài tập AI** của trợ giảng. Với tài khoản giảng viên sẽ có 3 thẻ:

| Thẻ | Nội dung |
|---|---|
| **Bài tập AI** | Xem, sửa, duyệt đề |
| **Gọi trả lời** | Hỏi trực tiếp trên lớp |
| **Thống kê trả lời** | Điểm và thời gian trả lời của từng sinh viên |

**Thiết lập một lượt gọi**, ở thẻ **Gọi trả lời**:

| Thiết lập | Ghi chú |
|---|---|
| **Chọn lớp** | Lớp học phần sẽ nhận câu hỏi |
| **Chọn bộ đề** | Một trong các đề đã tạo của trợ giảng |
| **Chọn câu hỏi** | Nút 🔄 để **lấy ngẫu nhiên** một câu |
| **Cả lớp / tên sinh viên** | Nút 🔄 để **bốc ngẫu nhiên** một sinh viên |
| **Thời gian** | Thời gian trả lời của câu đang chọn |
| ⚙️ **Cấu hình ngưỡng** | Mở bảng cấu hình thời gian và ngưỡng điểm (xem 5.3) |
| 🔊 | Bật/tắt âm thanh báo hiệu |

![Bảng điều khiển thẻ Gọi trả lời](/img/GV_img/GV_goitraloi_panel.png)

<p style={{ textAlign: 'center' }}>
  <em>Bảng điều khiển thẻ Gọi trả lời, có bật Tự động chuyển câu.</em>
</p>

**Tự động chuyển câu**: tick để hệ thống tự chạy liên tiếp nhiều câu, chọn **Số câu** và **Thứ tự** (*Ngẫu nhiên* hoặc *Tuần tự*). Sau mỗi câu, hệ thống hiện đáp án đúng rồi tự đếm ngược sang câu tiếp theo.

**Kết quả**: dưới câu hỏi là bảng **Kết quả lượt gọi trả lời** (*Sinh viên · Câu trả lời · Kết quả · Điểm*; sinh viên không trả lời hiện **Không trả lời**). Thẻ **Thống kê trả lời** tổng hợp toàn phiên.

### 5.3. Cấu hình thời gian và ngưỡng điểm

Bấm ⚙️ **Cấu hình ngưỡng**. Cấu hình lưu **theo lớp**.

**Thời gian trả lời tối đa (giây)**, riêng cho từng dạng:

| Dạng | Áp dụng cho |
|---|---|
| **Trắc nghiệm** | Cả câu hỏi slide **và** bài tập AI |
| **Đúng / Sai** | Chỉ bài tập AI |
| **Điền khuyết** | Chỉ bài tập AI |

Bỏ trống ô Đúng/Sai hoặc Điền khuyết thì dùng chung thời gian của Trắc nghiệm.

**Ngưỡng điểm thưởng**: trả lời càng nhanh, điểm càng cao. Mỗi dòng là một cặp **Trả lời sau (giây) → Điểm đạt được**, ví dụ 5 giây → 10 điểm, 10 giây → 8 điểm, 20 giây → 6 điểm.

Quy tắc: tối đa **10 ngưỡng**; thời gian **tăng dần**; điểm **giảm dần**; điểm trong khoảng **1 – 10**.

![Hộp thoại Cấu hình ngưỡng điểm](/img/GV_img/GV_cauhinh_nguongdiem.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Cấu hình ngưỡng điểm.</em>
</p>

### 5.4. Chế độ nghe (audio)

Dùng để luyện nghe: khi bật, sinh viên chỉ thấy *"Nghe audio để trả lời"*, lựa chọn chỉ hiện ra sau khi giảng viên phát xong audio.

1. Trong khối **Chế độ hiển thị**, chọn **Giọng đọc**, bấm **Nghe thử**.
2. Bấm **Tạo audio (câu này)** hoặc **Tạo audio (cả đề)**. Câu đã có audio hiện dấu ✓ xanh.
3. Bật công tắc **Nghe câu hỏi** (ẩn đề) và/hoặc **Nghe đáp án trả lời** (ẩn lựa chọn).

Chưa tạo audio thì không bật được công tắc. Hết giờ, hệ thống tự đọc đáp án đúng. Có nút **Xóa audio câu này** để tạo lại.

![Khối Chế độ hiển thị và các nút tạo audio](/img/GV_img/GV_cauhinh_audio.png)

<p style={{ textAlign: 'center' }}>
  <em>Khối Chế độ hiển thị và các nút tạo audio.</em>
</p>

### 5.5. Việc cần dặn sinh viên

Trước buổi học đầu tiên có dùng tính năng này, dặn sinh viên:

1. Đăng nhập hệ thống trên điện thoại hoặc laptop.
2. Vào menu **Trả lời câu hỏi** ở thanh bên trái.
3. Giữ nguyên màn hình đó. Khi giảng viên bấm Giao bài, câu hỏi sẽ tự hiện ra.

---

## 6. Dự án nhóm

Dùng cho học phần có đồ án/dự án làm theo nhóm: chia nhóm, giao đề tài, chấm nhiều đầu điểm, đưa điểm dự án vào bảng điểm và gửi danh sách đề tài cho Phòng khảo thí.

**Đường đi:** menu **Lớp học phần** → chọn lớp → mục **Dự án nhóm**.

![Mục Dự án nhóm khi chưa có nhóm](/img/GV_img/v2_duannhom.png)

<p style={{ textAlign: 'center' }}>
  <em>Mục Dự án nhóm khi lớp chưa có nhóm nào.</em>
</p>

### 6.1. Khái niệm cần nắm

| Khái niệm | Nghĩa |
|---|---|
| **Nhóm** | Một nhóm sinh viên trong lớp, có mã nhóm, đề tài và trưởng nhóm |
| **Đề tài dự án lớn** | Đề tài chung của cả nhóm (tên + link repo/folder/README) |
| **Đầu điểm (dự án con)** | Một hạng mục chấm điểm, **dùng chung cho toàn lớp**: thêm 1 đầu điểm là tất cả các nhóm đều có thêm |
| **Loại điểm** | Đầu điểm đó được tính vào *Điểm bài tập* hay *Điểm giữa kỳ* |

:::caution QUAN TRỌNG
Xóa đầu điểm cuối sẽ mất nội dung và điểm đã chấm ở vị trí đó của **tất cả các nhóm**.
:::

### 6.2. Tạo nhóm và xếp thành viên

1. Bấm **Tạo nhóm**, nhập **mã nhóm** (bắt buộc).
2. Mở nhóm → **Quản lý thành viên**: cột trái là **Sinh viên trong lớp**, cột phải là **Thành viên trong nhóm**. Tìm theo tên hoặc email rồi thêm vào.
3. Chọn một thành viên và bấm **Đặt làm trưởng nhóm**.
4. Nhập **Tên đề tài** và **Link đề tài (repo/folder/README)**.

Có thể **Đổi mã nhóm** và xóa nhóm bất cứ lúc nào (có hỏi xác nhận).

![Thẻ Dự án nhóm với một nhóm đang mở rộng](/img/GV_img/GV_nhomduan_danhsach.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách nhóm với một nhóm đang mở rộng.</em>
</p>

### 6.3. Tạo đầu điểm (dự án con)

Trong khối **Đầu điểm (dự án con)**:

- **Thêm đầu điểm**: thêm một vị trí chấm mới cho tất cả các nhóm.
- **Xóa đầu điểm cuối**: xóa vị trí cuối cùng (có cảnh báo mất dữ liệu).
- Mỗi đầu điểm có **Tên dự án con** và **Link dự án con**. Để trống tên thì hiển thị *Đầu điểm số X*.

Với mỗi đầu điểm, chọn **"Đầu điểm này được tính vào loại điểm nào?"**:

| Lựa chọn | Kết quả |
|---|---|
| **Điểm bài tập** | Hiện ở cấu hình *Điểm TB các bài tập* |
| **Điểm giữa kỳ** | Hiện ở cấu hình *Điểm giữa kỳ* |
| **Chưa chọn** | Không hiện ở cấu hình nào; điểm vẫn lưu nhưng không vào bảng điểm |

### 6.4. Chấm điểm

Bấm **Chấm điểm** trên nhóm. Hộp thoại mở theo **từng đầu điểm**, phần **ĐIỂM TỪNG THÀNH VIÊN** có một ô điểm cho mỗi người (trưởng nhóm có dấu ⭐).

- Điểm hợp lệ từ **0 đến 10**. Để trống = chưa có điểm (khác 0 điểm).
- Dùng phím **mũi tên lên/xuống** hoặc **Enter** để nhảy giữa các ô.
- Bấm **Lưu**.

![Hộp thoại Chấm điểm nhóm dự án](/img/GV_img/GV_cham_diem_nhom.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Chấm điểm nhóm dự án.</em>
</p>

### 6.5. Bảng điểm tổng

Chuyển từ **Danh sách nhóm** sang **Bảng điểm tổng** để xem toàn lớp dạng bảng:

- Mỗi đầu điểm là một cột **Điểm thứ n**, có thêm cột **Cộng** và **Trừ** (số nguyên 0 – 99).
- Bấm **Lưu điểm**; hệ thống cảnh báo **"Có thay đổi chưa lưu"** nếu quên.
- **Xuất Excel** để tải bảng điểm dự án.

![Bảng điểm tổng của các nhóm dự án](/img/GV_img/GV_bangdiem_tong_duan.png)

<p style={{ textAlign: 'center' }}>
  <em>Bảng điểm tổng của các nhóm dự án.</em>
</p>

### 6.6. Chốt dữ liệu

Sinh viên tự nhập được tên đề tài và link. Khi đã chốt nội dung, giảng viên khóa lại:

1. Mở **Chốt dữ liệu**.
2. **Chọn nhóm** (có *Chọn tất cả* / *Bỏ chọn tất cả*).
3. **Chọn nội dung cần chốt**: **Đề tài dự án lớn** và/hoặc từng đầu điểm.
4. Xác nhận.

Sau khi chốt, **sinh viên không sửa được, giảng viên vẫn sửa được**. Nhóm đang khóa có nhãn **Đã chốt**, chưa khóa có nhãn **Đang mở**.

### 6.7. Gửi danh sách đề tài cho Phòng khảo thí

Bấm **Xuất / Gửi khảo thí DS đề tài**. Hộp thoại **Danh sách đề tài bài tập lớn** tạo file Excel theo mẫu của Phòng khảo thí: STT, đề tài, họ tên, mã sinh viên và chỗ ký.

1. Ô **Giảng viên hướng dẫn**: để trống thì dùng tên giảng viên của lớp.
2. Kiểm tra cảnh báo: sinh viên **chưa có nhóm** sẽ **không có trong danh sách**. Xếp nhóm cho các em trước khi gửi.
3. Chọn:
   - **Xuất Excel**: tải file về máy.
   - **Gửi khảo thí**: gửi bản hiện tại cho Phòng khảo thí (có hỏi xác nhận).

Sau khi gửi, hộp thoại hiện nhãn *"Đã gửi khảo thí lần n lúc ... bởi ..."*. Nếu sửa đề tài sau đó, bấm **Gửi lại khảo thí**. Phòng khảo thí nhận đúng bản tại thời điểm gửi.

### 6.8. Đưa điểm dự án vào bảng điểm

Sau khi chấm, mở **Điểm số** → chọn lớp → bấm ⚙ trên cột **Điểm TB các bài tập** hoặc **Điểm giữa kỳ**, tick các cột dự án muốn tính. Xem mục 7.

:::caution
Sinh viên **chưa được xếp vào nhóm nào** bị tính **0 điểm** ở mọi cột dự án. Hệ thống cảnh báo số sinh viên chưa xếp nhóm khi cấu hình.
:::

---

## 7. Điểm số

**Đường đi:** menu **Điểm số**, hoặc mục **Điểm** trong một lớp học phần.

### 7.1. Chọn lớp

Chọn **Học phần** và **Lớp** (bắt buộc). Có thể lọc thêm theo **Năm học**, **Học kỳ**, **Khóa** và tìm theo **Họ tên / Email**.

Phía trên bảng là lịch sử đẩy điểm: **Thời gian**, **Người đẩy**, **Người sửa gần nhất**, **Thời gian sửa**. Các nút:

| Nút | Tác dụng |
|---|---|
| **Tải lại** | Tải lại dữ liệu mới nhất của bảng điểm |
| **Tải xuống** | Xuất bảng ra Excel |
| **Đẩy điểm lên IU** | Gửi điểm sang hệ thống quản lý đào tạo (xem 7.5) |
| **Cột điểm** | Chọn hiện/ẩn cột **Điểm chuyên cần** và cột **Blended** |
| **Chỉnh sửa** | Bật chế độ sửa tay điểm trong bảng |

![Màn hình Điểm số của một lớp](/img/GV_img/v2_diemso.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình Điểm số của một lớp (thông tin sinh viên đã được làm mờ).</em>
</p>

### 7.2. Các cột trong bảng điểm

Dưới tên mỗi cột là **trọng số** lấy theo công thức điểm của học phần trên IU (ví dụ 5%, 20%).

| Cột | Nguồn |
|---|---|
| **Mã sinh viên, Họ đệm, Tên** | Thông tin sinh viên |
| **Điểm chuyên cần** | Trung bình TGLH và TGHĐHT (xem 7.3) |
| **Điểm tự học** | Hệ thống tự tính từ tiến độ xem slide và deadline |
| **Điểm TB các bài tập** | Trung bình các cột đã chọn trong cấu hình |
| **Điểm giữa kỳ** | Tính theo cấu hình điểm giữa kỳ |
| **Blended** *(nếu bật)* | **Đạt** khi sinh viên hoàn thành 100% bài giảng Blended, ngược lại **Không đạt** |

**Công thức điểm tự học**: tính theo tiến độ xem slide so với deadline, có hệ số giảm điểm khi hoàn thành muộn.

![Công thức tính điểm tự học](/img/GV_img/image.png)

### 7.3. Cấu hình từng cột điểm

Mỗi cột có **icon ⚙** cạnh tên cột. Bấm vào để mở cấu hình cột đó.

| Icon ⚙ ở cột | Dùng để |
|---|---|
| **Điểm chuyên cần** | Chọn trợ giảng tính Điểm trợ giảng, thêm cột điểm thủ công |
| **Điểm tự học** | Chọn bài giảng AI nào được tính vào điểm tự học (ít nhất 1 bài) |
| **Điểm TB các bài tập** | Chọn các cột tạo nên điểm trung bình |
| **Điểm giữa kỳ** | Chọn cột và trọng số cho điểm giữa kỳ |

Giảng viên giám sát mở các hộp thoại này ở **chế độ chỉ xem**.

#### A. Điểm chuyên cần

**Điểm chuyên cần = (TGLH + TGHĐHT) / 2**, trọng số 50/50 cố định.

| Thành phần | Cách tính |
|---|---|
| **TGLH** (tham gia lớp học) | Điểm danh lấy từ IU: (tổng tiết − số tiết vắng) / tổng tiết × 10 |
| **TGHĐHT** (tham gia hoạt động học tập) | Gộp **Điểm trợ giảng** và các **cột điểm thủ công** |

**Điểm trợ giảng** = số trợ giảng sinh viên đã tham gia / số trợ giảng sinh viên được gọi × 10:

- **Tham gia**: được gọi trả lời (Bài tập AI hoặc Bài giảng AI, xem mục 5) và trả lời ít nhất 1 lần, đúng hay sai đều tính.
- **Không tham gia**: được gọi nhưng không trả lời lần nào.
- **Không được gọi**: không tính vào cả tử và mẫu. Sinh viên không được gọi ở trợ giảng nào thì Điểm trợ giảng = 10.

**TGHĐHT** = (Điểm trợ giảng × A + tổng các ô thủ công có điểm) / (A + m), trong đó A là số trợ giảng được tick, m là số ô thủ công sinh viên có điểm (ô trống không tính). Không tick trợ giảng và không có ô thủ công nào thì Điểm chuyên cần = 100% TGLH.

Trong hộp thoại **Cấu hình tính điểm chuyên cần**:

1. Tick ô **Tính CC** dưới tên các trợ giảng muốn tính.
2. Bấm **Thêm cột điểm thủ công** nếu cần (ví dụ điểm phát biểu), nhập điểm 0–10 cho từng sinh viên.
3. Các cột Điểm trợ giảng, TGHĐHT, TGLH và Điểm CC hiện ngay để đối chiếu. Bấm **Lưu**.

![Hộp thoại Cấu hình tính điểm chuyên cần](/img/GV_img/v2_cauhinh_chuyencan.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Cấu hình tính điểm chuyên cần (thông tin sinh viên đã được làm mờ).</em>
</p>

#### B. Điểm TB các bài tập

Hộp thoại **Cấu hình cột điểm** liệt kê các nguồn điểm: bài tập AI của từng trợ giảng, bài tập thủ công, cột **Dự án nhóm** đã gán loại *Điểm bài tập*, và **cột nhập tay** (bấm **Thêm cột thủ công**). Tick những cột muốn tính trung bình (dấu **✓ TB**).

Tối đa **15 cột**, ít nhất **1 cột**.

![Hộp thoại Cấu hình cột điểm](/img/GV_img/GV_cauhinh_cotdiem.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Cấu hình cột điểm.</em>
</p>

#### C. Điểm giữa kỳ

Cùng hộp thoại như trên, nhưng mỗi cột có thêm ô **trọng số %**.

1. Tick các cột nguồn và nhập trọng số.
2. Bấm **Tính & Lưu điểm giữa kỳ**. Hệ thống **ghi đè** cột *Điểm giữa kỳ*, kể cả điểm đã sửa tay.

:::caution
- Tổng trọng số chưa đủ 100% vẫn lưu được nhưng sẽ lỗi khi đẩy điểm lên IU.
- Điểm giữa kỳ **không lấy nguồn từ bài tập AI**, chỉ dùng cột thủ công và cột dự án loại *Điểm giữa kỳ*.
:::

### 7.4. Hai cảnh báo hay gặp với cột dự án

| Cảnh báo | Nghĩa và cách xử lý |
|---|---|
| **Sinh viên chưa được xếp vào nhóm dự án nào** | Những sinh viên này bị 0 điểm ở mọi cột dự án đang tick. Vào *Dự án nhóm* xếp nhóm. |
| **Đầu điểm số ... vẫn đang được tính vào điểm** | Đầu điểm đã đổi loại hoặc bị xóa bên Dự án nhóm. Gán lại loại điểm, hoặc bỏ tick cột đó. |

### 7.5. Đẩy điểm lên IU

Khi điểm đã chốt, bấm **Đẩy điểm lên IU**. Hệ thống kiểm tra trạng thái IU trước khi đẩy; nếu trọng số điểm giữa kỳ chưa đủ 100% hoặc thiếu dữ liệu, việc đẩy thất bại kèm lý do. Sau khi đẩy, lịch sử phía trên bảng được cập nhật.

:::caution
Đẩy điểm là thao tác chính thức sang hệ thống đào tạo. Hoàn tất các cấu hình ở mục 7.3 và kiểm tra lại bảng điểm trước khi bấm.
:::

---

## 8. Phản hồi

Menu **Phản hồi** có **4 mục con**:

| Mục con | Dùng để |
|---|---|
| **Phản hồi Chat AI** | Xem sinh viên chấm sao / báo lỗi câu trả lời của AI |
| **Phản hồi trợ giảng** | Xử lý báo lỗi nội dung và đơn xin nghỉ của sinh viên |
| **Thông báo cho sinh viên** | Gửi thông báo cho lớp hoặc một số sinh viên |
| **Báo lỗi câu hỏi** | Xử lý câu hỏi bị sinh viên báo sai |

![Menu Phản hồi của giảng viên](/img/GV_img/v2_menu_phanhoi.png)

<p style={{ textAlign: 'center' }}>
  <em>Menu Phản hồi với 4 mục con.</em>
</p>

### 8.1. Phản hồi trợ giảng

**Sinh viên gửi gì**: chọn **Lớp học phần → Trợ giảng → Vấn đề**, mô tả và có thể đính kèm tối đa 5 ảnh (tổng 5 MB). Các loại vấn đề:

| Loại | Dùng khi |
|---|---|
| **Bài giảng AI** | Nội dung slide sai, thiếu, khó hiểu |
| **Bài đọc AI** | Bài đọc sai hoặc không mở được |
| **Bài tập AI** | Câu hỏi sai, đáp án sai, chấm sai |
| **Tài liệu HT** | Tài liệu học tập có vấn đề |
| **Bài tập** | Bài tập thủ công có vấn đề |
| **Xin nghỉ** | Sinh viên xin nghỉ buổi học |
| **Khác** | Các trường hợp còn lại |

**Giảng viên xử lý**: bảng gồm *Sinh viên · Học phần · Lớp · Trợ giảng · Vấn đề · Trạng thái · Thao tác*, lọc theo học phần, trạng thái, lớp, trợ giảng, loại vấn đề. Nút **Tải Excel** để xuất danh sách.

| Thao tác | Tác dụng |
|---|---|
| **Đến học phần** | Nhảy thẳng vào trợ giảng bị báo lỗi |
| **Xem chi tiết** | Xem đầy đủ nội dung và ảnh |
| **Xử lý phản hồi** | Nhập phản hồi cho sinh viên, đính kèm ảnh (không bắt buộc), trạng thái chuyển **Đã xử lý** |
| **Hủy phản hồi** | Nhập lý do hủy, trạng thái chuyển **Bị hủy** |

Ba trạng thái: **Đang chờ xử lý** (vàng) · **Đã xử lý** (xanh) · **Bị hủy** (đỏ).

![Danh sách Phản hồi trợ giảng](/img/GV_img/GV_phanhoi_danhsach.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách Phản hồi trợ giảng.</em>
</p>

### 8.2. Phản hồi Chat AI

**Sinh viên đánh giá thế nào**: dưới mỗi câu trả lời của AI, sinh viên **chấm sao** hoặc **báo lỗi** bằng tối đa 3 lý do:

| Nhóm | Các lý do |
|---|---|
| **Hiểu & nội dung** | AI chưa hiểu câu hỏi · AI trả lời thiếu / chưa đủ ý · AI trả lời sai kiến thức |
| **Cách giải thích** | AI giải thích khó hiểu · AI quá dài · Cần thêm ví dụ · Cần hướng dẫn từng bước |
| **Cách dạy** | AI làm hộ quá nhiều · AI không giúp em tiến bộ |
| **Phạm vi kiến thức** | AI dùng kiến thức quá khó · AI ngoài chương trình học |
| **An toàn** | Nội dung không phù hợp |
| **Khác** | Bắt buộc mô tả thêm ít nhất 10 ký tự |

**Giảng viên xem và xử lý**: bảng *Người gửi · Học phần · Lớp · Trợ giảng · Loại chat · Slide · Lý do · Trạng thái*, lọc theo học phần, lớp, trợ giảng, loại chat (*Theo trang* / *Theo bài học*), trạng thái, người gửi và lý do. Bấm vào một dòng để xem lại **toàn bộ đoạn hội thoại**.

Bấm **Xử lý phản hồi**, điền **Đánh giá câu trả lời AI** (sao, bắt buộc), **Chú thích** và **Phản hồi đúng** (không bắt buộc). Nếu có Phản hồi đúng, sinh viên sẽ thấy câu trả lời giảng viên viết thay cho bản AI.

:::tip
Lọc theo trợ giảng kèm lý do *AI trả lời sai kiến thức* để biết trợ giảng nào cần bổ sung học liệu.
:::

![Phản hồi Chat AI và hội thoại của một phản hồi](/img/GV_img/GV_phanhoi_chatai.png)

<p style={{ textAlign: 'center' }}>
  <em>Phản hồi Chat AI và hội thoại của một phản hồi.</em>
</p>

### 8.3. Thông báo cho sinh viên

Gửi thông báo cho cả lớp hoặc một số sinh viên. Sinh viên trả lời riêng với giảng viên ngay dưới thông báo.

**Gửi thông báo:**

1. Bấm **Gửi thông báo** ở góc trên bên phải.
2. **Lớp học phần**: chọn một hoặc nhiều lớp (chỉ hiện các lớp bạn đang dạy). Mặc định gửi cả lớp; bấm vào tên lớp để bỏ chọn từng sinh viên.
3. Nhập **Tiêu đề** và **Nội dung**.
4. Bấm **Gửi thông báo**.

![Hộp thoại Gửi thông báo cho sinh viên](/img/GV_img/v2_gui_thongbao.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Gửi thông báo cho sinh viên.</em>
</p>

**Theo dõi**: danh sách thông báo có các cột *Thông báo · Lớp · Gửi lúc · Đã đọc (x/y) · Trả lời · Thao tác*. Lọc theo **Tất cả thông báo**, **Có trả lời mới**, **Có sinh viên chưa đọc**. Bấm biểu tượng mắt để xem chi tiết và trả lời sinh viên.

### 8.4. Báo lỗi câu hỏi

Câu hỏi bị sinh viên báo lỗi khi làm **Bài tập AI**, khi trả lời câu hỏi trên slide **Bài giảng AI**, hoặc trong **Tài liệu HT**. Mỗi nguồn là một thẻ riêng. Số câu chưa xử lý hiện ở nhãn đỏ cạnh tên menu.

Bảng gồm *Học phần · Trợ giảng · Đề · Câu hỏi · Lượt báo · Trạng thái · Thao tác*, lọc theo học phần, trợ giảng, trạng thái. Nút **Tải Excel** để xuất.

Trên từng dòng: xem chi tiết lý do sinh viên báo, mở câu hỏi để sửa, và đánh dấu đã xử lý. Trạng thái **Chưa xử lý (n)** có nhãn **Mới** khi có lượt báo mới.

![Báo lỗi câu hỏi](/img/GV_img/v2_baoloi_cauhoi.png)

<p style={{ textAlign: 'center' }}>
  <em>Báo lỗi câu hỏi, thẻ Bài tập AI (nội dung đã được làm mờ).</em>
</p>
