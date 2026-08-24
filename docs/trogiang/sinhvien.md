---
sidebar_position: 4
---

import GoalBox from '@site/src/components/GoalBox';
import Draft, {D} from '@site/src/components/Draft';

# Chức năng của Sinh viên

<GoalBox>
Hệ thống Trợ giảng AI được thiết kế nhằm **đồng hành và hỗ trợ sinh viên trong suốt quá trình học tập**, trước – trong – sau mỗi buổi học:
  - Tiếp cận nhanh chóng bài giảng theo nhiều cách (tóm lược, chi tiết, keyword) giúp sinh viên **nắm bắt nội dung linh hoạt và phù hợp với nhu cầu cá nhân**
  - **Làm bài kiểm tra thông minh** với hệ thống gồm trắc nghiệm, điền từ, tự luận – kèm theo **phân tích tự động điểm mạnh**, điểm yếu và gợi ý nội dung cần cải thiện
  - **Tương tác chủ động với Trợ giảng AI** qua chức năng hỏi – đáp về kiến thức bất kỳ lúc nào
  - Giúp sinh viên **rèn luyện thói quen tự học, nhận diện khoảng trống kiến thức**, từ đó nâng cao hiệu quả học tập mỗi ngày
</GoalBox>

:::info

Tài khoản sinh viên được thiết kế để hỗ trợ người học trong việc theo dõi tiến độ học tập và tham gia các lớp học. Các tính năng bao gồm:
- **Thống kê cá nhân.**
- **Quản lý Học phần:** `Kiến thức`, `Trợ giảng (Bài giảng, Kiểm tra)`
- <D>**Trả lời câu hỏi trên lớp.**</D>
- <D>**Xem điểm số.**</D>
- <D>**Nhóm dự án.**</D>
- <D>**Gửi phản hồi.**</D>

:::

<Draft>

## Bản đồ menu của Sinh viên

Thanh bên trái có **5 mục**:

| Mục | Dùng để làm gì |
|---|---|
| **Học phần** | Vào học phần đang học: bài giảng AI, bài đọc, bài tập |
| **Trả lời câu hỏi** | Vào đây khi giảng viên hỏi bài trực tiếp trên lớp (xem mục 4) |
| **Điểm số** | Xem điểm của mình theo từng lớp học phần (xem mục 6) |
| **Lớp học phần** | Xem lớp, danh sách bạn cùng lớp và **Nhóm dự án** (xem mục 5) |
| **Thống kê** | Thống kê học tập cá nhân |

**Cách đăng nhập:** hệ thống hỗ trợ 3 cách — tài khoản **Google**, tài khoản **Microsoft**, hoặc **email + mật khẩu** nội bộ.

**Mỗi trợ giảng (bài học)** có các nút:

| Nút | Nội dung |
|---|---|
| **Bài giảng AI** | Slide bài giảng, câu hỏi ôn tập và chat với AI |
| **Bài tập AI** | Bài kiểm tra do AI sinh, chấm tự động |
| **Bài đọc thêm** | Tài liệu đọc thêm |
| **Bài tập thủ công** | Bài tập giảng viên tự ra, nộp file, giảng viên chấm tay |

![Thẻ của một trợ giảng với các nút chức năng](/img/SV_img/SV_the_trogiang.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ của một trợ giảng với các nút chức năng.</em>
</p>

</Draft>

## 1. Thống kê cá nhân
Xem báo cáo kết quả học tập: Sinh viên có thể theo dõi tiến độ và lịch sử cuộc hội thoại của mình. <D>Ngoài ra, điểm số chi tiết của từng học phần đã xem được ở menu **Điểm số** (mục 6).</D>

![Thống kê cá nhân](/img/SV_img/SV_thongke.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện thống kê cá nhân.</em>
</p>

## 2. Quản lý Học phần
**Xem danh sách:** Xem các Học phần có trong hệ thống.

![Học phần sinh viên](/img/SV_img/SV_hocphan.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện danh sách Học phần.</em>
</p>

**Tìm kiếm thông tin:** Tìm kiếm thông tin chương trình đào tạo theo tên, bộ lọc theo Học kỳ hoặc theo Chương trình đào tạo.

![Tìm kiếm thông tin theo tên](/img/SV_img/SV_timkiemhocphan.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện tìm kiếm học phần theo tên.</em>
</p>

### a. Học liệu
Xem danh sách: Xem các Học liệu có trong hệ thống.

![Học liệu](/img/SV_img/SV_dshoclieu.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện quản trị danh sách Học liệu.</em>
</p>

### b. Trợ giảng
**Xem danh sách:** Xem các `Trợ giảng` có trong hệ thống.

![Danh sách trợ giảng](/img/SV_img/SV_dstrogiang.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện quản trị danh sách trợ giảng.</em>
</p>

#### Xem nội dung bài giảng

Học sinh có thể truy cập vào xem bài giảng hoặc làm bài kiểm tra bằng cách chọn nút Bài giảng AI trên mô hình trợ giảng.

![Nút Bài giảng AI](/img/SV_img/SV_nutbaigiangAI.png)

<p style={{ textAlign: 'center' }}>
  <em>Vị trí nút Bài giảng AI.</em>
</p>

![Bài giảng](/img/png/baiGiang.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện Bài giảng.</em>
</p>

#### Làm bài kiểm tra

Học sinh có thể bắt đầu kiểm tra bằng cách chọn nút **Kiểm tra** trên mô hình trợ giảng

![Nút Kiểm tra](/img/SV_img/SV_nutbaitap.png)

<p style={{ textAlign: 'center' }}>
  <em>Vị trí nút Kiểm tra.</em>
</p>

Các câu hỏi sẽ được tạo tự động bằng AI từ dữ liệu bài giảng, bao gồm 20 câu hỏi: `Trắc nghiệm`, `Điền chỗ trống` và `Tự luận`.

![Giao diện làm bài tập AI](/img/SV_img/SV_lambai_baitapAI.png)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện Các dạng câu hỏi kiểm tra.</em>
</p>

Sau khi Sinh viên hoàn thành hết các câu kiểm tra trợ lý AI sẽ chấm bài đưa ra `Điểm số`, `Tỷ lệ đúng`, `Thời gian`, `Nhận xét tổng quan`, `Kiến thức đã nắm được`, `Cần Cải Thiện`, `Gợi ý cải thiện`, Xem chi tiết đáp án từng câu và giải thích đáp án.

![Giao diện kiểm tra với AI](/img/gif/testWithAI.gif)

<p style={{ textAlign: 'center' }}>
  <em>Giao diện kiểm tra với AI.</em>
</p>

#### Bài giảng AI

- **Truy cập và học tập linh hoạt**: Hệ thống cho phép sinh viên đọc nội dung bài giảng, bao gồm văn bản, hình ảnh đính kèm, được tạo tự động bởi AI dựa trên dữ liệu học phần.
      ![Giao diện Nội dung Bài giảng AI](/img/SV_img/SV_baigiangAI.png)
      <p style={{ textAlign: 'center' }}>
        <em>Giao diện Nội dung Bài giảng AI.</em>
      </p>

- **Tương tác với nội dung**: Sinh viên chỉ có thể chuyển slide sau khi trả lời đúng câu hỏi ôn tập (hiểu bài).
      ![Giao diện Câu hỏi ôn tập Bài giảng AI](/img/SV_img/SV_cauhoislide.png)
      <p style={{ textAlign: 'center' }}>
        <em>Giao diện Câu hỏi ôn tập Bài giảng AI.</em>
      </p>

- **Hỏi đáp chủ động**: Sinh viên có thể đặt câu hỏi trực tiếp với Trợ giảng AI để làm rõ kiến thức, với giao diện hỗ trợ **lịch sử chat** để xem lại các đoạn hội thoại cũ.
      ![Giao diện Chat Bài giảng AI](/img/SV_img/SV_chatAI.png)
      <p style={{ textAlign: 'center' }}>
        <em>Giao diện Chat Bài giảng AI.</em>
      </p>

- **Sinh viên kiểm tra tiến độ bài học:** Sinh viên có thể kiểm tra tiến độ bài học tập của mình trong và sau quá trình học tập trên bài giảng AI.
     ![Nút kiểm tra tiến độ](/img/SV_img/SV_nuttiendo.png)
      <p style={{ textAlign: 'center' }}>
        <em>Sinh viên chọn nút để kiểm tra tiến độ học tập.</em>
      </p>

     ![Giao diện kiểm tra tiến độ học tập](/img/SV_img/SV_tiendo.png)
      <p style={{ textAlign: 'center' }}>
        <em>Giao diện kiểm tra tiến độ học tập.</em>
      </p>

    **Công thức tính điểm chuyên cần (Tự học)**

      Hệ thống tự động tính toán điểm chuyên cần của sinh viên dựa trên tiến độ xem slide và thời hạn (deadline) đã được thiết lập. Công thức áp dụng hệ số giảm điểm đối với các nội dung hoàn thành muộn.

      ![Công thức tính điểm chuyên cần](/img/GV_img/image.png)
  
- **Hướng dẫn sử dụng**:
  1. Truy cập danh sách **Trợ giảng** từ giao diện Quản lý Học phần.
  2. Chọn bài giảng mong muốn từ danh sách hoặc tìm kiếm bằng từ khóa.
  3. Nhấp vào **Bài giảng AI** để xem nội dung hoặc bắt đầu tương tác với AI.
  4. Sử dụng ô nhập liệu để đặt câu hỏi hoặc yêu cầu tóm tắt nội dung.
  5. Trả lời câu hỏi ôn tập để chuyển sang slide kế tiếp.

<Draft>

#### Nút "Chưa hiểu" — báo cho giảng viên chỗ mình chưa nắm

Đây là tính năng nên dùng thường xuyên nhất.

1. Đang ở slide chưa hiểu, bấm nút **Chưa hiểu** (viền cam) trên thanh công cụ.
2. Mô tả phần chưa nắm được vào ô văn bản. Ví dụ: *"Chưa hiểu bước tách nhiễm sắc thể"*.
3. Bấm **Gửi**.

Nút sẽ đổi thành **Đã gửi**. Muốn sửa lại thì bấm vào và **Cập nhật**, muốn bỏ thì bấm **Hủy đề nghị**.

:::tip Yên tâm gửi
Giảng viên **không biết ai gửi** — danh sách hiển thị cho giảng viên chỉ có nội dung chưa hiểu, không có tên sinh viên. Mục đích là để giảng viên biết cần giảng lại chỗ nào trên lớp.
:::

![Nút Chưa hiểu và hộp thoại mô tả phần chưa hiểu](/img/SV_img/SV_chuahieu_dialog.png)

<p style={{ textAlign: 'center' }}>
  <em>Nút Chưa hiểu và hộp thoại mô tả phần chưa hiểu.</em>
</p>

#### Chat với AI — hai chế độ

Khung chat của Bài giảng AI có 2 chế độ:

| Chế độ | Hỏi về cái gì |
|---|---|
| **Theo trang** | Chỉ nội dung của slide đang xem — trả lời sát, ngắn gọn |
| **Theo bài học** | Toàn bộ bài học — dùng khi cần liên hệ giữa các phần |

Lịch sử hội thoại được lưu, mở lại lúc nào cũng đọc được. Có thể bắt đầu hội thoại mới nếu muốn hỏi chủ đề khác.

![Khung chat với AI: 2 chế độ và phần đánh giá câu trả lời](/img/SV_img/SV_chat_2chedo.png)

<p style={{ textAlign: 'center' }}>
  <em>Khung chat với AI: 2 chế độ và phần đánh giá câu trả lời.</em>
</p>

#### Đánh giá và báo lỗi câu trả lời của AI

Dưới mỗi câu trả lời của AI có phần **chấm sao**. Nếu câu trả lời có vấn đề, bấm báo lỗi và chọn **tối đa 3 lý do**:

| Nhóm | Lý do |
|---|---|
| **Hiểu & nội dung** | AI chưa hiểu câu hỏi · AI trả lời thiếu / chưa đủ ý · AI trả lời sai kiến thức |
| **Cách giải thích** | AI giải thích khó hiểu · AI quá dài · Cần thêm ví dụ · Cần hướng dẫn từng bước |
| **Cách dạy** | AI làm hộ quá nhiều · AI không giúp em tiến bộ |
| **Phạm vi kiến thức** | AI dùng kiến thức quá khó · AI ngoài chương trình học |
| **An toàn** | Nội dung không phù hợp |
| **Khác** | Phải mô tả thêm ít nhất 10 ký tự |

Sau khi giảng viên xử lý, phản hồi hiện nhãn **Đã xử lý**. Nếu giảng viên có viết lại câu trả lời đúng, bạn sẽ thấy **bản do giảng viên viết**, và vẫn xem lại được bản gốc của AI để so sánh.

#### Luyện tập với AI theo từng slide

Ngoài câu hỏi bắt buộc để qua slide, mỗi slide còn có thẻ **Bài luyện tập** — AI sinh câu hỏi từ chính nội dung slide đó để bạn tự ôn.

1. Mở thẻ **Bài luyện tập** của slide.
2. Chọn **Số câu hỏi** muốn làm.
3. Bấm **Luyện tập với AI** — AI phân tích nội dung bài học và sinh câu hỏi.
4. Làm bài, xem đáp án và **Giải thích** cho từng câu.

:::note
Điểm luyện tập này **không tính vào điểm học phần**. Cứ làm đi làm lại thoải mái.
:::

![Thẻ Bài luyện tập của một slide](/img/SV_img/SV_luyentap_slide.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ Bài luyện tập của một slide.</em>
</p>

{/* 📸 CẦN CHỤP — Chụp thẻ "Bài luyện tập" với ô chọn Số câu hỏi và nút "Luyện tập với AI". */}

#### Video trong bài giảng

Một số slide có gắn video. Trình phát có nút **Lùi 10s**, **Tới 10s** và **Phóng to**.

:::tip
Nếu video không hiện, bấm dòng **"Video không hiển thị?"** để mở video ở tab mới.
:::

</Draft>

## 3. Làm bài tập và Theo dõi Kết quả
<Draft>

### Hai loại bài tập và cách làm Bài tập AI

| Loại | Ai chấm | Đặc điểm |
|---|---|---|
| **Bài tập AI** | AI chấm tự động | Trắc nghiệm, Điền từ, Tự luận, Đúng/Sai — giới hạn 3 lượt |
| **Bài tập thủ công** | Giảng viên chấm tay | Nộp file, có thể nộp lại |

Phần 3.1 – 3.3 bên dưới nói về **bài tập thủ công**. Phần này nói về **bài tập AI**.

#### A. Giới hạn 3 lượt làm

Mỗi bài tập AI chỉ được làm **tối đa 3 lượt**. Trên màn hình có dòng **"Số lần đã làm: x/3"**. Hết lượt sẽ hiện **"Đã hết lượt làm bài"** và không vào được nữa.

:::caution
Hãy học kỹ bài giảng trước khi vào làm. Lượt làm đã dùng thì không lấy lại được.
:::

#### B. Bốn dạng câu hỏi

| Dạng | Cách làm |
|---|---|
| **Trắc nghiệm** | Chọn 1 đáp án |
| **Đúng/Sai** | Chọn Đúng hoặc Sai |
| **Điền từ** | Gõ từ hoặc cụm từ vào chỗ trống |
| **Tự luận** | Viết câu trả lời, AI chấm theo tiêu chí giảng viên đặt |

:::caution Không dán được văn bản
Ở câu **Tự luận** và **Điền từ**, giảng viên thường bật chế độ **không cho dán (paste)** — bạn phải tự gõ, không copy-paste được.
:::

#### C. Bài đọc kèm đề

Một số đề có **bài đọc** đi kèm. Khi đó màn hình chia đôi: bên trái là bài đọc, bên phải là câu hỏi. Có thể kéo thanh giữa để chỉnh độ rộng hai bên.

![Màn hình làm bài có bài đọc kèm đề](/img/SV_img/SV_baidoc_kem_de.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình làm bài có bài đọc kèm đề.</em>
</p>

#### D. Nghe câu hỏi

Câu nào có audio sẽ có nút **Nghe câu hỏi**. Bấm để nghe đề đọc lên.

#### E. Báo lỗi câu hỏi

Gặp câu hỏi sai, thiếu dữ kiện hoặc đáp án vô lý, bấm nút **Phản hồi** (viền vàng, cạnh nút *Câu trước*) để báo cho giảng viên ngay trong lúc làm bài.

#### F. Mẹo thao tác

- Bấm vào **số thứ tự câu hỏi** để nhảy nhanh đến câu đó. Câu đã trả lời và chưa trả lời hiển thị khác màu.
- Với câu tự luận, nhấn **Ctrl + Enter** để chuyển sang câu tiếp theo.
- Hết thời gian, hệ thống **tự động nộp bài**.

#### G. Xem kết quả

Sau khi nộp, AI chấm và trả về: **Điểm số**, **Tỷ lệ đúng**, **Thời gian làm**, **Nhận xét tổng quan**, **Kiến thức đã nắm được**, **Cần cải thiện**, **Gợi ý cải thiện**, kèm đáp án và giải thích từng câu.

:::note
Nếu thấy AI chấm sai (hay gặp nhất ở câu **Điền từ**), hãy báo cho giảng viên qua mục **Phản hồi** — giảng viên chấm lại tay được.
:::

</Draft>

### 3.1. Làm bài tập
Khi vào một bài tập, sinh viên sẽ thấy đầy đủ đề bài, tổng điểm và các câu hỏi tương ứng.

- Mỗi câu hỏi được hiển thị riêng biệt.
- Sinh viên có thể xem trực tiếp tài liệu đính kèm (PDF, hình ảnh).
- Có thể trả lời bằng cách:
  - Nhập nội dung trực tiếp vào ô trả lời.
  - Upload file bài làm (ảnh hoặc PDF) nếu đề bài yêu cầu.

Sau khi hoàn thành, nhấn **Nộp bài** để gửi bài làm lên hệ thống.

![Giao diện làm bài tập](/img/SV_img/SV_lambai.jpg)
      <p style={{ textAlign: 'center' }}>
        <em>Giao diện làm bài tập.</em>
      </p>

### 3.2. Theo dõi trạng thái bài nộp
Sau khi nộp bài, sinh viên có thể theo dõi trạng thái chấm điểm:

- **Chờ chấm điểm:**  
  Bài đã được nộp thành công và đang đợi giảng viên chấm.
- **Đã chấm điểm:**  
  Bài đã được chấm xong, hiển thị tổng điểm đạt được.

Hệ thống cũng hiển thị thời gian nộp bài và thời gian chấm để đảm bảo minh bạch.

![Giao diện chờ chấm điểm](/img/SV_img/SV_chodiem.jpg)
      <p style={{ textAlign: 'center' }}>
        <em>Giao diện chờ chấm điểm.</em>
      </p>

![Giao diện xem điểm](/img/SV_img/SV_xemdiem.jpg)
      <p style={{ textAlign: 'center' }}>
        <em>Giao diện xem điểm.</em>
      </p>
      
      

### 3.3. Xem kết quả và nhận xét
Khi bài đã được chấm, sinh viên có thể:

- Xem lại toàn bộ đề bài và bài làm đã nộp.
- Xem điểm chi tiết cho từng câu hỏi.
- Đọc nhận xét của giảng viên (nếu có) để rút kinh nghiệm cho các bài học tiếp theo.

![Giao diện xem kết quả và nhận xét](/img/SV_img/SV_xemlaibai.jpg)
      <p style={{ textAlign: 'center' }}>
        <em>Giao diện xem kết quả và nhận xét.</em>
      </p>

<Draft>

### 3.4. Giới hạn tệp khi nộp bài

- Định dạng cho phép: **JPG, PNG, PDF, XLSX**.
- Dung lượng: tối đa **5 MB cho mỗi câu hỏi**.

### 3.5. Nộp muộn và rút bài

Quá hạn mà vẫn nộp được, hệ thống sẽ hiện hộp thoại **Nộp bài muộn** ghi rõ bạn đang muộn bao lâu (ví dụ *"Bạn đang nộp muộn 2 ngày 3 giờ"*) và cảnh báo **có thể bị trừ điểm**. Bấm **Xác nhận nộp muộn** để nộp.

Sau khi hết hạn, nếu muốn thay bằng bản khác, dùng chức năng **Rút bài sau khi hết hạn** rồi nộp lại.

### 3.6. Trạng thái "Giáo viên yêu cầu nộp lại"

Ngoài *Chờ chấm điểm* và *Đã chấm điểm*, còn một trạng thái nữa:

| Trạng thái | Nghĩa |
|---|---|
| **Đang làm** | Đã mở bài, chưa nộp |
| **Chờ chấm điểm** | Đã nộp, đợi giảng viên |
| **Đã chấm điểm** | Đã có điểm và nhận xét |
| **Giáo viên yêu cầu nộp lại** | Bài chưa đạt yêu cầu, cần nộp lại |

Màn hình chi tiết hiển thị: *Thời gian nộp · Thời gian chấm · Người chấm · Hạn nộp · Trạng thái nộp (Đúng hạn hoặc muộn bao lâu)*.

### 3.7. Nhắc hạn nộp

Trên thẻ bài tập, hệ thống tự hiện cảnh báo **Sắp tới hạn nộp** khi còn ít thời gian, và **Đã quá hạn** khi đã qua hạn.

:::tip
Một số bạn có thể được giảng viên đặt **deadline riêng**. Hãy xem hạn hiển thị trên thẻ bài tập của chính mình, đừng hỏi hạn của bạn khác.
:::

</Draft>

---

<Draft>

## 4. Trả lời câu hỏi trên lớp

Khi giảng viên hỏi bài trực tiếp trong giờ học, câu hỏi sẽ hiện lên máy của bạn, bạn trả lời và hệ thống chấm ngay.

### 4.1. Chuẩn bị

1. Đăng nhập hệ thống trên **điện thoại hoặc laptop**.
2. Vào menu **Trả lời câu hỏi** ở thanh bên trái.
3. Màn hình hiện **"Đang chờ câu hỏi... Vui lòng chờ giáo viên giao bài"**.
4. **Giữ nguyên màn hình này.** Khi giảng viên bấm gọi, câu hỏi sẽ tự hiện ra.

![Màn hình Đang chờ câu hỏi trên điện thoại](/img/SV_img/SV_dangcho_cauhoi.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình Đang chờ câu hỏi trên điện thoại.</em>
</p>

### 4.2. Trả lời

Khi câu hỏi hiện ra, phía trên có đồng hồ đếm ngược. Tuỳ dạng câu hỏi:

| Dạng | Cách trả lời | Nút xác nhận |
|---|---|---|
| **Trắc nghiệm (1 đáp án)** | Chọn 1 đáp án | **Xác nhận đáp án** |
| **Trắc nghiệm (nhiều đáp án)** | Chọn 1 hoặc nhiều đáp án | **Gửi đáp án** |
| **Đúng/Sai** | Chọn Đúng hoặc Sai | **Xác nhận đáp án** |
| **Điền khuyết** | Gõ câu trả lời vào ô | **Gửi câu trả lời** |
| **Trả lời ngắn** | Gõ câu trả lời vào ô | **Gửi câu trả lời** |

Gửi xong hiện **"Đã gửi câu trả lời!"** rồi tự quay về màn hình chờ.

![Màn hình trả lời câu hỏi trên lớp](/img/SV_img/SV_traloi_tracnghiem.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình trả lời câu hỏi trên lớp.</em>
</p>

### 4.3. Câu hỏi dạng nghe (audio)

Với một số câu, giảng viên bật chế độ nghe. Màn hình bạn sẽ hiện **"Nghe audio để trả lời — Hãy lắng nghe giáo viên phát audio. Lựa chọn sẽ hiện ra khi nghe xong."**

Lúc này **chưa có đồng hồ và chưa có lựa chọn** — cứ tập trung nghe. Khi giảng viên phát xong, lựa chọn tự hiện ra và đồng hồ mới bắt đầu chạy.

![Màn hình Nghe audio để trả lời](/img/SV_img/SV_nghe_audio.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình Nghe audio để trả lời.</em>
</p>

### 4.4. Điểm được tính thế nào

Trả lời **càng nhanh, điểm càng cao**. Giảng viên đặt sẵn các mốc thời gian, ví dụ:

| Trả lời trong | Được |
|---|---|
| 5 giây đầu | 10 điểm |
| 10 giây đầu | 8 điểm |
| 20 giây đầu | 6 điểm |

Hết giờ mà chưa gửi thì tính là **Không trả lời**.

:::tip
Đọc câu hỏi thật nhanh nhưng đừng vội bấm bừa — sai vẫn là sai, không có điểm.
:::

### 4.5. Các thông báo có thể gặp

| Thông báo | Nghĩa |
|---|---|
| **Đang chờ câu hỏi...** | Bình thường, đợi giảng viên gọi |
| **Hết giờ** | Đã hết thời gian trả lời câu đó |
| **Giáo viên đã dừng kiểm tra** | Giảng viên kết thúc lượt hỏi |
| **Mất kết nối tới máy chủ** | Kiểm tra lại mạng rồi thử lại |

:::caution
Đừng thoát khỏi trang trong lúc giảng viên đang hỏi — thoát ra là không nhận được câu hỏi tiếp theo.
:::

---

## 5. Nhóm dự án

Dùng cho các học phần có đồ án hoặc dự án làm theo nhóm.

**Đường đi:** Menu **Lớp học phần** → chọn lớp → thẻ **Nhóm dự án**.

### 5.1. Xem nhóm của mình

Màn hình hiện danh sách các nhóm trong lớp. Nhóm của bạn có mã nhóm, tên đề tài, trưởng nhóm và danh sách thành viên.

Nếu bạn chưa được xếp nhóm, hệ thống hiện **"Bạn chưa được xếp vào nhóm dự án nào"** — hãy liên hệ giảng viên.

:::caution
Chưa được xếp nhóm thì mọi cột điểm dự án của bạn sẽ tính **0 điểm**. Đừng để đến cuối kỳ mới hỏi.
:::

![Thẻ Nhóm dự án ở góc nhìn sinh viên](/img/SV_img/SV_nhomduan_xem.png)

<p style={{ textAlign: 'center' }}>
  <em>Thẻ Nhóm dự án ở góc nhìn sinh viên.</em>
</p>

### 5.2. Nhập đề tài và link

Thành viên trong nhóm **tự nhập được**:

- **Tên đề tài** của dự án lớn
- **Link đề tài** — địa chỉ repo, thư mục hoặc file README
- **Tên** và **Link** của từng **dự án con** (đầu điểm)

Bấm vào ô tương ứng để sửa, hệ thống lưu lại ngay.

### 5.3. Trạng thái Đã chốt / Đang mở

| Nhãn | Nghĩa |
|---|---|
| **Đang mở** | Bạn còn sửa được đề tài và link |
| **Đã chốt** | Giảng viên đã khoá, **bạn không sửa được nữa** |

Giảng viên có thể chốt riêng đề tài lớn, hoặc chốt riêng từng dự án con.

:::tip
Hãy điền xong đề tài và link **trước hạn** giảng viên chốt. Sau khi chốt, muốn sửa phải nhờ giảng viên mở khoá.
:::

### 5.4. Xem điểm dự án

Bạn xem được điểm của nhóm và điểm riêng của mình ở từng đầu điểm, nhưng **không sửa được** — chỉ giảng viên chấm. Điểm dự án sẽ được cộng vào *Điểm TB các bài tập* hoặc *Điểm giữa kỳ*, tuỳ giảng viên cấu hình.

---

## 6. Xem điểm số

**Đường đi:** Menu **Điểm số** ở thanh bên trái.

### 6.1. Cách xem

1. Chọn **Học phần**.
2. Chọn **Năm học → Học kỳ → Đợt học → Khóa**.
3. Chọn **lớp của bạn**.

Màn hình hiện **Xem điểm số cá nhân** — chỉ điểm của bạn, không thấy điểm bạn khác.

![Màn hình Xem điểm số cá nhân](/img/SV_img/SV_xem_diem.png)

<p style={{ textAlign: 'center' }}>
  <em>Màn hình Xem điểm số cá nhân.</em>
</p>

### 6.2. Các cột điểm

| Cột | Được tính từ đâu |
|---|---|
| **Điểm chuyên cần** | Giảng viên nhập |
| **Điểm tự học** | Hệ thống tự tính từ **tiến độ xem slide** và **thời điểm hoàn thành so với deadline** |
| **Điểm TB các bài tập** | Trung bình các bài tập giảng viên chọn đưa vào (bài tập AI, bài tập thủ công, điểm dự án) |
| **Điểm giữa kỳ** | Theo cấu hình của giảng viên, có trọng số từng phần |
| **Điểm cuối kỳ** | Lấy từ một cột nguồn giảng viên chọn |
| **Điểm tổng kết** | Kết quả cuối cùng của học phần |

:::tip Muốn Điểm tự học cao
Học **sớm và đều**, hoàn thành slide **trước deadline**. Hoàn thành muộn bị áp hệ số giảm điểm.
:::

:::note
Không phải cột nào cũng có điểm ngay. Điểm giữa kỳ và cuối kỳ chỉ hiện sau khi giảng viên đã tính và lưu.
:::

---

## 7. Gửi phản hồi

Khi gặp nội dung sai, khó hiểu hoặc lỗi, hãy gửi phản hồi thay vì bỏ qua. Có **2 kênh**:

### 7.1. Phản hồi về trợ giảng

Dùng khi bài giảng, bài đọc, đề bài hoặc bài tập có vấn đề.

1. Vào mục **Phản hồi**, bấm **Gửi phản hồi mới**.
2. Chọn **Lớp học phần** → **Trợ giảng** → **Vấn đề**:

| Loại vấn đề | Dùng khi |
|---|---|
| **Bài giảng AI** | Nội dung slide sai, thiếu, khó hiểu |
| **Bài đọc AI** | Bài đọc sai hoặc không mở được |
| **Bài tập AI** | Câu hỏi sai, đáp án sai, AI chấm sai |
| **Bài tập** | Bài tập thủ công có vấn đề |
| **Khác** | Các trường hợp còn lại |

3. **Mô tả vấn đề** — ít nhất 3 ký tự, nên viết rõ ở slide nào, câu nào.
4. Có thể **đính kèm ảnh** chụp màn hình.
5. Bấm **Gửi phản hồi**.

Xem lại trong **Lịch sử phản hồi**, lọc theo lớp, trợ giảng hoặc loại vấn đề. Trạng thái gồm:

| Trạng thái | Nghĩa |
|---|---|
| **Đang chờ xử lý** | Giảng viên chưa xem |
| **Đã xử lý** | Giảng viên đã trả lời, bấm **Xem chi tiết** để đọc |
| **Bị hủy** | Giảng viên từ chối, có kèm lý do |

![Biểu mẫu Gửi phản hồi mới](/img/SV_img/SV_gui_phanhoi.png)

<p style={{ textAlign: 'center' }}>
  <em>Biểu mẫu Gửi phản hồi mới.</em>
</p>

:::tip Viết phản hồi cho hiệu quả
Đừng viết *"bài này sai"*. Hãy viết rõ: *"Slide 12, công thức tính vận tốc ghi v = s×t, đúng ra phải là v = s/t"*. Giảng viên sửa được ngay.
:::

### 7.2. Phản hồi về câu trả lời của Chat AI

Dùng ngay dưới câu trả lời trong khung chat — xem mục *Đánh giá và báo lỗi câu trả lời của AI* ở phần Bài giảng AI.

</Draft>
