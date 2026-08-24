---
sidebar_position: 3
---
# Chức năng của Giảng viên

import GoalBox from '@site/src/components/GoalBox';
import Draft, {D} from '@site/src/components/Draft';

<GoalBox>
Hệ thống Trợ giảng AI được thiết kế để **hỗ trợ Giảng viên nâng cao hiệu quả giảng dạy mà không tăng thêm gánh nặng thao tác**, với các chức năng thiết thực như:
  - **Tổ chức dạy học linh hoạt, hiệu quả:**
    - Dễ dàng upload hoặc nhúng tài liệu bài giảng (Docx, PDF, Markdown)
    - Giao bài học trước để sinh viên tự học – thời gian trên lớp tập trung giải đáp, thảo luận, và luyện tập nâng cao
    - Dashboard tổng quan giúp nắm bắt tình hình lớp học trước buổi dạy
  - **Tạo hoạt động giảng dạy tương tác ngay tại lớp:**
    - Tạo nhanh bài kiểm tra hoặc hoạt động học tập thông qua Trợ giảng AI
    - Hỗ trợ tạo câu hỏi đa dạng, phù hợp trình độ và mục tiêu bài học
  - **Tái sử dụng và điều chỉnh học liệu linh hoạt:**
    - Lưu trữ và nhân bản bài giảng, học liệu, trợ giảng AI từ các học kỳ trước
    - Dễ dàng chỉnh sửa và áp dụng lại cho lớp học mới mà không cần soạn từ đầu
  - **Hợp tác và chia sẻ giữa giảng viên:**
    - Có không gian chia sẻ học liệu, bài giảng, và kinh nghiệm giảng dạy giữa các giảng viên cùng bộ môn hoặc liên ngành
</GoalBox>

:::info

Tài khoản Giảng viên được thiết kế để hỗ trợ giảng viên trong việc quản lý lớp học và trợ lý tương ứng mà họ phụ trách. Các tính năng bao gồm:

- **Quản lý Học phần**
- **Quản lý Lớp học**
- **Phân tích**

**Lưu ý**

Tài khoản giảng viên gồm có 2 nhóm phân quyền là <D>**Trưởng nhóm học phần**</D> và **Giáo viên giảng dạy**. Trong đó:
- <D>**Trưởng nhóm học phần**</D>: có quyền chỉnh sửa các học phần mình được phân quyền chỉnh sửa, được phép thêm, sửa, xóa các học phần và trợ giảng thuộc học phần đó.
- **Giáo viên giảng dạy**: giáo viên giảng dạy được thiết lập giờ học tập cho các bài giảng và các học phần mình được phân quyền, gồm có thiết lập deadline cho toàn bộ học phần và cho từng trợ giảng, với hai điều kiện bắt buộc là: giảng viên phải được phân quyền để thiết lập và thứ hai là lớp học mà giảng viên muốn thiết lập deadline phải tham gia vào học phần đó.

:::

## 1. Giới thiệu phần chung

Giảng viên truy cập vào hệ thống sẽ thấy danh sách các **`Học phần`** được phân công. Tại đây có thể tìm kiếm chương trình đào tạo, lọc theo học kỳ.

![Giao diện danh sách Học phần](/img/GV_img/GV_dshocphan.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện danh sách Học phần.</em>
</p>

Giảng viên có thể xem danh sách các **`Trợ giảng`** có trong học phần và tìm kiếm thông tin **`Trợ giảng`** theo tên.

![Giao diện quản trị danh sách Trợ giảng](/img/GV_img/GV_dstrogiang.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện quản trị danh sách Trợ giảng.</em>
</p>

Khi truy cập vào chi tiết một Học phần và chọn một Trợ giảng cụ thể, giao diện sẽ hiển thị 4 nút chức năng chính phục vụ cho việc dạy và học:

![Thẻ trợ giảng sau khi tạo thành công](/img/GV_img/kiemtrathongtin.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ trợ giảng với 4 nút chức năng: Bài giảng AI, Bài tập AI, Bài tập, Bài đọc thêm.</em>
</p>

1.  **Bài giảng AI:** Chứa slide bài giảng, nội dung tóm tắt và câu hỏi tương tác.
![Slide bài giảng AI](/img/GV_img/GV_slide.png)

<p style={{ textAlign: 'center' }}>
  <em>Slide bài giảng AI.</em>
</p>

![Câu hỏi cho từng slide](/img/GV_img/GV_cauhoislide.png)

<p style={{ textAlign: 'center' }}>
  <em>Câu hỏi cho từng slide.</em>
</p>

2.  **Bài tập AI:** Bộ đề do AI tự sinh từ học liệu, chấm điểm tự động.

3.  **Bài tập:** Bài tập thủ công do giảng viên tự ra đề, sinh viên nộp file, giảng viên chấm tay.

4.  **Bài đọc thêm:** Tài liệu dạng văn bản để sinh viên đọc thêm.

![Giao diện sau khi click chọn nút bài tập](/img/GV_img/GV_baitapmoi.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện sau khi click chọn nút bài tập (click chọn bắt đầu làm bài để kiểm tra bài tập vừa tạo).</em>
</p>

![Phần câu hỏi bài tập](/img/GV_img/GV_checkbaitap.png)

<p style={{ textAlign: 'center' }}>
  <em>Phần câu hỏi bài tập vừa tạo với số câu hỏi và ngôn ngữ đã được chọn từ trước.</em>
</p>

<Draft>

### 1.1. Bản đồ menu của Giảng viên

Sau khi đăng nhập, thanh menu bên trái có **5 mục**:

| Mục menu | Dùng để làm gì |
|---|---|
| **Học phần** | Vào học phần được phân công, quản lý trợ giảng, bài giảng, bài tập |
| **Điểm số** | Bảng điểm lớp học phần, cấu hình cột điểm, đẩy điểm lên IU |
| **Lớp học phần** | Danh sách lớp, thành viên và **Nhóm dự án** |
| **Phản hồi** | Gồm 2 mục con: *Phản hồi Chat AI* và *Phản hồi trợ giảng* |
| **Phân tích** | Biểu đồ tổng hợp theo khoa/ngành/CTĐT/lớp |

### 1.2. Các mục bên trong một Học phần

Khi mở một học phần, thanh bên trái đổi thành danh sách chức năng của riêng học phần đó:

- **Trợ giảng** — danh sách trợ giảng (bài giảng AI, bài đọc, bài tập)
- **Lớp học phần** — các lớp đang học học phần này
- **Giám sát** — bảng chi tiết tiến độ, điểm, trạng thái làm bài từng sinh viên
- **Phân tích** — biểu đồ tổng quan học phần
- **Phản hồi** — *Phản hồi Chat AI* và *Phản hồi trợ giảng*, lọc sẵn theo học phần
- **Học liệu gốc** — file tài liệu giảng viên tải lên
- **Học liệu AI** — nội dung do AI sinh ra từ học liệu gốc

:::note
Bốn nút *Bài giảng AI / Bài tập AI / Bài tập / Bài đọc thêm* nói ở trên nằm **bên trong từng trợ giảng**, còn danh sách này là menu của cả học phần.
:::

![Giao diện bên trong một Học phần với menu chức năng bên trái](/img/GV_img/GV_menu_hocphan.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện bên trong một Học phần với menu chức năng bên trái.</em>
</p>

### 1.3. Các thẻ bên trong một Lớp học phần

Mở **Lớp học phần** → chọn một lớp, sẽ có 4 thẻ:

| Thẻ | Nội dung |
|---|---|
| **Phân tích** | Biểu đồ của riêng lớp đó |
| **Thành viên** | Danh sách sinh viên trong lớp |
| **Điểm** | Bảng điểm của lớp |
| **Nhóm dự án** | Chia nhóm, giao đề tài, chấm điểm dự án |

</Draft>

---

## 2. <D>Trưởng nhóm học phần</D>

Phân hệ này dành cho việc xây dựng nội dung, cấu hình trợ giảng và chuẩn bị học liệu trước khi lớp học bắt đầu.

### 2.1. Tạo Trợ giảng
Để tạo một trợ giảng mới, giảng viên thực hiện cấu hình các thông tin chi tiết như sau:

#### A. Thiết lập thông tin
Bao gồm các thông tin cơ bản và nâng cao:
- **Tên trợ giảng** *(bắt buộc)*: Tên phản ánh mục tiêu sử dụng hoặc môn học.
- **Mô hình gốc**: Chọn mô hình AI nền tảng (Ví dụ: Grok).
- **Quyền truy cập**: Giới hạn cho sinh viên thuộc CTĐT hoặc Công khai.
- **Mô tả & Ngữ cảnh hệ thống**: Cấu hình để AI hiểu vai trò của mình (Ví dụ: "Bạn là trợ giảng môn Cấu trúc dữ liệu...").

#### B. Quy trình tạo và nạp dữ liệu
**Bước 1: Nhập tên trợ giảng**

**Bước 2: Lựa chọn học liệu**
Giảng viên tải lên file tài liệu nguồn để AI học (hỗ trợ các định dạng: PDF, PPTX, DOCX...) hoặc chọn từ kho Học liệu có sẵn.

**Bước 3: Cấu hình bài kiểm tra (tự động)**
Tại bước này, giảng viên thiết lập để hệ thống tự sinh đề kiểm tra từ tài liệu:
- Số câu hỏi cho từng nhóm câu.
- Điểm số của mỗi câu hỏi.
- Ngôn ngữ sử dụng trong bài tập.
- Số đề muốn tạo.
> **Lưu ý:** Nếu chưa muốn tạo bài kiểm tra ngay, hãy bỏ dấu tick ở ô **“Tạo đề kiểm tra”**.

**Bước 4: Cấu hình phần sinh nội dung slide**
- Chọn tài liệu nguồn (từ học liệu đã chọn hoặc tải mới).
- Chọn ngôn ngữ để tạo slide.

**Bước 5: Hoàn tất**
Click nút **“Tạo mới”**. Hệ thống sẽ xử lý và tạo ra trợ giảng với đầy đủ slide và bài tập theo cấu hình.

![Giao diện tạo mới trợ giảng](/img/gif-new/taotrogiang.gif)

<p style={{ textAlign: 'center' }}>
  <em>Quy trình Tạo mới trợ giảng.</em>
</p>

### 2.2. Hướng dẫn tạo Bài đọc
Sau khi tạo trợ giảng xong, giảng viên vào tab **"Bài đọc"** để soạn thảo nội dung chuyên sâu.
- Hệ thống hỗ trợ định dạng **Markdown**: Giúp trình bày văn bản khoa học, chèn code, bảng biểu, liên kết,...
- Đây là nơi cung cấp kiến thức nền tảng bổ sung cho slide bài giảng.

![Giao diện thêm nội dung Bài đọc](/img/gif-new/suabaidoc.gif)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện Thêm nội dung Bài đọc.</em>
</p>
    **Giảng viên có thể sử dụng gemini và các đoạn prompt phù hợp để sinh các đoạn bài đọc** ([Gemini](https://gemini.google.com/)).
    #### Gợi ý Prompt mẫu để xây dựng Bài đọc hiệu quả

    Để giúp thầy cô tiết kiệm thời gian soạn thảo mà vẫn có nội dung chất lượng, dưới đây là một số mẫu Prompt (câu lệnh) gợi ý để yêu cầu AI viết bài đọc:

    **Mẫu 1: Mở rộng nội dung từ Slide bài giảng**  
    Dùng khi thầy cô muốn biến các gạch đầu dòng khô khan trên slide thành một bài văn hoàn chỉnh, dễ hiểu.

    Dựa trên các ý chính sau đây của bài học về [Tên chủ đề]:
    - [Ý chính 1 trên slide]
    - [Ý chính 2 trên slide]
    - [Ý chính 3 trên slide]

    Hãy viết một tài liệu đọc thêm chi tiết, giải thích rõ từng ý một. Sử dụng văn phong sư phạm, dễ hiểu. Hãy bổ sung thêm 1 ví dụ minh họa cụ thể cho mỗi ý để sinh viên dễ hình dung. Trình bày dưới dạng Markdown.

    ---

    **Mẫu 2: Giải thích chuyên sâu về một khái niệm khó**  
    Dùng khi trong bài có một khái niệm trừu tượng mà slide không thể diễn giải hết.

    Hãy đóng vai một giáo sư chuyên ngành [Tên chuyên ngành]. Hãy viết một bài đọc chuyên sâu giải thích về khái niệm [Tên khái niệm].  
    Bài viết cần đi từ định nghĩa cơ bản đến phân tích chuyên sâu, so sánh với các khái niệm tương đồng và nêu rõ ưu/nhược điểm.  
    Cuối bài hãy tóm tắt lại bằng một bảng so sánh để sinh viên dễ ôn tập.

    ---

    **Mẫu 3: Liên hệ thực tế và Case Study**  
    Dùng để tăng tính hấp dẫn, giúp sinh viên thấy được ứng dụng thực tế của bài học.

    Viết một bài đọc về ứng dụng của [Tên bài học/Công nghệ/Lý thuyết] trong thực tế hiện nay.  
    Hãy đưa ra 2–3 case study (tình huống nghiên cứu) cụ thể tại các doanh nghiệp hoặc dự án thực tế.  
    Phân tích xem họ đã áp dụng lý thuyết này như thế nào và kết quả đạt được ra sao.

    ---

    **Mẫu 4: Tổng hợp kiến thức và Câu hỏi tư duy**  
    Dùng cho bài đọc tổng kết chương.

    Hãy tổng hợp lại toàn bộ kiến thức quan trọng của chương [Tên chương].  
    Sau đó, hãy gợi ý 5 câu hỏi tư duy (không phải câu hỏi trắc nghiệm) để sinh viên tự suy ngẫm và trả lời nhằm hiểu sâu hơn về bài học.  
    Kèm theo gợi ý trả lời ngắn gọn cho từng câu hỏi.

    

### 2.3. Hướng dẫn chỉnh sửa Bài kiểm tra
Sau khi tạo xong, giảng viên vào tab **"Bài tập AI"** để kiểm tra và tinh chỉnh lại bộ đề.

#### A. Chỉnh sửa cấu hình
- Tạo, chỉnh sửa, xóa thông tin cấu hình: Tiêu đề, thời gian làm bài (phút), mô tả, hạn nộp.
- **Prompt tùy chỉnh nâng cao**: Giảng viên có thể viết lệnh chi tiết để AI sinh lại câu hỏi sát với nhu cầu hơn (Ví dụ: "Nội dung câu hỏi bằng tiếng Đức", "Tập trung vào kỹ năng phân tích").

![Giao diện Cấu hình nâng cao bài kiểm tra](/img/GV_img/GV_cauhinhkiemtranangcao.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện Cấu hình nâng cao bài kiểm tra.</em>
</p>

#### B. Kiểm tra câu hỏi và đáp án
Giảng viên cần click vào chi tiết bộ đề để rà soát nội dung của 3 dạng câu hỏi:

**1. Câu hỏi Trắc nghiệm**
- **Nội dung**: Chỉnh sửa câu hỏi và nội dung các phương án lựa chọn (A, B, C, D).
- **Đáp án đúng**: Chọn đáp án đúng bằng cách click vào nút ký tự tương ứng (A, B, C, D) màu xanh lá.
- **Điểm số**: Thiết lập điểm số cụ thể cho câu hỏi.

![Giao diện chỉnh sửa câu hỏi trắc nghiệm](/img/GV_img/GV_tracnghiem.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện chỉnh sửa câu hỏi Trắc nghiệm.</em>
</p>

**2. Câu hỏi Điền từ**
- **Nội dung**: Chỉnh sửa câu dẫn nhập hoặc đoạn văn bản chứa chỗ trống.
- **Đáp án đúng**: Nhập từ khóa chính xác mà sinh viên cần điền. Hệ thống sẽ so khớp chính xác câu trả lời của sinh viên với từ khóa này để chấm điểm.

![Giao diện chỉnh sửa câu hỏi điền từ](/img/GV_img/GV_dientu.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện chỉnh sửa câu hỏi Điền từ.</em>
</p>

**3. Câu hỏi Tự luận**
Đây là dạng câu hỏi được AI hỗ trợ chấm điểm dựa trên ý nghĩa và tiêu chí.
- **Đáp án mẫu**: Cung cấp câu trả lời chuẩn hoặc các ý chính cần có để AI làm cơ sở tham chiếu.
- **Tiêu chí chấm điểm (Quan trọng)**: Giảng viên định nghĩa các tiêu chí chấm điểm, mỗi tiêu chí một dòng kèm theo trọng số phần trăm (%).
> **Cơ chế tính điểm:** Tổng điểm thực tế của sinh viên bằng tổng trọng số của các tiêu chí đạt được nhân với điểm số của câu hỏi.
> *Ví dụ:* Câu hỏi có điểm số là **0.6**. Sinh viên trả lời đạt được tiêu chí *"Clarity of explanation (40%)"*. Số điểm sinh viên nhận được cho tiêu chí này là: `40% x 0.6 = 0.24 điểm`.

![Giao diện chỉnh sửa câu hỏi tự luận](/img/GV_img/GV_tuluan.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện chỉnh sửa câu hỏi Tự luận và cấu hình Tiêu chí chấm điểm.</em>
</p>

**4. Duyệt câu hỏi (Hoàn tất)**
Sau khi kiểm tra hoặc chỉnh sửa xong, giảng viên cần thực hiện thao tác duyệt:
- Click vào **nút màu vàng (biểu tượng chiếc khiên)** ở góc trên bên phải mỗi câu hỏi để đánh dấu là **Đã kiểm duyệt**.
- Chỉ những câu hỏi đã qua kiểm duyệt mới được lưu chính thức vào ngân hàng đề.
- Sử dụng nút màu đỏ (thùng rác) nếu muốn xóa bỏ câu hỏi đó.
![Giao diện Chỉnh sửa đề](/img/Admin_img/Ad_chinhsuade.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện Kiểm tra và chỉnh sửa chi tiết câu hỏi.</em>
</p>

![Ví dụ câu hỏi đã được kiểm duyệt](/img/GV_img/GV_cauhoikiemduyet.png)

<p style={{ textAlign: 'center' }}>
  <em>Ví dụ câu hỏi đã được kiểm duyệt.</em>
</p>

#### C. Kiểm tra chấm điểm
Hệ thống cho phép giảng viên can thiệp thủ công để xem xét và điều chỉnh lại điểm số của sinh viên trong trường hợp phát hiện AI chấm chưa chính xác hoặc cần chấm lại theo yêu cầu.

**Quy trình thực hiện:**

1.  **Truy cập danh sách bài làm**:
    - Tại giao diện thẻ trợ giảng, click chọn nút **"Bài tập AI"**.
    - Tìm đến mục **Lịch sử làm bài** (hoặc danh sách nộp bài) để xem kết quả của sinh viên.

2.  **Chọn lượt làm bài cần sửa**:
    - Tìm sinh viên cần kiểm tra.
    - Tại dòng hiển thị lượt làm bài tương ứng, click chọn nút **Chỉnh sửa** (nút chức năng nằm ở vị trí ngoài cùng bên phải).

3.  **Thực hiện sửa điểm**:
    - Giao diện sẽ hiển thị chi tiết bài làm của sinh viên kèm theo đáp án và điểm số AI đã chấm.
    - Giảng viên tìm đến câu hỏi có sai sót, nhập lại điểm số chính xác vào ô điểm.
    - Xác nhận lưu lại để cập nhật điểm số mới cho sinh viên.

![Giao diện sửa điểm sinh viên](/img/gif-new/suadiemsvien.gif)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện minh họa thao tác sửa điểm sinh viên.</em>
</p>

### 2.4. Hướng dẫn chỉnh sửa Bài giảng AI
Giảng viên vào nút **"Bài giảng AI"** để rà soát lại nội dung slide và các câu hỏi tương tác đi kèm.

- **Kiểm tra nội dung Slide**: Chỉnh sửa text, tiêu đề, hoặc tải lại hình ảnh/file slide mới nếu nội dung AI sinh chưa chính xác.
- **Kiểm tra câu hỏi (Check Questions)**:
    - Click vào nút **"Danh sách câu hỏi"** trên thanh công cụ.
    - Tại đây, giảng viên kiểm tra danh sách câu hỏi trắc nghiệm ngắn đi kèm mỗi slide.
- **Cấu hình điều kiện qua bài**:
    - Giảng viên có thể **đặt số câu hỏi bắt buộc phải trả lời đúng** để sinh viên được phép chuyển sang slide tiếp theo. Điều này giúp đảm bảo sinh viên thực sự nắm được nội dung trước khi học phần mới.

  ![Giao diện trang chỉnh sửa slide bài giảng AI](/img/GV_img/GV_chinhsuaslide.png)
      <p style={{ textAlign: 'center' }}>
        <em>Giao diện trang chỉnh sửa slide bài giảng AI.</em>
      </p>
  - Giảng viên có thể kiểm tra danh sách câu hỏi của slide bài giảng bằng cách click vào nút “Danh sách câu hỏi”.
  ![Danh sách câu hỏi của slide bài giảng](/img/GV_img/GV_listcauhoislide.png)
      <p style={{ textAlign: 'center' }}>
        <em>Danh sách câu hỏi của slide bài giảng.</em>
      </p>

  - Trong phần chỉnh sửa giảng viên có thể thay đổi số câu hỏi sinh viên cần trả lời để qua slide ở phần **Số câu hỏi cần trả lời để qua bài giảng**.
  ![Số câu hỏi sinh viên cần trả lời](/img/GV_img/GV_thaydoisocauhoi.png)
      <p style={{ textAlign: 'center' }}>
        <em>Thay đổi số câu hỏi sinh viên cần trả lời.</em>
      </p>

<Draft>

### 2.5. Cấu hình nâng cao cho Bài tập AI

#### A. Bốn dạng câu hỏi

Ngoài 3 dạng nói trên, hệ thống đã có thêm dạng **Đúng/Sai**:

| Dạng câu hỏi | AI chấm thế nào |
|---|---|
| **Trắc nghiệm** | So khớp đáp án đã chọn |
| **Điền từ** | AI so khớp ngữ nghĩa với đáp án mẫu, giảng viên có thể chấm lại tay |
| **Tự luận** | AI chấm theo tiêu chí và trọng số % giảng viên đặt |
| **Đúng/Sai** | So khớp lựa chọn Đúng hoặc Sai |

Khi tạo cấu hình đề, mỗi dạng khai báo riêng **Số câu hỏi** và **Tổng điểm**.

![Bảng tóm tắt cấu hình đề kiểm tra](/img/GV_img/GV_cauhinh_4dang.png)

<p style={{ textAlign: 'center' }}>
  <em>Bảng tóm tắt cấu hình đề kiểm tra.</em>
</p>

#### B. Chọn ngôn ngữ đề

Đề có thể sinh bằng 10 ngôn ngữ: Tiếng Việt, Anh, Trung, Nhật, Hàn, Pháp, Đức, Tây Ban Nha, Nga, Thái. Chọn ở ô **Ngôn ngữ** ngay dưới bảng cấu trúc đề.

#### C. Chống gian lận: Không cho dán (paste)

Trong cấu hình đề có tuỳ chọn **Không cho dán (paste)**:

- **Có** (mặc định): sinh viên **không** dán được nội dung vào ô trả lời của câu Tự luận và Điền từ — buộc phải tự gõ.
- **Không**: cho phép dán bình thường.

#### D. Bài đọc kèm đề

Cho phép gắn một **tệp bài đọc** vào đề. Khi sinh viên làm bài, màn hình chia đôi: bên trái là bài đọc, bên phải là câu hỏi.

**Cách làm:**
1. Trong cấu hình đề, bật mục **Bài đọc**.
2. Chọn tệp ở ô **`-- Chọn tệp bài đọc --`** (lấy từ học liệu đã tải lên của trợ giảng).
3. Lưu cấu hình.

:::tip
Nếu ô chọn tệp báo *"hãy chọn tệp bài đọc trước"* nghĩa là chưa có học liệu phù hợp — hãy tải học liệu lên cho trợ giảng trước.
:::

#### E. Prompt riêng cho từng việc

Giảng viên có thể viết prompt tuỳ chỉnh **tách riêng** cho:

- **Sinh nội dung slide bài giảng**
- **Sinh câu hỏi bài tập AI**

Nhờ vậy có thể yêu cầu văn phong slide khác với yêu cầu ra đề (ví dụ slide viết dễ hiểu, đề lại tập trung vận dụng cao).

#### F. Giới hạn số lượt làm bài

Mỗi sinh viên chỉ được làm **tối đa 3 lượt** cho một bài tập AI. Hệ thống hiển thị *"Số lần đã làm: x/3"* trên thẻ bài tập; hết lượt sẽ hiện **"Đã hết lượt làm bài"**.

### 2.6. Xuất và nhập đề

#### A. Tải đề ra file

Ở danh sách bộ đề, mỗi đề có menu **Tải xuống** với 3 lựa chọn:

| Lựa chọn | Kết quả |
|---|---|
| **Tải đề kiểm tra** | File `.docx` đề bài (không đáp án) — dùng để in, phát bản giấy |
| **Tải đáp án** | File `.docx` đề bài kèm đáp án và giải thích |
| **Tải file .md để sửa** | File Markdown đúng mẫu import — sửa xong import ngược lại hệ thống |

#### B. Import đề từ file

Dùng khi giảng viên đã có sẵn ngân hàng câu hỏi, không muốn để AI sinh.

1. Ở danh sách bộ đề, chọn **Import đề từ file**.
2. Kéo–thả hoặc bấm **chọn file**. Hỗ trợ `.md`, `.docx`, `.txt`.
3. Hệ thống phân tích và hiện bảng đếm: *Trắc nghiệm … / Điền từ … / Tự luận … / Đúng-Sai …*
4. Nếu số câu chưa khớp cấu hình đề, hệ thống báo **"Chưa đủ theo cấu hình đề"** và chưa cho import — hãy bổ sung câu hỏi hoặc sửa lại cấu hình.
5. Bấm **Import**.

![Hộp thoại Import đề từ file](/img/GV_img/GV_import_de.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Import đề từ file.</em>
</p>

#### C. Công cụ "Chuyển đề về mẫu import"

Nếu file câu hỏi của giảng viên **không đúng mẫu**, dùng công cụ này để nhờ AI chuyển giúp:

1. Mở **Chuyển đề về mẫu import**.
2. Dán câu hỏi thô vào ô **Nhập câu hỏi thô của bạn** (hoặc bấm **Tải file câu hỏi** để đọc từ `.doc`, `.docx`, `.md`, `.txt`).
3. Bấm **Lấy prompt** → bấm **Copy prompt**.
4. Dán prompt đó vào một công cụ AI bất kỳ, lấy kết quả trả về lưu thành file `.md`.
5. Quay lại bước Import ở trên.

### 2.7. Chấm lại câu Điền từ bằng tay

Câu **Điền từ** do AI chấm theo ngữ nghĩa nên đôi khi sai. Giảng viên vào chi tiết bài làm của sinh viên và **nhập lại điểm cho từng câu**, dùng như phương án dự phòng khi AI chấm sai.

Trong bảng kết quả chi tiết có riêng phần hiển thị các câu Điền từ để đối chiếu nhanh đáp án mẫu và câu trả lời của sinh viên.

</Draft>

<Draft>

### 2.8. Công cụ dùng khi đang giảng trên slide

Khác với phần chỉnh sửa ở trên, đây là các công cụ dùng **trong lúc đứng lớp**.

#### A. Chọn lớp trước khi giảng

Ở **góc trên bên phải** màn hình Bài giảng AI có ô **chọn lớp**. Đây là bước bắt buộc để các công cụ dưới đây hoạt động, vì mọi số liệu đều tính theo lớp.

:::caution
Chưa chọn lớp, các nút sẽ mờ đi và hiện nhắc *"Chọn lớp trước khi giảng bài"*.
:::

![Màn hình Bài giảng AI khi đang giảng](/img/GV_img/GV_thanhcongcu_slide.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình Bài giảng AI: ô chọn lớp ở trên, các nút thao tác ở thanh dưới.</em>
</p>

#### B. "Kiến thức mờ" — chỗ sinh viên chưa hiểu

Khi tự học, sinh viên bấm nút **Chưa hiểu** ở bất kỳ slide nào và mô tả phần chưa nắm được. Các mô tả đó gom lại thành **Kiến thức mờ** của slide.

Trên thanh công cụ slide, nút **Kiến thức mờ (n)** hiện số lượng đề nghị đang mở của slide hiện tại. Bấm vào để xem hộp thoại **Nội dung cần giải thích thêm**, liệt kê từng ghi chú kèm số slide và thời gian.

:::note
Danh sách này **ẩn danh tính** sinh viên — giảng viên chỉ thấy nội dung chưa hiểu, không thấy ai gửi. Mục đích là để sinh viên thoải mái nói ra chỗ mình chưa nắm.
:::

**Cách dùng gợi ý:** trước buổi học, lướt qua các slide có số Kiến thức mờ cao để biết cần giảng kỹ chỗ nào.

![Hộp thoại Nội dung cần giải thích thêm](/img/GV_img/GV_kienthucmo_dialog.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Nội dung cần giải thích thêm.</em>
</p>

#### C. Tỉ lệ trả lời đúng theo slide

Nút này hiện **tỉ lệ trả lời đúng của cả lớp** ở slide hiện tại. Bấm vào để xem bảng chi tiết: *Sinh viên · Đúng · Tổng · Tỉ lệ*.

Màu của nút thay đổi theo tỉ lệ, giúp lướt nhanh qua các slide để tìm chỗ lớp làm sai nhiều.

#### D. Xuất / nhập câu hỏi slide hàng loạt

Ngoài việc sửa từng câu, có thể xuất/nhập câu hỏi của nhiều slide cùng lúc qua hộp thoại **Quản lý câu hỏi slide**.

**Xuất:** tick các slide muốn xuất (có nút *Chọn tất cả* / *Bỏ chọn tất cả*), hệ thống tạo file Markdown theo mẫu `## Slide X: Tiêu đề`.

**Nhập:** chọn **Chế độ import**:

| Chế độ | Tác dụng |
|---|---|
| **Cập nhật** | Ghi đè câu hỏi hiện có của slide |
| **Thêm** | Thêm câu hỏi mới vào slide, giữ nguyên câu cũ |

Slide nào ghi trong file mà không tồn tại sẽ bị đánh dấu *(không tồn tại)* và bỏ qua.

#### E. Nhúng video vào slide

Có thể gắn link video vào slide. Trình phát tích hợp sẵn nút **Lùi 10s**, **Tới 10s**, **Phóng to**.

:::tip
Một số nguồn video chặn nhúng. Khi đó hệ thống hiện dòng **"Video không hiển thị?"** kèm link mở ở tab mới — sinh viên vẫn xem được.
:::

#### F. Chèn / xoá slide tại vị trí bất kỳ

Trong lúc soạn, có thể **chèn hoặc xoá slide ở giữa bài**, không phải chỉ thêm ở cuối. Hệ thống cũng đã chặn các cách "lách" qua slide bắt buộc — sinh viên phải trả lời đúng đủ số câu mới đi tiếp được.

</Draft>

---

## 3. Giáo viên giảng dạy

Phân hệ này dành cho việc vận hành lớp học, giao nhiệm vụ và quản lý tiến độ.

### 3.1. Thiết lập deadline cho Học phần
Thay vì thiết lập lẻ tẻ, giảng viên có thể áp dụng deadline đồng loạt cho tất cả các lớp thuộc học phần đó.
- Chọn học phần muốn thiết lập.
- Cài đặt thời gian bắt đầu và kết thúc.
- Áp dụng cho toàn bộ các lớp đang tham gia học phần này.

![Giao diện thiết lập deadline cho học phần](/img/gif-new/deadlinehp.gif)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện thiết lập deadline cho toàn bộ học phần.</em>
</p>

### 3.2. Thiết lập deadline cho Trợ giảng (Từng lớp)
Cho phép linh hoạt thời gian với từng đối tượng lớp học cụ thể:
- Chọn lớp học cụ thể.
- Thiết lập deadline cho từng trợ giảng (bài học) trong lớp đó.
- Có thể sử dụng tính năng **tự động lên lịch** để hệ thống tự chia thời gian cho các chương/bài tiếp theo mà không cần làm thủ công từng cái.

![Giao diện thiết lập deadline cho lớp học](/img/gif-new/deadlinetg.gif)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện thiết lập deadline chi tiết cho từng lớp.</em>
</p>

### 3.3. Giảng viên tạo bài tập thủ công
**1. Cấu hình và Tạo đề bài (Assignment Configuration)**

Cho phép giảng viên thiết lập các bài tập dạng tự luận hoặc nộp file đính kèm.

**Thông tin chung**
- Giảng viên nhập tiêu đề bài tập, thời gian làm bài (phút) và tổng điểm.

**Nội dung câu hỏi**
- Hệ thống hỗ trợ tạo nhiều câu hỏi trong một đề.
- Mỗi câu hỏi cho phép nhập nội dung văn bản và đính kèm file đề bài (PDF, hình ảnh) để sinh viên tham khảo.
- Thiết lập thang điểm riêng cho từng câu.

**Lưu trữ**
- Sau khi cấu hình xong, bài tập được lưu vào danh sách bài tập.
- Giảng viên có thể bật/tắt trạng thái hiển thị cho sinh viên.

![Giao diện tạo bài tập ](/img/GV_img/GV_taobaitap.jpg)

<p style={{ textAlign: 'center' }}>

  <em>Giao diện tạo bài tập.</em>

</p>

![Giao diện quản lý danh sách bài tập ](/img/GV_img/GV_dsachbaitap.jpg)

<p style={{ textAlign: 'center' }}>

  <em>Giao diện quản lý danh sách bài tập.</em>

</p>

**2. Quản lý danh sách bài nộp (Submission Management)**

**Hiển thị dạng bảng**
- Liệt kê danh sách sinh viên với các cột thông tin:
  - Tên sinh viên
  - Email
  - Lớp
  - Tên đề bài
  - Thời gian nộp

**Trạng thái bài làm**
- Hiển thị rõ ràng trạng thái bài làm (ví dụ: *Chờ chấm*) để giảng viên biết cần xử lý bài nào.

**Thao tác**
- Nút chức năng **Chấm bài** cho phép truy cập trực tiếp vào giao diện chấm điểm chi tiết của từng sinh viên.

![Giao diện quản lý danh sách bài nộp](/img/GV_img/GV_qlydanhsachlambai.jpg)

<p style={{ textAlign: 'center' }}>

  <em>Giao diện quản lý danh sách bài nộp.</em>

</p>

**3. Giao diện Chấm điểm & Phản hồi (Grading Interface & Feedback)**

**Bố cục màn hình (Split View Layout)**

**Panel Trái – Thông tin & Nhập liệu**
- Hiển thị nội dung câu hỏi và file đề bài gốc.
- Hiển thị câu trả lời của sinh viên và danh sách file sinh viên đã nộp.
- Khu vực nhập điểm (*Score Input*) và ô nhập nhận xét/góp ý (*Feedback*) cho từng câu hỏi.

**Panel Phải – File Previewer (Xem trước tài liệu)**
- Hiển thị nội dung file bài làm của sinh viên (PDF, hình ảnh).
- Khi giảng viên nhấp vào file đính kèm ở Panel Trái, nội dung sẽ lập tức hiển thị chi tiết tại Panel Phải.
- Giảng viên không cần tải file về máy, giúp việc đối chiếu và chấm điểm diễn ra liền mạch.

**Cập nhật kết quả**
- Hệ thống tự động tính tổng điểm dựa trên các điểm thành phần đã nhập.
- Nút **Lưu điểm** sẽ ghi nhận kết quả vào hệ thống và cập nhật trạng thái bài làm của sinh viên sang **Đã chấm**.

![Giao diện chấm điểm & nhận xét](/img/GV_img/GV_Chamdiem.jpg)

<p style={{ textAlign: 'center' }}>

  <em>Giao diện chấm điểm & nhận xét.</em>

</p>

<Draft>

**4. Giới hạn tệp sinh viên nộp**

- Định dạng cho phép: **JPG, PNG, PDF, XLSX**.
- Dung lượng: tối đa **5 MB cho mỗi câu hỏi**.

:::tip
Nếu môn học cần nộp bảng tính, hãy nói rõ trong đề là nộp `.xlsx` — hệ thống đã hỗ trợ sẵn định dạng này.
:::

**5. Yêu cầu sinh viên nộp lại**

Khi chấm mà thấy bài nộp sai yêu cầu hoặc file hỏng, giảng viên có thể trả bài về:

1. Mở màn hình chấm của sinh viên đó.
2. Bấm **Yêu cầu nộp lại**.
3. Trạng thái bài chuyển thành **Yêu cầu nộp lại**, sinh viên thấy thông báo *"Giáo viên yêu cầu nộp lại"* và được nộp lại.

**6. Các trạng thái bài nộp**

| Trạng thái | Ý nghĩa |
|---|---|
| **Đang làm** | Sinh viên đã mở bài, chưa nộp |
| **Chờ chấm** | Đã nộp, đang đợi giảng viên |
| **Đã chấm** | Đã có điểm |
| **Yêu cầu nộp lại** | Giảng viên trả bài, chờ sinh viên nộp lại |

Bảng danh sách bài nộp có thêm các cột **Lần nộp** và **Người chấm** để theo dõi khi bài được nộp nhiều lần.

**7. Sinh viên nộp muộn và rút bài**

- Quá hạn mà vẫn nộp, sinh viên phải xác nhận qua hộp thoại **Nộp bài muộn** ghi rõ đã muộn bao lâu và cảnh báo có thể bị trừ điểm.
- Sinh viên cũng có thể **rút bài sau khi hết hạn** để nộp lại bản khác.

Cột **Tình trạng nộp** trong màn hình chấm hiển thị **Đúng hạn** hoặc số thời gian nộp muộn, giúp giảng viên quyết định trừ điểm.

</Draft>

<Draft>

### 3.4. Tự động lên lịch deadline theo số ngày

Khi thiết lập deadline cho từng trợ giảng của một lớp, thay vì nhập tay từng bài, có thể để hệ thống chia đều:

1. Nhập **thời gian bắt đầu** của trợ giảng đầu tiên.
2. Nhập **Số ngày** ở ô *ngày/chương*.
3. Hệ thống tự tính deadline cho toàn bộ các chương còn lại theo khoảng cách đó.

Các nút **Sao chép thời gian bắt đầu** / **Sao chép thời gian kết thúc** cho phép chép nhanh mốc thời gian từ dòng này sang dòng khác.

:::caution
Hộp thoại deadline **không đóng** khi bấm ra ngoài. Nếu còn thay đổi chưa lưu và bấm nút ✕, hệ thống sẽ hỏi lại — chọn **Tiếp tục chỉnh sửa** để quay lại.
:::

![Hộp thoại thiết lập deadline cho lớp](/img/GV_img/GV_deadline_dialog.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại thiết lập deadline cho lớp.</em>
</p>

{/* 📸 CẦN CHỤP — GỘP 2 ẢNH + 1 VIDEO. Mở hộp thoại thiết lập deadline của một lớp, cuộn sao cho thấy cùng lúc: ô "Số ngày / ngày-chương", các nút Sao chép thời gian, và phần "Chọn học sinh & set deadline" có ít nhất 1 sinh viên mang nhãn "Đang có override". */}

### 3.5. Deadline riêng cho từng sinh viên

Dùng khi một vài sinh viên được gia hạn (ốm, đi thi đấu, học bù…) mà không muốn đổi deadline của cả lớp.

1. Trong hộp thoại thiết lập deadline của lớp, mở phần **Chọn học sinh & set deadline**.
2. Tick sinh viên cần gia hạn.
3. Nhập **Bắt đầu** và **Kết thúc** riêng cho sinh viên đó.
4. Lưu.

Sinh viên đang có deadline riêng sẽ hiện nhãn **Đang có override**. Mọi tính toán (điểm tự học, trạng thái nộp đúng hạn/muộn) của sinh viên đó dùng deadline riêng, các bạn khác vẫn theo deadline lớp.

### 3.6. Nhắc hạn nộp tự động

Hệ thống tự nhắc sinh viên khi gần đến hạn của **bài tập AI** và **bài tập thủ công**. Trên thẻ bài tập của sinh viên hiển thị **Sắp tới hạn nộp** hoặc **Đã quá hạn**. Giảng viên không phải bật gì thêm, chỉ cần đã thiết lập deadline.

</Draft>

## 4. Phân tích, Quản lý Lớp học và Học phần

Chức năng này cung cấp cho giảng viên cái nhìn toàn diện từ danh sách lớp học, báo cáo tổng quan về học phần cho đến chi tiết tiến độ học tập của từng sinh viên.

### 4.1. Quản lý Lớp học và Thành viên

Giảng viên có thể xem danh sách các **`Lớp học`** có trong hệ thống, tìm kiếm lớp theo tên và quản lý thành viên trong lớp.

![Giao diện danh sách Lớp](/img/GV_img/GV_lophoc.png)

<p style={{ textAlign: 'center' }}>

  <em>Giao diện danh sách Lớp học.</em>

</p>

- **Danh sách thành viên**: Xem thông tin chi tiết các sinh viên thuộc lớp học, bao gồm các thông tin định danh cần thiết.

![Giao diện quản trị danh sách sinh viên trong lớp học](/img/GV_img/GV_dsachlop.png)

<p style={{ textAlign: 'center' }}>

  <em>Giao diện quản trị danh sách sinh viên trong lớp học.</em>

</p>

### 4.2. Phân tích số liệu (Analytics)

Giao diện cung cấp các báo cáo trực quan dưới dạng biểu đồ, giúp giảng viên đánh giá hiệu quả giảng dạy và mức độ tiếp thu kiến thức của sinh viên theo Học phần hoặc theo từng Lớp.

![Giao diện Phân tích học phần](/img/GV_img/GV_phantichhocphan.png)

<p style={{ textAlign: 'center' }}>

  <em>Dashboard Phân tích học phần.</em>

</p>

#### A. Bộ lọc dữ liệu

Hệ thống hỗ trợ lọc dữ liệu đa chiều để xem báo cáo chính xác:

- **Mã phân tích**: Chọn mã phân tích cụ thể.

- **Phạm vi lọc**: Theo Nhóm sinh viên, Mã học phần, Lớp học cụ thể, hoặc theo từng Trợ giảng AI.

#### B. Các biểu đồ phân tích quan trọng

1.  **Phân bổ điểm số (Biểu đồ đường)**:

    - Thể hiện sự phân bố điểm của sinh viên trên thang điểm 1–10.

    - Giúp giảng viên nhận biết mức độ phân hóa trình độ trong lớp (lệch trái, lệch phải hay phân phối chuẩn).

2.  **Tiến độ học theo trợ giảng (Biểu đồ thanh ngang)**:

    - Thể hiện phần trăm hoàn thành nội dung của các trợ giảng trong học phần.

    - Màu đậm: Tỷ lệ hoàn thành; Màu xám: Phần chưa hoàn thành.

3.  **Tỷ lệ tham gia làm bài (Biểu đồ thanh)**:

    - So sánh tỷ lệ **Đã làm** (xanh lá) và **Chưa làm** (xám) bài tập/kiểm tra giữa các lớp.

4.  **Điểm trung bình (Biểu đồ cột)**:

    - So sánh điểm trung bình giữa các lớp trong cùng một học phần để đánh giá chênh lệch năng lực.

5.  **Phân tích chi tiết theo Lớp**:

    - Hiển thị số lượng sinh viên, số lượng người tương tác và điểm số trung bình chi tiết cho từng lớp học cụ thể.

![Giao diện Phân tích Lớp](/img/GV_img/GV_phantichlop.png)

<p style={{ textAlign: 'center' }}>

  <em>Giao diện Phân tích chi tiết theo Lớp.</em>

</p>

### 4.3. Giám sát chi tiết (Monitoring)

Khác với Phân tích (dạng biểu đồ tổng quan), giao diện **Giám sát** cung cấp dữ liệu chi tiết dạng danh sách (Table) về tiến độ, điểm số và trạng thái làm bài của từng sinh viên cụ thể.

![Giao diện Giám sát cho giảng viên](/img/GV_img/GV_giamsat.png)

![Giao diện Giám sát cho giảng viên](/img/GV_img/GV_giamsat2.png)

<p style={{ textAlign: 'center' }}>

  <em>Giao diện Giám sát tiến độ và điểm số.</em>

</p>

#### A. Công cụ lọc tìm kiếm

Giảng viên có thể tìm kiếm sinh viên hoặc nhóm sinh viên cụ thể thông qua: Tên, Email, Lớp, Trợ giảng, Học phần.

#### B. Giám sát kết quả bài tập

Hệ thống phân loại và hiển thị chi tiết:

1.  **Danh sách sinh viên đã làm bài**:

    - Hiển thị: Họ tên, Email, Lớp.

    - Kết quả: Điểm cao nhất, Tổng hợp điểm các lần làm.

    - Trạng thái: Đã hoàn thành hoặc Đang làm.

2.  **Danh sách sinh viên chưa làm bài**:

    - Giúp giảng viên nhanh chóng nhắc nhở các sinh viên chưa tham gia hoạt động.

3.  **Bảng tổng kết điểm môn học**:

    - Cung cấp cái nhìn toàn cảnh về điểm số của sinh viên qua tất cả các bài tập.

    - Cột **avg_score_overall**: Điểm trung bình tất cả các bài.

    - Các cột chi tiết: Điểm số của từng bài tập thành phần.

#### C. Giám sát quá trình Tự học

Tính năng này giúp giảng viên theo dõi nỗ lực tự học của sinh viên ngoài giờ lên lớp.

- Dữ liệu được tính toán dựa trên: Số slide đã xem, thời gian học thực tế so với deadline.

- Giảng viên có thể xem tiến độ này theo từng sinh viên hoặc trung bình của cả lớp.

    

![Giao diện Giám sát tự học](/img/GV_img/GV_giamsattuhoc.png)
<p style={{ textAlign: 'center' }}>

  <em>Giao diện Giám sát hoạt động tự học.</em>

</p>

**Bảng điểm**

Chức năng **Bảng điểm** cho phép giảng viên và trợ giảng theo dõi, quản lý kết quả học tập của sinh viên theo từng lớp học phần một cách trực quan và tập trung. Bảng hiển thị đầy đủ thông tin sinh viên cùng các thành phần điểm được hệ thống tự động tổng hợp và tính toán.

Trong đó, **Điểm tự học** là điểm chuyên cần của sinh viên, được hệ thống **tính dựa trên tiến độ xem slide bài giảng và thời hạn (deadline)** theo công thức đã được quy định.

**Điểm trung bình các bài tập** là điểm trung bình của toàn bộ các bài tập mà sinh viên đã thực hiện trong **phần Bài tập** của từng bài giảng thuộc học phần. Điểm số này được hệ thống tổng hợp tự động từ kết quả chấm điểm của các bài tập thành phần, giúp giảng viên nhanh chóng đánh giá mức độ nắm vững kiến thức và khả năng vận dụng của sinh viên.

Chức năng Bảng điểm hỗ trợ lọc dữ liệu theo lớp học phần, sinh viên và email, đồng thời cho phép xuất dữ liệu và chỉnh sửa khi cần thiết, góp phần tối ưu hóa công tác quản lý và đánh giá kết quả học tập.

<Draft>

:::info
Bảng điểm nay đã có thêm **Điểm giữa kỳ**, **Điểm cuối kỳ**, **Điểm tổng kết**, các **cột nhập tay**, **cột điểm Nhóm dự án** và chức năng **Đẩy điểm lên IU**. Xem đầy đủ ở **mục 7. Điểm số**.
:::

</Draft>

![Giao diện bảng điểm của sinh viên theo lớp](/img/GV_img/GV_diemso.png)

<p style={{ textAlign: 'center' }}>

  <em>Giao diện bảng điểm của sinh viên theo lớp.</em>

</p>

  **Công thức tính điểm tự học**

      Hệ thống tự động tính toán điểm tự học của sinh viên dựa trên tiến độ xem slide và thời hạn (deadline) đã được thiết lập. Công thức áp dụng hệ số giảm điểm đối với các nội dung hoàn thành muộn.

      ![Công thức tính điểm tự học](/img/GV_img/image.png)

---

<Draft>

## 5. Hỏi – đáp trực tiếp trên lớp

Cho phép giảng viên **gọi cả lớp trả lời câu hỏi ngay trong giờ học** trên điện thoại/máy tính của sinh viên, hệ thống chấm và thống kê tự động.

Có **2 nơi** khởi động hỏi đáp trên lớp:

| Nơi khởi động | Nguồn câu hỏi | Dùng khi |
|---|---|---|
| Nút **Hỏi trên lớp** trên thanh công cụ slide | Câu hỏi gắn theo từng slide | Đang trình chiếu bài giảng, muốn kiểm tra ngay slide vừa dạy |
| Thẻ **Gọi trả lời** trong Bài tập AI | Câu hỏi trong bộ đề của trợ giảng | Muốn dùng ngân hàng đề có sẵn, nhiều tính năng hơn (audio, tự động chuyển câu) |

Phía sinh viên, cả hai trường hợp đều vào cùng một chỗ: menu **Trả lời câu hỏi**.

### 5.1. Hỏi từ slide bài giảng

1. Mở **Bài giảng AI** của trợ giảng, chọn lớp ở ô góc trên bên phải, rồi chuyển đến slide muốn hỏi.
2. Bấm nút **Hỏi trên lớp** (viền xanh lá) ở thanh dưới cùng. Màn hình chuyển sang chế độ hỏi đáp toàn màn hình, tiêu đề ghi *Câu hỏi trắc nghiệm (Câu hỏi của Slide x/31)*.
3. Cột điều khiển bên trái:
   - **Ô chọn lớp** — lớp sẽ nhận câu hỏi.
   - **Ô chọn đối tượng** — mặc định là **Tất cả (n sinh viên)**; mở ra để chỉ định một sinh viên cụ thể, hoặc bấm nút 🔄 bên cạnh để **bốc ngẫu nhiên** một sinh viên.
   - **Thời gian** — thời gian trả lời của câu này, ví dụ *Thời gian: 10 giây*. Bấm ⚙ để mở **Cấu hình ngưỡng điểm**, bấm 🔊 để bật/tắt âm thanh.
   - **Tự động** — tick để hệ thống tự chuyển sang câu tiếp theo sau mỗi lượt.
   - Khối **CHẾ ĐỘ HIỂN THỊ** — cấu hình nghe audio, xem mục 5.4.
4. Bấm **Giao bài** (nút xanh lá ở góc dưới bên phải) để phát câu hỏi xuống máy sinh viên.
5. Trong lúc chờ, màn hình hiện số sinh viên đã trả lời kèm đồng hồ đếm ngược.
6. Hết lượt, kết quả từng sinh viên hiện ngay bên dưới câu hỏi. Bấm **Đổi câu hỏi** để chuyển câu khác, hoặc **Phản hồi** để báo lỗi câu hỏi.

![Bảng Hỏi đáp tương tác trên slide, đang trong một lượt gọi](/img/GV_img/GV_hoitrenlop_panel.png)

<p style={{ textAlign: 'center' }}>
  <em>Bảng Hỏi đáp tương tác trên slide, đang trong một lượt gọi.</em>
</p>

### 5.2. Gọi trả lời từ Bài tập AI

Mở **Bài tập** của trợ giảng. Với tài khoản giảng viên sẽ có 3 thẻ:

| Thẻ | Nội dung |
|---|---|
| **Bài tập AI** | Xem, sửa, duyệt đề như bình thường |
| **Gọi trả lời** | Hỏi trực tiếp trên lớp |
| **Thống kê trả lời** | Điểm và thời gian trả lời của từng sinh viên |

**Thiết lập một lượt gọi** — ở thẻ **Gọi trả lời**, cột trái là bảng điều khiển:

| Thiết lập | Ghi chú |
|---|---|
| **Chọn lớp** | Lớp học phần sẽ nhận câu hỏi |
| **Chọn bộ đề** | Một trong các bộ đề đã tạo của trợ giảng |
| **Chọn câu hỏi** | Có nút 🔄 bên cạnh để **lấy ngẫu nhiên** một câu |
| **Cả lớp / tên sinh viên** | Có nút 🔄 để **bốc ngẫu nhiên** một sinh viên |
| **Thời gian** | Thời gian trả lời của câu đang chọn |
| ⚙️ **Cấu hình ngưỡng** | Mở bảng cấu hình thời gian và ngưỡng điểm (xem 5.3) |
| 🔊 | Bật/tắt âm thanh báo hiệu |

![Bảng điều khiển thẻ Gọi trả lời, có bật Tự động chuyển câu](/img/GV_img/GV_goitraloi_panel.png)

<p style={{ textAlign: 'center' }}>
  <em>Bảng điều khiển thẻ Gọi trả lời, có bật Tự động chuyển câu.</em>
</p>

**Tự động chuyển câu** — tick ô này để hệ thống tự chạy liên tiếp nhiều câu:

- **Số câu**: số câu sẽ hỏi trong loạt.
- **Thứ tự**: **Ngẫu nhiên** hoặc **Tuần tự**.

Sau mỗi câu, hệ thống hiện đáp án đúng rồi tự đếm ngược sang câu tiếp theo.

**Kết quả và thống kê:**

- Ngay dưới câu hỏi là bảng **Kết quả lượt gọi trả lời**: *Sinh viên · Câu trả lời · Kết quả · Điểm*. Sinh viên không trả lời hiện **Không trả lời**.
- Thẻ **Thống kê trả lời** tổng hợp toàn phiên: *Sinh viên · Điểm · Thời gian*, cập nhật lại sau mỗi lượt hỏi.

### 5.3. Cấu hình thời gian và ngưỡng điểm

Bấm ⚙️ **Cấu hình ngưỡng**. Cấu hình lưu **theo lớp**.

**Thời gian trả lời tối đa (giây)** — đặt riêng cho từng dạng câu hỏi:

| Dạng | Áp dụng cho |
|---|---|
| **Trắc nghiệm** | Cả câu hỏi slide **và** bài tập AI |
| **Đúng / Sai** | Chỉ bài tập AI |
| **Điền khuyết** | Chỉ bài tập AI |

:::tip
Bỏ trống ô Đúng/Sai hoặc Điền khuyết thì hệ thống dùng chung thời gian của Trắc nghiệm.
:::

**Ngưỡng điểm thưởng** — trả lời càng nhanh, điểm càng cao. Mỗi dòng là một cặp **Trả lời sau (giây) → Điểm đạt được**. Ví dụ:

| Trả lời sau (giây) | Điểm đạt được |
|---|---|
| 5 | 10 |
| 10 | 8 |
| 20 | 6 |

**Quy tắc bắt buộc** — sai một trong các điều này sẽ không lưu được:

- Tối đa **10 ngưỡng**.
- Cột thời gian phải **tăng dần**.
- Cột điểm phải **giảm dần**.
- Điểm nằm trong khoảng **1 – 10**.

![Hộp thoại Cấu hình ngưỡng điểm](/img/GV_img/GV_cauhinh_nguongdiem.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Cấu hình ngưỡng điểm.</em>
</p>

### 5.4. Chế độ nghe (audio)

Dùng để luyện nghe hoặc để sinh viên không nhìn được chữ mà phải nghe hiểu. Khi bật, sinh viên chỉ thấy màn hình *"Nghe audio để trả lời"* — lựa chọn chỉ hiện ra sau khi giảng viên phát xong audio.

**Tạo audio** — trong cột cấu hình của câu hỏi, khối **Chế độ hiển thị**:

1. Chọn **Giọng đọc**, bấm **Nghe thử** để nghe câu mẫu.
2. Bấm **Tạo audio (câu này)** cho một câu, hoặc **Tạo audio (cả đề)** cho toàn bộ bộ đề.
3. Câu nào đã có audio sẽ hiện dấu ✓ xanh; chưa có sẽ hiện cảnh báo **"Chưa có audio"**.

**Hai công tắc:**

| Công tắc | Tác dụng |
|---|---|
| **Nghe câu hỏi** | Ẩn phần đề, sinh viên phải nghe |
| **Nghe đáp án trả lời** | Ẩn các lựa chọn, sinh viên phải nghe |

:::caution
Chưa tạo audio thì **không bật được** công tắc — hệ thống sẽ nhắc bấm *Tạo audio (câu này)*.
Câu Đúng/Sai và Điền khuyết không có audio riêng cho lựa chọn, nên bật công tắc nào cũng phát chung audio đề.
:::

Hết giờ, hệ thống tự đọc audio đáp án đúng lên loa của giảng viên. Có nút **Xóa audio câu này** nếu muốn tạo lại.

![Khối Chế độ hiển thị và các nút tạo audio](/img/GV_img/GV_cauhinh_audio.png)

<p style={{ textAlign: 'center' }}>
  <em>Khối Chế độ hiển thị và các nút tạo audio.</em>
</p>

### 5.5. Việc cần dặn sinh viên

Trước buổi học đầu tiên có dùng tính năng này, hãy dặn sinh viên:

1. Đăng nhập hệ thống trên điện thoại hoặc laptop.
2. Vào menu **Trả lời câu hỏi** ở thanh bên trái.
3. Giữ nguyên màn hình đó — khi giảng viên bấm Gọi, câu hỏi sẽ tự hiện ra.

</Draft>

---

<Draft>

## 6. Nhóm dự án

Dùng cho các học phần có đồ án/dự án làm theo nhóm: chia nhóm, giao đề tài, chấm nhiều đầu điểm, và đưa điểm dự án vào bảng điểm tổng kết.

**Đường đi:** Menu **Lớp học phần** → chọn lớp → thẻ **Nhóm dự án**.

### 6.1. Khái niệm cần nắm

| Khái niệm | Nghĩa |
|---|---|
| **Nhóm** | Một nhóm sinh viên trong lớp, có mã nhóm, đề tài và trưởng nhóm |
| **Đề tài dự án lớn** | Đề tài chung của cả nhóm (tên + link repo/folder/README) |
| **Đầu điểm (dự án con)** | Một hạng mục chấm điểm. Mỗi đầu điểm là **một vị trí dùng chung cho toàn lớp** — thêm 1 đầu điểm là tất cả các nhóm đều có thêm |
| **Loại điểm** | Đầu điểm đó sẽ được tính vào *Điểm bài tập* hay *Điểm giữa kỳ* |

:::caution QUAN TRỌNG
Đầu điểm là **dùng chung toàn lớp**, không phải riêng từng nhóm. Xoá đầu điểm cuối sẽ mất nội dung và điểm đã chấm ở vị trí đó của **tất cả các nhóm**.
:::

### 6.2. Tạo nhóm và xếp thành viên

1. Bấm **Tạo nhóm**, nhập **mã nhóm** (bắt buộc).
2. Mở nhóm → **Quản lý thành viên**: cột trái là **Sinh viên trong lớp**, cột phải là **Thành viên trong nhóm**. Tìm theo tên hoặc email rồi thêm vào.
3. Chọn một thành viên và bấm **Đặt làm trưởng nhóm**.
4. Nhập **Tên đề tài** và **Link đề tài (repo/folder/README)**.

Có thể **Đổi mã nhóm** và xoá nhóm bất cứ lúc nào (có hỏi xác nhận).

![Thẻ Nhóm dự án với một nhóm đang mở rộng](/img/GV_img/GV_nhomduan_danhsach.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ Nhóm dự án với một nhóm đang mở rộng.</em>
</p>

### 6.3. Tạo đầu điểm (dự án con)

Trong khối **Đầu điểm (dự án con)**:

- **Thêm đầu điểm**: thêm một vị trí chấm mới cho tất cả các nhóm.
- **Xoá đầu điểm cuối**: xoá vị trí cuối cùng (có cảnh báo mất dữ liệu).
- Mỗi đầu điểm nhập được **Tên dự án con** và **Link dự án con**. Để trống tên thì hệ thống hiển thị *Đầu điểm số X*.

Với mỗi đầu điểm, trả lời câu hỏi **"Đầu điểm này được tính vào loại điểm nào?"**:

| Lựa chọn | Kết quả |
|---|---|
| **Điểm bài tập** | Đầu điểm hiện ra ở cấu hình *Điểm TB các bài tập* |
| **Điểm giữa kỳ** | Đầu điểm hiện ra ở cấu hình *Điểm giữa kỳ* |
| **Chưa chọn** | Không hiện ở cấu hình cột điểm nào — điểm chấm vẫn lưu nhưng không vào bảng điểm |

:::caution
Đầu điểm để **Chưa chọn** thì chấm xong cũng không được tính vào điểm tổng kết. Nhớ gán loại điểm trước khi chốt điểm học phần.
:::

### 6.4. Chấm điểm

Bấm **Chấm điểm** trên nhóm cần chấm:

Hộp thoại mở ra theo **từng đầu điểm** (tiêu đề ghi *Đầu điểm số n · Chấm điểm · tên nhóm*), phần **ĐIỂM TỪNG THÀNH VIÊN** liệt kê đủ thành viên kèm email và một ô điểm cho mỗi người. Trưởng nhóm có dấu ⭐ bên cạnh tên.

- Nhập điểm cho từng thành viên, điểm hợp lệ nằm trong khoảng **0 – 10**.
- Góc phải tiêu đề hiện số ô đã nhập, ví dụ *5/5*.
- Bấm **Lưu** để ghi lại, **Hủy** để bỏ.

:::tip
Dùng phím **mũi tên lên/xuống** hoặc **Enter** để nhảy giữa các ô điểm, nhập nhanh hơn nhiều so với bấm chuột. Để trống ô = chưa có điểm (khác với 0 điểm).
:::

![Hộp thoại Chấm điểm nhóm dự án](/img/GV_img/GV_cham_diem_nhom.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Chấm điểm nhóm dự án.</em>
</p>

### 6.5. Bảng điểm tổng

Chuyển từ **Danh sách nhóm** sang **Bảng điểm tổng** để xem toàn lớp dưới dạng bảng:

- Mỗi đầu điểm là một cột **Điểm thứ n**.
- Có thêm cột **Cộng** và **Trừ** để thưởng/phạt (giá trị 0 – 99, phải là số nguyên).
- Bấm **Lưu điểm** để ghi lại; hệ thống hiện cảnh báo **"Có thay đổi chưa lưu"** nếu quên.
- Bấm **Xuất Excel** để tải bảng điểm dự án về máy.
- Ô nhập sai sẽ viền đỏ, phải sửa hết mới lưu được.

![Bảng điểm tổng của các nhóm dự án](/img/GV_img/GV_bangdiem_tong_duan.png)

<p style={{ textAlign: 'center' }}>
  <em>Bảng điểm tổng của các nhóm dự án.</em>
</p>

### 6.6. Chốt dữ liệu (khoá không cho sinh viên sửa)

Sinh viên tự nhập được tên đề tài và link. Khi đã chốt xong nội dung, giảng viên khoá lại:

1. Mở **Chốt dữ liệu**.
2. **Chọn nhóm** — có nút *Chọn tất cả* / *Bỏ chọn tất cả*.
3. **Chọn nội dung cần chốt** — **Đề tài dự án lớn** và/hoặc từng đầu điểm.
4. Xác nhận.

Sau khi chốt: **sinh viên không sửa được nữa, giảng viên vẫn sửa được**. Muốn mở lại thì làm y hệt và chọn mở khoá.

Ngoài ra, ở **Bảng điểm tổng** có thể **Khoá tất cả nhóm ở vị trí này** để chốt nhanh một cột. Nhóm đang khoá hiển thị nhãn **Đã chốt**, nhóm chưa khoá hiển thị **Đang mở**.

### 6.7. Đưa điểm dự án vào bảng điểm

Sau khi chấm xong, mở **Điểm số** → chọn lớp → **Cấu hình điểm** (hoặc *Cấu hình điểm giữa kỳ*) và tick các cột dự án muốn tính. Chi tiết xem mục 7.

:::caution
Sinh viên **chưa được xếp vào nhóm nào** sẽ bị tính **0 điểm** ở mọi cột dự án. Hệ thống có cảnh báo số lượng sinh viên chưa xếp nhóm khi cấu hình — hãy xếp nhóm hết trước khi tính điểm.
:::

</Draft>

---

<Draft>

## 7. Điểm số

**Đường đi:** Menu **Điểm số** ở thanh bên trái.

### 7.1. Chọn lớp để xem điểm

Lần lượt chọn: **Học phần** → **Năm học** → **Học kỳ** → **Đợt học** → **Khóa** → **Lớp**. Chỉ khi chọn đủ mới hiện bảng điểm. Có ô tìm kiếm sinh viên theo tên hoặc email.

### 7.2. Các cột trong bảng điểm

| Cột | Nguồn |
|---|---|
| **Mã sinh viên, Họ đệm, Tên, Lớp** | Thông tin sinh viên |
| **Điểm chuyên cần** | Giảng viên nhập tay |
| **Điểm tự học** | Hệ thống tự tính từ tiến độ xem slide và deadline |
| **Điểm TB các bài tập** | Trung bình các cột đã tick trong *Cấu hình điểm* |
| **Điểm giữa kỳ** | Tính theo *Cấu hình điểm giữa kỳ* |
| **Điểm cuối kỳ** | Lấy từ *Cấu hình điểm cuối kỳ* |
| **Điểm tổng kết** | Tổng hợp cuối cùng |

Bảng cho phép sửa tay trực tiếp và bấm **Tải xuống** để xuất file Excel.

![Màn hình Điểm số của một lớp học phần](/img/GV_img/GV_bangdiem_daydu.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình Điểm số của một lớp học phần.</em>
</p>

### 7.3. Bốn ô cấu hình điểm

Mỗi cột điểm có một **icon ⚙ ngay trên tiêu đề cột**. Bấm vào đó để mở cấu hình của cột tương ứng:

| Icon ⚙ ở cột | Dùng để |
|---|---|
| **Điểm tự học** | Chọn bài giảng AI nào được tính vào điểm tự học |
| **Điểm TB các bài tập** | Chọn các cột tạo nên *Điểm TB các bài tập* |
| **Điểm giữa kỳ** | Chọn cột và trọng số cho *Điểm giữa kỳ* |
| **Điểm cuối kỳ** | Chọn 1 cột làm *Điểm cuối kỳ* |

Ngoài ra, nút **Cột điểm** ở thanh trên là chức năng khác: chọn hiển thị hay ẩn bớt cột trong bảng, không phải cấu hình cách tính điểm.

:::note
Giảng viên chỉ được phân quyền xem sẽ thấy các nút này ở **chế độ chỉ xem** — nội dung hiện ra nhưng không sửa được.
:::

**A. Cấu hình bài giảng tính điểm tự học**

Học phần có nhiều bài giảng AI, nhưng không phải bài nào cũng nên tính điểm chuyên cần. Trong hộp thoại này, tick những bài giảng muốn đưa vào công thức; bảng bên dưới hiện ngay kết quả **Điểm tự học (Tự động)** của từng sinh viên để đối chiếu trước khi lưu. Phải chọn **ít nhất 1 bài giảng**.

**B. Cấu hình điểm (Điểm TB các bài tập)**

Hộp thoại **Cấu hình cột điểm** liệt kê tất cả nguồn điểm có thể dùng:

- Các bài tập AI của từng trợ giảng
- Các bài tập thủ công
- Các cột **Nhóm dự án** đã gán loại điểm là *Điểm bài tập*
- Các **cột nhập tay** do giảng viên tự thêm (bấm **Thêm cột thủ công**, đặt tên cột rồi nhập điểm trực tiếp)

Tick những cột muốn tính trung bình. Cột đã tick hiện dấu **✓ TB**.

:::caution Giới hạn
Tối đa **15 cột** được tính trung bình. Vượt quá, hệ thống báo *Đã đạt giới hạn 15 cột tính trung bình*. Phải tick **ít nhất 1 cột** mới lưu được.
:::

![Hộp thoại Cấu hình cột điểm](/img/GV_img/GV_cauhinh_cotdiem.png)

<p style={{ textAlign: 'center' }}>
  <em>Hộp thoại Cấu hình cột điểm.</em>
</p>

**C. Cấu hình điểm giữa kỳ**

Đây vẫn là hộp thoại **Cấu hình cột điểm** ở ảnh trên, chỉ khác là mỗi cột có thêm ô nhập **trọng số %** — vì điểm giữa kỳ cho phép đặt trọng số riêng cho từng cột thay vì lấy trung bình đều.

1. Tick các cột nguồn và nhập **trọng số %** cho mỗi cột.
2. Bấm **Tính & Lưu điểm giữa kỳ**.
3. Hệ thống tính một lần và **ghi đè** vào cột *Điểm giữa kỳ*, kể cả điểm đã sửa tay trước đó.

:::caution
Nếu tổng trọng số **chưa đủ 100%**, hệ thống vẫn lưu nhưng sẽ báo lỗi khi đẩy điểm lên IU.
Điểm giữa kỳ **không lấy nguồn từ bài tập AI** — chỉ dùng cột thủ công và cột dự án đã gán loại *Điểm giữa kỳ*.
:::

**D. Cấu hình điểm cuối kỳ**

Chỉ chọn **đúng 1 cột** làm nguồn (trọng số ngầm định 100%). Bấm **Chọn & Lưu điểm cuối kỳ**, hệ thống chép điểm cột đó sang cột *Điểm cuối kỳ*. Sau đó vẫn sửa tay được bình thường. Chọn cột khác sẽ tự bỏ chọn cột đang chọn.

### 7.4. Hai cảnh báo hay gặp với cột dự án

| Cảnh báo | Nghĩa và cách xử lý |
|---|---|
| **Sinh viên chưa được xếp vào nhóm dự án nào** | Những sinh viên này bị tính **0 điểm** ở mọi cột dự án đang tick. Vào thẻ *Nhóm dự án* của lớp xếp nhóm cho các em. |
| **Đầu điểm số … vẫn đang được tính vào điểm** | Đầu điểm đã bị đổi sang loại khác hoặc bị xoá ở module Nhóm dự án. Vào tab *Nhóm dự án* gán lại loại điểm, hoặc bỏ tick cột đó. |

### 7.5. Đẩy điểm lên IU

Khi điểm đã chốt, bấm **Đẩy điểm lên IU** để đồng bộ sang hệ thống quản lý đào tạo. Sau khi đẩy, phía trên bảng hiện lịch sử: **Thời gian** đẩy, **Người đẩy**, **Người sửa gần nhất** và **Thời gian sửa**.

:::caution
Hệ thống kiểm tra trạng thái IU trước khi đẩy. Nếu tổng trọng số điểm giữa kỳ chưa đủ 100% hoặc thiếu dữ liệu, việc đẩy sẽ thất bại kèm thông báo lý do.
:::

![Quy trình chốt điểm một lớp từ đầu tới cuối](/img/GV_img/GV_quy_trinh_diem.gif)

<p style={{ textAlign: 'center' }}>
  <em>Quy trình chốt điểm một lớp từ đầu tới cuối.</em>
</p>

{/* 🎥 CẦN QUAY — VIDEO DUY NHẤT CỦA TÀI LIỆU GIẢNG VIÊN. Quay trọn quy trình chốt điểm một lớp: Cấu hình bài giảng tính điểm tự học, Cấu hình điểm, Cấu hình điểm giữa kỳ, Cấu hình điểm cuối kỳ, Đẩy điểm lên IU. Xuất ra GIF, khoảng 45-60 giây. */}

</Draft>

---

<Draft>

## 8. Phản hồi

Có **hai loại phản hồi khác nhau**, đừng nhầm lẫn:

- **Phản hồi trợ giảng** — sinh viên báo lỗi nội dung (bài giảng sai, đề sai, file hỏng…).
- **Phản hồi Chat AI** — sinh viên đánh giá hoặc báo lỗi **một câu trả lời cụ thể** của AI trong khung chat.

Cả hai nằm trong menu **Phản hồi** ở thanh bên trái (mục có 2 mục con). Trong một học phần cũng có mục Phản hồi được lọc sẵn theo học phần đó.

### 8.1. Phản hồi trợ giảng

**Sinh viên gửi gì** — chọn **Lớp học phần → Trợ giảng → Loại vấn đề**, mô tả vấn đề và có thể đính kèm ảnh. Loại vấn đề gồm:

:::note
Màn hình này ở phía sinh viên có tiêu đề hiển thị là **"Phản hồi của sinh viên"** — cùng một chức năng với mục menu **Phản hồi trợ giảng** đang nói ở đây.
:::

| Loại | Dùng khi |
|---|---|
| **Bài giảng AI** | Nội dung slide sai, thiếu, khó hiểu |
| **Bài đọc AI** | Bài đọc sai hoặc không mở được |
| **Bài tập AI** | Câu hỏi sai, đáp án sai, chấm sai |
| **Bài tập** | Bài tập thủ công có vấn đề |
| **Khác** | Các trường hợp còn lại |

**Giảng viên xử lý** — bảng danh sách gồm: *Sinh viên · Học phần · Lớp · Trợ giảng · Vấn đề · Trạng thái · Thao tác*, lọc được theo học phần, lớp, trợ giảng, loại vấn đề và trạng thái.

Mỗi dòng có 4 thao tác:

| Thao tác | Tác dụng |
|---|---|
| **Đến học phần** | Nhảy thẳng vào trợ giảng bị báo lỗi để kiểm tra và sửa |
| **Xem chi tiết** | Xem đầy đủ nội dung và ảnh sinh viên gửi |
| **Xử lý phản hồi** | Nhập **Phản hồi cho sinh viên**, đính kèm ảnh (không bắt buộc) rồi lưu, trạng thái chuyển **Đã xử lý** |
| **Hủy phản hồi** | Nhập **lý do hủy**, trạng thái chuyển **Bị hủy** |

Ba trạng thái: **Đang chờ xử lý** (vàng) · **Đã xử lý** (xanh) · **Bị hủy** (đỏ).

:::tip
Nút **Đến học phần** là đường tắt tiết kiệm nhất: từ phản hồi nhảy thẳng vào đúng trợ giảng cần sửa, không phải tự tìm lại.
:::

![Danh sách Phản hồi trợ giảng](/img/GV_img/GV_phanhoi_danhsach.png)

<p style={{ textAlign: 'center' }}>
  <em>Danh sách Phản hồi trợ giảng.</em>
</p>

### 8.2. Phản hồi Chat AI

**Sinh viên đánh giá thế nào** — dưới mỗi câu trả lời của AI, sinh viên có thể **chấm sao**, hoặc **báo lỗi** bằng cách chọn **tối đa 3 lý do** trong 6 nhóm:

| Nhóm | Các lý do |
|---|---|
| **Hiểu & nội dung** | AI chưa hiểu câu hỏi · AI trả lời thiếu / chưa đủ ý · AI trả lời sai kiến thức |
| **Cách giải thích** | AI giải thích khó hiểu · AI quá dài · Cần thêm ví dụ · Cần hướng dẫn từng bước |
| **Cách dạy** | AI làm hộ quá nhiều · AI không giúp em tiến bộ |
| **Phạm vi kiến thức** | AI dùng kiến thức quá khó · AI ngoài chương trình học |
| **An toàn** | Nội dung không phù hợp |
| **Khác** | Khác — bắt buộc mô tả thêm ít nhất 10 ký tự |

**Giảng viên xem và xử lý** — bảng gồm: *Thời gian · Người gửi · Học phần · Lớp · Trợ giảng · Loại chat · Lý do · Trạng thái*. Lọc được theo học phần, lớp, trợ giảng, **loại chat**, tên hoặc email người gửi, và **lý do phản hồi** (chọn nhiều).

Cột **Loại chat** có 2 giá trị:

| Giá trị | Nghĩa |
|---|---|
| **Theo trang** | Sinh viên hỏi trong khung chat của một slide cụ thể |
| **Theo bài học** | Sinh viên hỏi về toàn bộ bài học |

Bấm vào một dòng để xem lại **toàn bộ đoạn hội thoại** dẫn đến câu trả lời bị báo lỗi.

**Xử lý một phản hồi** — bấm **Xử lý phản hồi**, điền:

| Trường | Bắt buộc | Ghi chú |
|---|---|---|
| **Đánh giá câu trả lời AI** (sao) | Bắt buộc | Đánh giá chất lượng câu trả lời gốc của AI |
| **Chú thích** | Không | Ghi chú cho người gửi, hiện khi di chuột vào nhãn *Đã xử lý* |
| **Phản hồi đúng** | Không | Viết lại câu trả lời đúng thay cho bản AI |

Nếu điền **Phản hồi đúng**, sinh viên sẽ thấy câu trả lời do giảng viên viết thay cho bản AI, và vẫn có thể bật xem lại bản gốc để đối chiếu.

:::tip
Đây là kênh hữu ích để phát hiện trợ giảng nào đang trả lời sai nhiều. Lọc theo trợ giảng kèm lý do *AI trả lời sai kiến thức* để biết cần bổ sung học liệu cho trợ giảng nào.
:::

![Phản hồi Chat AI và hội thoại của một phản hồi](/img/GV_img/GV_phanhoi_chatai.png)

<p style={{ textAlign: 'center' }}>
  <em>Phản hồi Chat AI và hội thoại của một phản hồi.</em>
</p>

</Draft>
