# Kế hoạch & quy tắc kênh 「ユキくんの物語」 (@yukikun_story)

Bản kế hoạch vận hành cho 90 ngày đầu (bắt đầu 2026-12-07). Các con số mục tiêu là **giả thuyết ban đầu**, sẽ chỉnh
lại sau mỗi lần xem số liệu thật. Quy tắc bắt buộc nằm ở mục 6 và mục 7, và được nhắc lại trong `CLAUDE.md` và `channels/jp/rules.md`.

---

## 1. Mục tiêu

| Mốc | Mục tiêu | Đo bằng |
|---|---|---|
| Ngày 1–30 | Đăng 12–15 Shorts, tìm ra công thức tiêu đề/hook giữ chân tốt nhất | Tỉ lệ "Đã xem" (không lướt qua) trong YouTube Analytics |
| Ngày 31–60 | Giữ nhịp đăng, nhân bản 2–3 dạng truyện có kết quả tốt | Lượt xem trung bình mỗi Short, % xem hết |
| Ngày 61–90 | 1 video/ngày nếu quy trình đủ nhanh; thử series nhiều tập | Người đăng ký mới từ Shorts, bình luận |
| Dài hạn | Đủ điều kiện kiếm tiền YPP bằng nội dung gốc | Điều kiện YPP hiện hành (kênh đã có hơn 1.000 người đăng ký; cần thêm lượt xem Shorts hoặc giờ xem theo quy định của YouTube) |

## 2. Định vị nội dung

- **Một nhân vật chính duy nhất: ユキくん**, kể ngôi 「ぼく」, tự giới thiệu tên trong 20 % đầu mỗi video.
- **Mỗi tập là một thế giới mới** theo khuôn 「この世界では…」: một luật kỳ lạ, Yuki có điểm yếu tưởng vô dụng, cuối cùng điểm yếu đó cứu mọi người.
- **Dàn nhân vật cố định**: bạn thân, đối thủ, em gái, mẹ, bà (`data/library/`). Không thiết kế lại.
- **Giọng kể**: tỉnh bơ, dí dỏm, có twist, kết bằng câu đùa gọi lại chi tiết đầu truyện. Sạch sẽ (không máu me, không tình dục, không cổ súy bắt nạt).
- **Khán giả**: người Nhật **từ 13 tuổi trở lên** (học sinh cấp 2, cấp 3 và người lớn trẻ). Kênh đặt **"Không dành cho trẻ em"** (chủ kênh quyết định ngày 2026-12-07).
- **Chủ đề hợp lứa tuổi**: đời sống học đường, bạn bè, đối thủ, rung động đầu đời, làm thêm, mạng xã hội, áp lực thi cử, những "luật thế giới" có ẩn dụ về cảm xúc tuổi teen.
- **Tránh**: giọng kể kiểu truyện mẫu giáo, nội dung dạy chữ hoặc dạy màu, tiêu đề hay thumbnail nhắm trẻ nhỏ. Nếu một ý tưởng thực chất dành cho trẻ nhỏ thì bỏ, hoặc viết lại cho tuổi teen.

## 3. Định dạng video (quy tắc kỹ thuật)

| Mục | Quy tắc |
|---|---|
| Khung hình | **Dọc 9:16, 1080×1920** cho Shorts. *(Việc cần làm: engine đang xuất 720×960 (3:4) nên Shorts sẽ có viền. Chuyển sang 9:16 trước video thứ 2.)* |
| Độ dài | Khoảng 1 phút 45 giây (1:35–1:55), giống kênh VN (chủ kênh, 2026-12-11). Mỗi tập là một truyện trọn vẹn. |
| Hook | **2 giây đầu** phải có câu luật của thế giới kèm một hình ảnh lạ, không mở đầu bằng cảnh trống. |
| Phụ đề | Tiếng Nhật, từng cụm ngắn, chữ trắng viền đen, nằm dưới mặt nhân vật. |
| Giọng | Edge TTS `ja-JP-NanamiNeural` trong giai đoạn thử. Mục tiêu dài hạn là giọng thật hoặc giọng thuê, để tránh bị coi là "nội dung hàng loạt". |
| Âm thanh | Có hiệu ứng ở mọi khoảnh khắc quan trọng; nhạc nền chỉ dùng nhạc có quyền sử dụng. |

## 4. Lịch đăng

- **Từ 2026-12-10: 2 video/ngày** (chủ kênh yêu cầu). Trước đó là 3–4 video/tuần.
- **Giờ đăng (chủ kênh, 2026-12-11): 11:00 và 18:00 giờ Nhật** (tức **09:00 và 16:00 giờ Việt Nam**; Nhật nhanh hơn Việt Nam 2 tiếng). Sẽ kiểm chứng lại bằng Analytics.
- Lên lịch trước bằng tính năng hẹn giờ của YouTube Studio, không đăng dồn nhiều video một lúc.

## 5. Mẫu đăng video (metadata)

**Tiêu đề** (≤ 40 ký tự, tiếng Nhật): luật của thế giới + emoji.
> 例：「気持ちが湯気になる世界♨️」「影が夜に家出する世界🌙」

**Mô tả**:
```
<1–2 câu tóm tắt luật của thế giới, không tiết lộ kết thúc>
主人公：ユキくん
次はどんな世界がいい？コメントで教えてね！

#ユキくんの物語 #ショートストーリー #ロブロックス #shorts
```
- Hashtag: tối đa 3–5 cái. Có thể dùng `#ロブロックス #roblox` để mô tả phong cách, nhưng **không** đặt "Roblox" trong tên kênh và không ngụ ý là kênh chính thức.
- **Bình luận ghim**: một câu hỏi mở cho người xem, ví dụ 「もし自分の気持ちが湯気になったら何色だと思う？」.
- **Thumbnail/khung bìa**: dùng ảnh 9:16 làm từ engine (`projects/jp/<tên>/make_thumb.py`), có tiêu đề lớn và mặt Yuki.
- **Cài đặt "Dành cho trẻ em"**: **Không** (đã chốt 2026-12-07; khán giả 13+). Mỗi video phải thực sự viết cho tuổi teen để câu trả lời này luôn trung thực.
- **Nội dung đã chỉnh sửa hoặc tổng hợp**: video là hoạt hình dựng bằng code, không giả người thật, nên thường không thuộc diện phải gắn nhãn. Nếu YouTube hỏi lúc đăng thì trả lời trung thực.

## 6. Quy tắc tương tác (bắt buộc)

**Được làm:**
- Trả lời bình luận **trên kênh mình** trong vòng 24 giờ, bằng tiếng Nhật lịch sự, với tư cách kênh. Nội dung trả lời là thật, không hứa hẹn sai.
- Bài đăng cộng đồng, bình chọn (ví dụ "tập sau là thế giới nào?"), ghim bình luận hay của người xem.
- Soạn tin nhắn đề nghị hợp tác để **chủ kênh tự gửi** cho kênh khác.
- Nghiên cứu kênh cùng chủ đề **ở chế độ chỉ đọc** để học hỏi.

**Không bao giờ làm:**
- Tự động bình luận, thích hay đăng ký kênh người khác để kéo người xem, hoặc giả làm người dùng thật.
- Mua view, like, sub; "sub4sub"; nhờ dịch vụ tăng tương tác.
- Đăng lại nội dung có bản quyền (anime, nhạc, cảnh game) hoặc mô phỏng nhân vật có bản quyền.
- Dùng logo hay tên Roblox như thể là kênh chính thức.
- Tiêu đề hoặc thumbnail câu view sai sự thật.

## 7. Quy trình sản xuất mỗi tập (người duyệt = chủ kênh)

| Bước | Việc | Duyệt? |
|---|---|---|
| 1 | Đưa 5–10 ý tưởng thế giới (tiêu đề + luật + điểm yếu của Yuki) | ✋ chọn 1 |
| 2 | Kịch bản tiếng Nhật (kèm bản Anh/Việt cùng số dòng để tham khảo) | ✋ duyệt |
| 3 | Tạo giọng, kiểm tra nhịp | ✋ duyệt |
| 4 | Storyboard và các khung kiểm tra | ✋ duyệt |
| 5 | Render, kiểm tra kỹ thuật (độ dài, tiếng, khung đen) | — |
| 6 | Thumbnail + tiêu đề + mô tả + hashtag + bình luận ghim | ✋ duyệt |
| 7 | Hẹn giờ đăng trên YouTube Studio. Mỗi lần upload: (a) mở "Hiện thêm" và **bỏ chọn "Xuất bản lên nguồn cấp dữ liệu Kênh đăng ký và thông báo cho người đăng ký"** (người đăng ký cũ là khán giả Việt xem anime, không nên nhận video tiếng Nhật); (b) kiểm tra Ngôn ngữ video = **Tiếng Nhật**, Ngôn ngữ tiêu đề/mô tả = **Tiếng Nhật** (đã đặt mặc định ngày 2026-12-08) | ✋ xác nhận trước khi đăng |
| 8 | Sau 48 giờ: đọc số liệu, ghi bài học vào `lab/lessons.md` | — |

## 8. Vòng học từ số liệu (mỗi tuần)

Mỗi tuần ghi vào `channels/jp/channel-log.md`:
- Mỗi video: lượt xem, % "Đã xem" và "Lướt qua", thời lượng xem trung bình, người đăng ký mới, bình luận.
- Video tốt nhất và tệ nhất tuần, kèm giả thuyết vì sao.
- **Một** thay đổi để thử tuần sau (hook, độ dài, thể loại luật, giờ đăng…). Mỗi tuần chỉ đổi một biến để biết thay đổi nào có tác dụng.

## 9. Việc cần làm tuần đầu

1. [ ] Hoàn tất video 1 (steam-mood v3), duyệt và hẹn giờ đăng.
2. [ ] Chuyển engine sang khung **9:16 (1080×1920)** và kiểm tra lại góc máy, vị trí phụ đề.
3. [ ] Nghiên cứu 5–10 kênh truyện kiểu Roblox ở Nhật (chỉ đọc): tiêu đề, độ dài, hook, giờ đăng, video top. Ghi vào `channels/jp/competitor-notes.md`.
4. [x] Chốt cài đặt "Dành cho trẻ em": **Không**, khán giả 13+.
5. [ ] Chuẩn bị sẵn 3 kịch bản tiếp theo để giữ nhịp đăng.
6. [ ] Tìm nguồn nhạc nền có quyền sử dụng (thư viện âm thanh của YouTube).

## 10. Lộ trình bật kiếm tiền trong 1–3 tháng

**Hiện trạng (kiểm tra trong YouTube Studio ngày 2026-12-07):** trang Kiếm tiền cho thấy kênh **đã đủ điều kiện đăng ký YPP**.
- Bước 1 "Xem xét điều khoản cơ sở": **đã hoàn tất**.
- Bước 2 "Đăng ký hoặc liên kết AdSense": **chưa bắt đầu**.
- Bước 3 "Chờ YouTube xem xét": sẽ bắt đầu sau bước 2, thường mất khoảng 1 tháng.

Điểm khó **không phải số liệu mà là khâu duyệt**. YouTube xem chủ đề chính, các video xem nhiều nhất, mới nhất và nhiều thời gian xem nhất. Các video cũ "Long Kun Review anime" là dạng tóm tắt anime, dễ bị đánh giá là **"nội dung sử dụng lại"**, lý do từ chối phổ biến nhất.

| Tuần | Việc | Ai làm |
|---|---|---|
| 1 | Đăng video 1–3 của Yuki (hẹn giờ 19:00–21:00 JST). Chuyển 16 video anime cũ từ **không công khai sang riêng tư** trước khi nộp đơn, để kênh chỉ còn nội dung gốc | Claude |
| 1–4 | Đăng đều 3–4 video/tuần, tổng cộng **10–12 video gốc** trước khi nộp | Claude |
| 3–4 | **Đăng ký hoặc liên kết tài khoản AdSense** (bước 2). Bước này cần thông tin cá nhân, thanh toán và xác minh danh tính | **Chủ kênh tự làm** |
| 4–8 | YouTube xem xét (khoảng 1 tháng). Trong thời gian này tiếp tục đăng đều, không đổi chủ đề | Claude |
| Nếu bị từ chối | Đọc lý do, sửa đúng điểm đó (thường là "nội dung sử dụng lại" hoặc "nội dung lặp lại"), đăng thêm video gốc, nộp lại sau 30 ngày theo quy định | Claude |

**Để vượt qua khâu duyệt "nội dung lặp lại hoặc hàng loạt":**
- Mỗi tập là một truyện gốc, có cấu trúc, twist và nhân vật riêng. Không dùng một khuôn chỉ thay chữ.
- Đổi bối cảnh, góc máy và nhịp kể giữa các tập. Tiêu đề và thumbnail không lặp một mẫu cứng.
- Ưu tiên chuyển sang **giọng đọc thật hoặc giọng thuê** khi có thể. Giọng TTS máy trên nhiều video là dấu hiệu YouTube hay soi.
- Không đăng dồn hàng loạt trong một ngày.

## 11. Rủi ro và cách xử lý

| Rủi ro | Cách giảm |
|---|---|
| Bị coi là "nội dung hàng loạt, không nguyên bản" khi bật kiếm tiền | Mỗi tập là truyện gốc, có biên tập; dần chuyển sang giọng thật; giữ dàn nhân vật riêng |
| Bản dịch tiếng Nhật thiếu tự nhiên | Nhờ người bản xứ đọc lại các tập đầu; ghi lỗi thường gặp vào `lab/lessons.md` |
| Người đăng ký cũ (Việt Nam) không xem | Chấp nhận giai đoạn đầu; thuật toán Shorts sẽ tìm khán giả mới theo nội dung |
| Khiếu nại bản quyền hoặc nhãn hiệu | Chỉ dùng thiết kế và âm thanh gốc hoặc có quyền; không dùng "Roblox" trong nhận diện kênh |
