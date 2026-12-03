# NXT Retro Music v2.5.3

Bản chính cho **Trimui Brick Pro — Stock, NX-Redux và NextUI**, lấy nền 2.5.2 và phần podcast Test 3 đã được thử trên NX-Redux.

## Podcast ngay trong playlist Spotify

- Lưu tập vào playlist trên Spotify, mở playlist đó trong NXT Retro Music và chọn nghe như nhạc.
- Chỉnh tốc độ **0,5×–2× chỉ khi nghe podcast**, giữ cao độ giọng nói. Chuyển sang nhạc thì phát ở 1×.
- Lưu vị trí nghe của từng tập.
- Tải transcript có sẵn, xem nguyên ngữ kèm tiếng Việt, dịch bằng khóa Groq đang có và lưu kết quả. Khả năng có transcript tùy tập/tài khoản; có thể nhập VTT, SRT, LRC hoặc TXT.

## Lời và phục hồi

- Hỗ trợ tệp lời SRT/VTT bên cạnh nhạc, ghi cache nguyên tử và điều chỉnh vùng lời dài trong Diorama.
- Kiểm tra cấu hình khi khởi động; chế độ an toàn sau khi thoát bất thường; tùy chọn xóa cache lời/ảnh.
- Giữ tài khoản Spotify, khóa Groq, playlist, yêu thích, EQ và transcript đã lưu khi cập nhật bản chính.

Giữ tài nguyên Folia, cả Claude Designed và GPT Designed, 18 hiệu ứng cùng cấu hình đồ họa nền 2.5.2. GPU 3D Native hướng tới 60 FPS; GPU 2.5D 30 FPS. Chưa có phép đo FPS/nhiệt mới trên phần cứng; Stock và NextUI cần kiểm tra trực tiếp.

## Chọn đúng bản

| ROM | ZIP | Thư mục cài trên thẻ |
| --- | --- | --- |
| Stock | NXT_Retro_Music_v2.5.3_Stock.zip | Apps/NXT_Retro_Music/ |
| NX-Redux | NXT_Retro_Music_v2.5.3_NXRedux.zip | Tools/NXT Retro Music.pak/ |
| NextUI | NXT_Retro_Music_v2.5.3_NextUI.zip | Tools/tg5040/NXT Retro Music.pak/ |

Đây là gói đầy đủ cho cài mới hoặc chép đè bản chính. Thoát hẳn ứng dụng trước khi cập nhật. Music Test và userdata Test tiếp tục ở riêng; không tự chuyển dữ liệu Test vào bản chính.

## Google Drive OTA

Bộ `OTA_Google_Drive_3ROM.zip` giữ nguyên ba nguồn OTA chính thức, kèm công cụ tạo JSON đúng ROM và mã SHA-256. Ba tệp `update-v2.5.3-stock.json`, `update-v2.5.3-nxredux.json`, `update-v2.5.3-nextui.json` đã trỏ tới các ZIP đúng ROM của release này: có thể dùng Quản lý phiên bản trên Drive để tải JSON tương ứng lên đúng manifest cũ, giữ nguyên ID. Không cần tải ZIP thêm lên Drive nếu dùng các JSON này.

Đăng release GitHub **chưa tự đổi các manifest trên Google Drive**. Cần thay nội dung ba manifest cũ trước khi máy nhận OTA 2.5.3.

## Source và kiểm chứng

`Incremental_Source.zip` chứa source phần bổ sung/sửa đổi 2.5.3, script đóng gói và kiểm tra. **Đây chưa phải toàn bộ source frontend gốc 2.5.2.** Tệp SHA256SUMS dùng để đối chiếu các ZIP đã tải.

Đã kiểm tra playlist, xử lý transcript/bản dịch/cache bằng dữ liệu kiểm thử, giữ dữ liệu cá nhân, ZIP CRC, đường dẫn và nguồn OTA của từng ROM. NX-Redux Test 3 đã được người dùng xác nhận; không coi kiểm tra build là thử nghiệm trên Stock/NextUI thật.

Người thực hiện dự án: **Nguyễn Xuân Thông**.
