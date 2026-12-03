# HMI — Phân loại thùng cao/thấp với WinCC Unified

**Nhóm 2 · Cập nhật ngày 03/12/2026 · TIA Portal V20**

Dự án mô phỏng băng tải phân loại hàng theo chiều cao, tích hợp PLC S7-1200, Factory I/O và WinCC Unified. Theo logic hiện tại, **thùng cao sang phải**, **thùng thấp sang trái**.

Giao diện `HMI_2` dùng thiết bị MTP700 Unified Comfort, độ phân giải 800 × 480. Nhóm chạy thử giao diện bằng WinCC Unified PC Runtime trên trình duyệt. `S00_Main` giữ thanh trạng thái, cảnh báo ưu tiên và điều hướng. Sáu trang nội dung mở bên trong `Main_Container` (800 × 312), bắt đầu từ trang Giới thiệu.

## Tiến độ

| Màn hình | Tình trạng |
|---|---|
| `S01_Overview` — Tổng quan | Đã thử Khởi động, Dừng, bộ đếm và Đặt lại. Đặt lại dừng dây chuyền, đưa bộ đếm về 0 và trả scene Factory I/O về trạng thái ban đầu. |
| `S02_Control` — Điều khiển | Đã chạy thử chuyển Tự động/Bằng tay, điều khiển băng tải và cụm nạp/xả/chuyển. Đang kiểm tra độ trễ khoảng 1 giây ở đèn và ô trạng thái băng tải. |
| `S03_Trends` — Đồ thị | Có trang và bố cục. Đã hướng dẫn gắn hai bộ đếm vào đồ thị trực tiếp, chưa xác nhận đồ thị chạy trong mô phỏng. |
| `S04_Alarms` — Cảnh báo | Có trang riêng và vùng cảnh báo ưu tiên dùng chung. Còn hoàn thiện danh sách và thử thao tác xác nhận. |
| `S05_Settings` — Cài đặt | Dùng lại công thức bốn tham số thời gian và giám sát I/O. Chức năng chọn nhánh ra cho từng loại thùng còn trong kế hoạch. |
| `S06_About` — Giới thiệu | Trang mở đầu, có thông tin đề tài và thiết bị. Danh sách thành viên sẽ bổ sung sau. |

Xem [báo cáo tiến độ](README_TIEN_DO.md) để biết mức xác nhận và công việc còn lại. Phản hồi trong quá trình hướng dẫn chưa thay thế biên bản nghiệm thu toàn bộ hệ thống.

## Phần mềm và cấu hình

- Windows, TIA Portal V20 với STEP 7 và WinCC Unified Engineering phù hợp dự án.
- S7-PLCSIM V20; `PLC_1 — CPU 1211C DC/DC/DC`.
- **Factory I/O 2.5.10**: phiên bản người thực hiện đã cài và xác nhận kết nối, vận hành được.
- WinCC Unified PC Runtime V20 Second Edition để chạy thử HMI trên PC.
- Giấy phép phù hợp cho các phần mềm trên; kho mã không cung cấp bộ cài hoặc giấy phép.

Kết nối HMI đang dùng `HMI_Connection_2` tới `PLC_1`; địa chỉ cấu hình PLC `192.168.0.1`, HMI `192.168.0.3`. Máy khác cần đối chiếu cấu hình mạng/mô phỏng thực tế.

## Nội dung kho mã

| Đường dẫn | Nội dung |
|---|---|
| `Nhom2_FactoryIO_Template_S7-1200_V20_Version1/` | Dự án TIA native: `.ap20` và dữ liệu đi kèm |
| `Nhom2_FactoryIO_My Scenes_Version1/` | Scene `Nhom2_IOFactory_Version1.factoryio` |
| `Nhom2_PLCSIMV20_Version1/` | Dữ liệu PLCSIM đi kèm |
| [`HMI_Unified_ScreenWindow_2026-11-27/Backgrounds/`](HMI_Unified_ScreenWindow_2026-11-27/Backgrounds/) | Bảy ảnh nền sạch để nhập vào Graphics của TIA |
| [`HMI_Unified_ScreenWindow_2026-11-27/Docs/`](HMI_Unified_ScreenWindow_2026-11-27/Docs/) | Bố cục, vị trí đối tượng và thay đổi trong bản v4 |
| `HMI_Unified_ScreenWindow_2026-11-27/Guides/` và `Previews/` | Ảnh hướng dẫn đặt đối tượng và ảnh minh họa bố cục |
| `docs/` | Ghi chú và lịch sử các giai đoạn trước |
| `scripts/update_progress.py` | Cập nhật phần lịch sử Git tự động trong báo cáo |

Bộ nền v4 thay cho `HMI_ISA101_Redesign`. Khi dựng màn hình, đối chiếu [ghi chú v4](HMI_Unified_ScreenWindow_2026-11-27/Docs/THAY_DOI_V4.md) và [bảng vị trí đối tượng](HMI_Unified_ScreenWindow_2026-11-27/Docs/Vi_tri_doi_tuong.csv) với cấu hình đã lưu trong TIA.

## Mở và chạy mô phỏng

1. Clone toàn bộ kho mã:

   ```powershell
   git clone https://github.com/duc2605/HMI.git
   ```

2. Trong TIA Portal V20, mở file sau và giữ nguyên thư mục dự án đi kèm:

   ```text
   Nhom2_FactoryIO_Template_S7-1200_V20_Version1/
     Nhom2_FactoryIO_Template_S7-1200_V20_Version1.ap20
   ```

3. Compile `PLC_1`, xử lý lỗi nếu có, mở mô phỏng và nạp vào S7-PLCSIM. Chuyển CPU sang **RUN**. Giữ khối kết nối `MHJ-PLC-Lab-Function-S71200` tại đầu OB1.
4. Mở scene `Nhom2_FactoryIO_My Scenes_Version1/Nhom2_IOFactory_Version1.factoryio` bằng Factory I/O 2.5.10. Chọn driver **Siemens S7-PLCSIM**, model tương ứng S7-1200/PLCSIM V20, rồi **CONNECT**.
5. **Bấm ▶ trên Factory I/O và giữ scene ở Run.** Đây là thao tác khởi động mô phỏng đã chọn; HMI chưa tự bật scene.
6. Compile `HMI_2`, khởi động mô phỏng bằng WinCC Unified PC Runtime và mở địa chỉ WebRH của máy đang chạy Runtime. Mô phỏng dùng cấu hình `HMI_2` sẵn có trong dự án.
7. Từ trang **GIỚI THIỆU**, chuyển sang **01 TỔNG QUAN**. Kiểm tra HMI có dữ liệu PLC, chọn **TỰ ĐỘNG** ở **02 ĐIỀU KHIỂN** nếu đang ở Bằng tay, rồi dùng **KHỞI ĐỘNG** hoặc **DỪNG** trên Tổng quan. Sau khi **ĐẶT LẠI**, dây chuyền chờ lệnh khởi động mới.

`I_Stop (%I1.2)` và `I_EStop (%I1.3)` phải TRUE khi mạch bình thường. `I_FIO_Running (%I1.5)` phản ánh scene đang chạy. Không bỏ liên động hoặc force các đầu vào này để xử lý lỗi kết nối.

## Công thức trên S05 Cài đặt

| Tham số | Đơn vị | Khởi tạo | Giới hạn đang dùng |
|---|---|---|---|
| Trễ nạp thùng | s | 1,0 | 0–5 |
| Giữ chuyển nhánh trái | s | 2,0 | 0,5–5 |
| Giữ chuyển nhánh phải | s | 2,0 | 0,5–5 |
| Timeout chu trình | s | 15,0 | 5–60 |

Khởi tạo là giá trị cấu hình, có thể khác giá trị đang lưu trong Runtime. Các giới hạn trên là lựa chọn cho dự án mô phỏng.

1. Dừng dây chuyền, nhập tham số và nhấn Enter xác nhận từng ô; hoặc mở **CÔNG THỨC**, tạo/chọn bản ghi trong `PS_TransferTiming`.
2. Trong hộp công thức, **Write to PLC** đưa giá trị vào các biến nháp. Đóng hộp rồi bấm **ÁP DỤNG** trên S05 để PLC kiểm tra và đổi tham số đang dùng.
3. PLC kiểm tra `M_Run = FALSE` và cả bốn tham số hợp lệ. Khi thao tác, dừng cả các cơ cấu đang chạy bằng tay. Kiểm tra giá trị **đang dùng** và trạng thái **ĐANG DÙNG / CHỜ ÁP DỤNG** sau khi bấm.
4. Công thức tạo trong Runtime cần **Export/Import** riêng khi chuyển máy. Với công thức cũ chỉ có thời gian giữ hai nhánh, bổ sung trễ nạp và timeout trước khi lưu lại.

Bản giao diện đang hoàn thiện bằng tiếng Việt. Một số nhãn hệ thống trong hộp công thức vẫn theo ngôn ngữ của phiên bản WinCC đang cài.

**Timeout hiện chỉ phát cảnh báo cho giai đoạn nạp/chuyển**; chưa tự dừng máy hoặc giám sát toàn bộ đường đi tới cuối nhánh.

## Lưu và bàn giao

- Lưu dự án bằng TIA trước khi commit. File `.ap20` riêng lẻ không thay thế toàn bộ thư mục dự án.
- Máy nhận cần compile và tạo lại dữ liệu Runtime/chứng chỉ kết nối khi cần. Không đưa chứng chỉ riêng, file khóa và backup cục bộ vào Git.
- Nhập ảnh nền vào Graphics của dự án; PNG gốc trong repo phục vụ chỉnh sửa/tái tạo.
- Chưa xác nhận chạy trên máy thứ hai hoặc PLC/HMI vật lý. Cần kiểm tra lại kết nối, phân quyền và toàn bộ chuỗi vận hành trước bàn giao.
- Workflow GitHub chỉ cập nhật lịch sử commit trong báo cáo; không tự compile TIA hoặc nghiệm thu chức năng.
