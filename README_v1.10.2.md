# NXT Retro Music v1.10.2

## v1.10.2 — Spotify QR client library

- QR now selects authenticated client-library services directly; it does not call the developer Web API with the playback token. This mode requires no user-created Client ID, Redirect URI or PC JSON file. Existing approved QR credentials can be reused; reconnect the account after updating.
- Implemented client-protocol routes: profile name, library playlists, playlist tracks, liked songs, saved albums, album tracks, artist discography, favorite check/add/remove and track-context search. Spotify still decides authentication, account eligibility, content availability and request cooldowns.
- **Search scope:** artist/album results are derived from matching tracks; playlist search checks names in your own library. These are not equivalent to complete global artist/album/playlist search. Explicit PC OAuth login retains the previous developer Web API option.
- Load bounded pages and metadata batches, with about 2 MiB of serialized session-cache budgets. No continuous library polling, full-library startup scan, client-ID rotation or automatic Web API fallback after denial. Empty filtered pages require R1 to continue; the UI does not silently scan the rest of the library.
- Preserve v1.10.1 Back behavior: B in Now Playing returns to the main menu. At the main menu, playing asks background/close; paused/stopped closes the app. Preserve online audio buffering, themes/fonts/artwork, outputs/DSD/DSP, translations/cache, profiles, CPU/LED controls and the three existing official OTA sources.

### Tiếng Việt

- QR chuyển sang dịch vụ thư viện của chính phiên đã xác thực. Chế độ này không cần tự tạo ID/URI hay chép JSON PC. Sau khi cập nhật, vào Spotify → Tài khoản → Kết nối lại; nếu cần thì quét QR lại.
- Đã triển khai đọc playlist, bài trong playlist, bài đã thích, album đã lưu, bài trong album, album của nghệ sĩ và kiểm tra/thêm/bỏ yêu thích. Đây là bản thử giao thức chưa chính thức: cần kiểm tra trên máy với tài khoản Spotify Premium thật.
- **Tìm kiếm:** tìm bài qua ngữ cảnh Spotify; nghệ sĩ/album lấy từ các bài khớp. Tìm playlist trong thư viện cá nhân, không tìm playlist công khai toàn Spotify. Đăng nhập PC nâng cao vẫn giữ đường Web API cũ.
- Danh sách tải theo trang, thông tin bài/album lấy theo nhóm và cache phiên nhỏ. Khi trang đã lọc chưa có mục phù hợp, bấm R1 để tiếp tục; không tự quét hết thư viện. Giữ hình ảnh/font/theme và bộ đệm âm thanh v1.10.1.
- B ở Đang phát luôn về menu chính; B tại menu chính hỏi nghe nền/thoát khi đang phát, còn pause/dừng thì thoát hẳn.

**Device test required:** no real Spotify account, physical TrimUI, native-protocol live library response, FPS, thermal or battery measurement was available during development. Compilation and mocked protocol tests are not live playback/library verification. Service cooldowns and permission denials remain errors. The three live OTA feeds have not been replaced by this build.

## Build / package

See docs/HUONG_DAN_NXT_Retro_Music_v1.10.2.md. Choose the installer/OTA kit matching Stock, NextUI or NX Redux. The unified source release ZIP contains the newly compiled frontend/helper outputs. In a git checkout with baseline binary snapshots, first build the Spotify helper with tools/build-spotify.sh, then run python3 tools/build-release.py. The SDK and dependency versions are pinned.
