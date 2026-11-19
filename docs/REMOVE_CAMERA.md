# Loại bỏ camera — bản cập nhật 28/10/2026

## Đã thay đổi trong bộ chạy

- Launcher không kiểm tra hoặc gọi Start-HmiVideo, FFmpeg, MediaMTX, RTSP.
- Prepare-Portable không yêu cầu hoặc copy các công cụ video trước khi biên dịch.
- Giữ mở Factory I/O và scene để mô phỏng PLC; giữ AutoSync, Runtime và nguồn TIA.
- Xóa script video, cấu hình MediaMTX và cặp auto.crt/auto.key chỉ dùng cho công cụ video.
- Không tự sửa nội dung nhị phân màn hình TIA hoặc dữ liệu Runtime đã compile.

## Phần cần làm trong TIA Portal V20

1. Mở dự án TIA gốc. HMI_1 → Screens → màn hình tổng quan cũ.
2. Chọn đối tượng Camera view trong màn hình hoặc danh sách Objects, nhấn Delete. Chỉ xóa camera; giữ Alarm view, PLC tags và các nút khác.
3. Thay ảnh nền trang1 bằng Graphics mới không camera để bỏ nhãn/khung CAMERA đã ghép trong PNG cũ.
4. Kiểm tra Events Loaded/Cleared của screen, Global screen, Scheduled tasks và Scripts: bỏ riêng StartProgram/script chỉ gọi HMI_Video/Start-HmiVideo/FFmpeg/MediaMTX. Giữ tác vụ đăng nhập và cập nhật người dùng.
5. Kiểm tra các màn hình khác không còn Camera view. Không xóa tag vẫn được đối tượng khác dùng.
6. Lưu dự án → Compile HMI → Software (rebuild all) → đợi 0 errors.
7. Đóng Runtime, chờ AutoSync báo SYNC OK hoặc chép TOÀN BỘ Generates sang HMI_Portable/Runtime. Runtime cũ vẫn có thể chứa camera cho đến bước này.
8. Chạy TaoBoChay.cmd để tạo launcher mới, rồi ChayDuAn.exe. Kiểm tra HMI mở được khi không có công cụ video.

## Các file video được dọn

- HMI_Portable/Tools/Start-HmiVideo.ps1, BatLaiCamera.vbs, Launch-HmiVideo.vbs.
- HMI_Portable/Tools/ffmpeg.exe, ffplay.exe, ffprobe.exe, mediamtx.exe, mediamtx.yml.
- HMI_Portable/Tools/auto.crt, auto.key và log của bộ video.
- HMI_Video cũ chỉ phục vụ video; script Windows sao lưu toàn thư mục trước khi dọn.

Không xóa cả Tools vì còn AutoSync.ps1. Không xóa scene Factory I/O, dữ liệu PLCSIM, Generates hoặc Runtime để dọn video.

## Cài gói Windows

Giải nén HMI-NoCamera-Update vào thư mục gốc dự án (cạnh HMI_Portable), đóng TIA/Runtime/PLCSIM, chạy ApDung.cmd. Script sao lưu file sẽ thay/xóa vào LocalAppData/HUST-HMI-NoCamera-Backups, biên dịch launcher mới trước khi dọn công cụ video. Build thất bại thì giữ EXE cũ và chưa dọn video.

Gói không tự thao tác TIA hoặc sửa .ap20/.plf/.fwc. Cần thực hiện các bước TIA ở trên để bỏ camera trong giao diện. Backup để khôi phục, không commit lên GitHub.

## Cập nhật GitHub sau khi chạy thử

```bash
git status
git add -A
git commit -m "Remove camera and video tools from HMI project"
git pull --rebase origin main
git push origin main
```

Nếu conflict, giải quyết trước khi push. Không force push. Pull thay đổi của bot báo cáo trước lần làm việc tiếp theo.
