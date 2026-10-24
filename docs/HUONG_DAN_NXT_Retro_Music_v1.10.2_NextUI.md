# NXT Retro Music v1.10.2 — Hướng dẫn sử dụng

## Spotify bằng QR

1. Bật Wi-Fi trên TrimUI và mở Spotify trong app.
2. Vào **Tài khoản → Đăng nhập / đổi tài khoản bằng QR**. Nếu vừa cập nhật từ phiên QR cũ, có thể thử **Kết nối lại** trước.
3. Dùng điện thoại quét QR, đăng nhập tài khoản Spotify Premium của bạn và xác nhận. Có thể nhập mã tại https://spotify.com/pair thay cho quét QR.
4. Chờ app xác thực xong rồi mở playlist, bài đã thích, album đã lưu hoặc tìm bài để nghe. Đăng nhập được lưu cho lần sau.
5. Nếu lần trước đã chọn nhập JSON PC, hãy chọn lại **Đăng nhập / đổi tài khoản bằng QR** để chuyển sang nguồn QR. Không cần tạo Client ID, Redirect URI hoặc nhập JSON PC cho chế độ QR này.

v1.10.2 thử dịch vụ thư viện của chính phiên Spotify đã xác thực thay cho gửi token phát nhạc QR đến Web API dành cho nhà phát triển. Đã triển khai đọc playlist, bài trong playlist, bài đã thích, album đã lưu, bài trong album, album của nghệ sĩ, kiểm tra/thêm/bỏ yêu thích và tìm bài qua ngữ cảnh Spotify.

**Phạm vi tìm kiếm:** nghệ sĩ/album lấy từ các bài khớp; tìm playlist theo tên trong thư viện cá nhân. Đây không phải tìm kiếm nghệ sĩ/album/playlist công khai đầy đủ trên toàn Spotify. Các mục này được ghi rõ trong menu tìm kiếm. Tùy chọn **Nâng cao · nhập đăng nhập PC cũ** vẫn giữ đường Web API đã có.

Danh sách tải theo trang và thông tin bài lấy theo nhóm, có cache phiên nhỏ. Nếu trang đã lọc chưa có mục phù hợp nhưng còn trang, bấm **R1** để tiếp tục. App không tự quét hết thư viện. Cache phiên Spotify khác với cache dịch lời 256 MiB.

Spotify vẫn quyết định quyền tài khoản, nội dung và thời gian chờ. Lỗi 401 cần kết nối lại; 403 cần kiểm tra quyền/tài khoản; 429 phải đợi hết thời gian chờ hiển thị. Không liên tục đăng nhập lại để thử vượt giới hạn. Tên hiển thị có thể là “Spotify” nếu dịch vụ hồ sơ chưa trả tên; không lấy chuỗi ID nội bộ làm tên người dùng.

Đây là giao thức client chưa chính thức và có thể thay đổi. **Cần thử trên TrimUI với tài khoản thật:** quét QR, playlist, bài đã thích, album, tìm bài và nghe liên tục. Khi lỗi, xuất `NXT_Spotify_Log.txt` qua công cụ log của app; không chia sẻ file khóa/token đăng nhập.

## Điều khiển và thoát app

Khi mở app, chọn hồ sơ rồi vào Now Playing của lần trước. Mặc định chưa tự phát; tùy chọn tự phát giữ theo thiết lập của bạn.

- **B trong Now Playing:** về menu chính, giữ trạng thái phát/tạm dừng.
- **B tại menu chính khi đang phát:** hỏi tiếp tục nghe nền hoặc thoát hẳn.
- **B tại menu chính khi pause/dừng:** thoát hẳn và dọn tiến trình.
- Theo gán phím mặc định: A phát/tạm dừng, L1/R1 chuyển bài, X danh sách, Y toàn bộ lời, SELECT EQ, START tùy chọn. Có thể đổi trong cài đặt phím.
- Hẹn giờ hết hạn lưu trạng thái và thoát app. Firmware quyết định việc vào chế độ ngủ của thiết bị.

## Cá nhân hóa và giao diện

Giữ 51 theme, 60 lựa chọn font, ảnh nền, avatar/hồ sơ, Auralis với bìa toàn màn và các điều chỉnh lời/thông tin bài.

Bộ font nằm ở **Cá nhân → Giao diện cá nhân → Tùy chọn giao diện gốc → Bộ font**. Màu/kiểu chữ nằm trong **Lời & thông tin bài hát** hoặc **Tùy chỉnh Auralis** khi dùng theme này.

Trong trình xem trước: ↑↓ chọn thuộc tính, ←→ đổi giá trị; Y ở mục màu mở RGB, L1/R1 đổi nhanh. X đổi xem Now Playing/toàn bộ lời, SELECT chạy lại hiệu ứng mẫu. A áp dụng, B hủy. Nhạc tiếp tục theo cấu hình đã lưu trong khi chỉnh bản nháp. Auralis có độ sáng bìa riêng cho hai màn; các theme khác không hiện mục riêng này.

## Lời, dịch và karaoke

App tìm lời từ .lrc cạnh bài, lời nhúng/cache và các nguồn tìm lời đã có. Hiển thị song ngữ ở Now Playing và màn hình lời; bản dịch có kiểu nghiêng theo thiết lập hiện hành. Có chọn màu, đậm, viền, bóng, cỡ chữ và hiệu ứng chuyển lời.

Giữ Groq, MyMemory và Google Cloud, khóa riêng từng nguồn. Nhập khóa Groq bằng TXT theo tên/đường dẫn được hướng dẫn trong app. Bản dịch đã lưu dùng lại offline, ngân sách cache tối đa **256 MiB**. Dịch chữ không tự gửi âm thanh; hạn mức/chi phí do tài khoản dịch vụ.

Enhanced LRC có mốc từng chữ giữ thời gian thật. LRC chỉ có mốc câu/lời thuần dùng ước lượng nếu bật; ước lượng không phân tích giọng hát và không đảm bảo khớp mọi bài. Muốn phân tích giọng: màn hình toàn bộ lời → START → **Karaoke theo giọng hát · Groq → Tạo mốc từng chữ**. App xin đồng ý trước khi gửi âm thanh; giới hạn tệp local decoder đọc được, tối đa 10 phút. Không ghi âm Spotify/SoundCloud/Drive hoặc gửi DSD raw để phân tích. Mốc đã lưu dùng lại offline; bài hát bè/rap/cover có thể nhận sai.

## Nhạc và đầu ra

Giữ thư viện tăng dần/chỉ mục đã lưu, yêu thích, danh sách, chép nhạc qua Wi-Fi, Spotify, SoundCloud, Google Drive, radio và podcast. Không quét lại toàn bộ thẻ mỗi lần vào thư viện.

Âm thanh Thường/Bit-Perfect/Tự động, EQ/DSP và loa/3.5 mm/DAC/Bluetooth giữ cơ chế hiện có. Auto dùng đường thường cho nguồn online; DSD DSF/DFF Native hoặc DoP phụ thuộc DAC, kernel và chế độ chọn. Không phải mọi DAC nhận Native DSD; raw DSD không được chuyển thành PCM trong đường này. Đọc tài liệu DSD đi kèm đúng ROM.

Giữ âm lượng từng nấc/theo đầu ra, chế độ hiệu năng, LED, gán phím, ngôn ngữ/bàn phím và tích hợp riêng của ROM. **Điều khiển khi tắt màn hình** ở Cài đặt → Phát nhạc & âm thanh → Cách phát: khi bật, nút vẫn hoạt động mà không sáng màn; nút nguồn đánh thức, giữ SELECT khóa/mở khóa nút.

## Cài đặt và OTA

Thoát hẳn app rồi giải nén **ZIP cài đặt đúng ROM** đè lên thẻ, giữ dữ liệu người dùng. Không dùng ZIP source hoặc OTA kit làm gói cài cập nhật.

Cả ba ROM giữ nguyên nguồn OTA chính thức; người dùng chỉ cần chọn kiểm tra cập nhật. Người phát hành dùng bộ **NXT_OTA_Google_Drive_v1.10.2** đúng ROM: tải ZIP app lên Drive, mở `CHUAN_BI_OTA.html`, nhập link ZIP để tạo `update.json`, rồi dùng Quản lý phiên bản để thay nội dung chính file JSON chính thức cũ và giữ ID/link. JSON trong thư mục templates còn link mẫu, không đăng nguyên mẫu. Build này chưa thay nội dung các feed đang hoạt động.

## Hiệu năng và kiểm chứng

Giữ nguyên hình/font/icon và đường đệm âm thanh v1.10.1. Thư viện Spotify mới giới hạn số trang/yêu cầu và cache; không thêm vòng quét nền liên tục hoặc tăng xung để bù giao diện. Cache phiên có tổng ngân sách dữ liệu JSON tuần tự hóa khoảng 2 MiB; đó không phải số RAM chính xác của tiến trình.

Kiểm tra build ARM64, nạp bằng QEMU, luồng B, so sánh phiên bản OTA, giao thức bằng dữ liệu mô phỏng và tính toàn vẹn ZIP được ghi trong RELEASE_QA/BUILD_REPORT. Chưa xác minh tài khoản Spotify thật, phát nhạc trên ROM vật lý, FPS, nhiệt độ hoặc pin. Không cam kết mọi dịch vụ/tài khoản được chấp nhận.

Ý tưởng & thực hiện: **Nguyễn Xuân Thông · Spring Thông · Vibe Code**.

## English quick start

Install the ZIP for your ROM, preserve user data, enable Wi-Fi, then open Spotify → Account → Log in / switch account by QR. Scan, sign into your own Premium account and approve. QR mode needs no user-created Client ID, Redirect URI or PC JSON. Choose QR again if you previously selected PC import.

The new experimental native client library supports account playlists, liked tracks, saved albums, album tracks and favorites. Artist/album search is derived from matching tracks; playlist search filters your own library. It is not full global artist/album/playlist search. PC OAuth remains an advanced option. R1 continues an empty filtered page with more results available. Service permission failures and cooldowns remain visible.

B from Now Playing returns to the main menu. B there asks background/close while playing and exits immediately while paused/stopped. Existing listening, DSD/DAC, visual, profile and translation features remain. The original three OTA feed URLs are retained; publishing the new payload/JSON to those feeds is a separate step. A physical device and real Spotify account test is still required.

## Gói cài đặt này

**NextUI**: `NXT_Retro_Music_v1.10.2_NextUI.zip` → `Tools/tg5040/NXT Retro Music.pak`.
