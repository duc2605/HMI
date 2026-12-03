# HMI băng tải phân loại thùng

Đồ án Nhóm 2 mô phỏng một dây chuyền phân loại thùng theo chiều cao. **Thùng thấp rẽ trái, thùng cao rẽ phải.** PLC S7-1200 xử lý tín hiệu cảm biến và điều khiển băng tải. Trên WinCC Unified, người vận hành có thể khởi động, dừng, đặt lại dây chuyền và theo dõi số thùng qua từng nhánh.

[**Xem giao diện HMI**](#giao-diện-hmi) · [**Chạy mô phỏng**](#chạy-mô-phỏng) · [**Tài liệu kỹ thuật**](#tài-liệu-kỹ-thuật)

<a href="HMI_Unified_ScreenWindow_2026-11-27/Previews/S01_Overview_v4_MINH_HOA.png"><img src="HMI_Unified_ScreenWindow_2026-11-27/Previews/S01_Overview_v4_MINH_HOA.png" width="100%" alt="Màn hình Tổng quan với sơ đồ băng tải chữ T, nút Khởi động, Dừng, Reset và bảng sản lượng."></a>

*Bản xem trước trang Tổng quan. Số liệu trong ảnh dùng để minh họa bố cục.*

## Một thùng đi qua dây chuyền thế nào?

<img src="assets/readme/luong-phan-loai.svg" width="100%" alt="Băng tải đưa thùng tới cụm đo và chuyển hướng. Thùng thấp đi nhánh trái, thùng cao đi nhánh phải.">

Băng tải đầu vào đưa thùng tới cụm nạp và đo chiều cao. PLC chọn nhánh theo tín hiệu cảm biến, rồi tăng bộ đếm khi thùng qua cảm biến cuối nhánh. Khi bấm **Đặt lại**, dây chuyền dừng, hai bộ đếm về 0 và mô hình trở lại trạng thái ban đầu.

## Ba phần của mô hình

<img src="assets/readme/he-thong-mo-phong.svg" width="100%" alt="Factory I/O trao đổi cảm biến và đầu ra với S7-1200 chạy trong PLCSIM. WinCC Unified gửi lệnh và đọc trạng thái từ PLC.">

- **Factory I/O** mô phỏng băng tải, cảm biến và cơ cấu chuyển hướng. Driver Siemens S7-PLCSIM nối scene với PLC mô phỏng.
- **PLC S7-1200** chạy trong S7-PLCSIM, xử lý phân loại, liên động điều khiển, bộ đếm và thời gian nạp/chuyển.
- **WinCC Unified** hiển thị trạng thái và gửi lệnh qua `HMI_Connection_2`. Giao diện được thiết kế cho MTP700 Unified Comfort (800 × 480) và chạy thử bằng PC Runtime qua WebRH.

## Giao diện HMI

| [Điều khiển](HMI_Unified_ScreenWindow_2026-11-27/Previews/S02_Control_v4_MINH_HOA.png) | [Cài đặt](HMI_Unified_ScreenWindow_2026-11-27/Previews/S05_Settings_v4_MINH_HOA.png) |
| --- | --- |
| <a href="HMI_Unified_ScreenWindow_2026-11-27/Previews/S02_Control_v4_MINH_HOA.png"><img src="HMI_Unified_ScreenWindow_2026-11-27/Previews/S02_Control_v4_MINH_HOA.png" alt="Xem bản thiết kế trang Điều khiển."></a> | <a href="HMI_Unified_ScreenWindow_2026-11-27/Previews/S05_Settings_v4_MINH_HOA.png"><img src="HMI_Unified_ScreenWindow_2026-11-27/Previews/S05_Settings_v4_MINH_HOA.png" alt="Xem bản thiết kế trang Cài đặt."></a> |
| Chuyển giữa Tự động và Bằng tay, chạy nhấp từng băng tải và giữ nút để nạp, xả hoặc chuyển hướng. | Xem tín hiệu I/O và chỉnh bốn thời gian nạp, giữ chuyển trái, giữ chuyển phải và timeout. |

*Bấm vào ảnh để xem kích thước đầy đủ. Bản thiết kế Cài đặt có mục đổi nhánh ra. Logic hiện tại dùng nhánh cố định theo chiều cao.*

## Chạy mô phỏng

Trên Windows, nhóm dùng **TIA Portal V20**, **S7-PLCSIM V20**, **Factory I/O 2.5.10** và **WinCC Unified PC Runtime V20 Second Edition**.

1. Clone kho và mở [dự án TIA Portal V20][tia]. Giữ nguyên thư mục đi kèm file `.ap20`.

   ```powershell
   git clone https://github.com/macminhtuan131/HMI_Project.git
   ```

2. Biên dịch `PLC_1`, nạp vào S7-PLCSIM và chuyển CPU sang **RUN**.
3. Mở [scene Factory I/O][scene], chọn driver **Siemens S7-PLCSIM**, bấm **CONNECT** rồi bấm **▶** để chạy scene.
4. Biên dịch `HMI_2`, khởi động PC Runtime và mở WebRH. Vào **Điều khiển** để chọn **Tự động**, rồi về **Tổng quan** và bấm **Khởi động**.

Thử chạy một thùng mỗi loại. Trên **Tổng quan**, đợi thùng qua cảm biến cuối nhánh rồi kiểm tra bộ đếm tương ứng tăng. Xem thêm [hướng dẫn vận hành](Engineering_Docs/05_Operation_Guide/README.md).

## Tài liệu kỹ thuật

- [Tài liệu PLC, HMI và I/O](Engineering_Docs/README.md)
- [Hướng dẫn dựng màn hình WinCC Unified](HMI_Unified_ScreenWindow_2026-11-27/HUONG_DAN_TIA.md)
- [Báo cáo tiến độ và các lượt thử](README_TIEN_DO.md)

[tia]: Nhom2_FactoryIO_Template_S7-1200_V20_Version1/Nhom2_FactoryIO_Template_S7-1200_V20_Version1.ap20
[scene]: Nhom2_FactoryIO_My%20Scenes_Version1/Nhom2_IOFactory_Version1.factoryio
