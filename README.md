# HMI phân loại thùng cao/thấp

Đồ án Nhóm 2 mô phỏng dây chuyền băng tải đưa **thùng thấp sang trái**, **thùng cao sang phải**. PLC S7-1200 điều khiển mô hình Factory I/O. Người vận hành dùng WinCC Unified để chạy, dừng, đặt lại dây chuyền và theo dõi sản lượng.

[Chạy mô phỏng](#chạy-mô-phỏng) · [Màn hình và tiến độ](#màn-hình-và-tiến-độ) · [Tài liệu dự án](#tài-liệu-dự-án)

<img src="assets/readme/luong-phan-loai.svg" width="100%" alt="Băng tải đầu vào đưa thùng tới cụm nạp và chuyển hướng. Thùng thấp đi sang trái, thùng cao đi sang phải.">

## Giao diện HMI

<a href="HMI_Unified_ScreenWindow_2026-11-27/Previews/S01_Overview_v4_MINH_HOA.png"><img src="HMI_Unified_ScreenWindow_2026-11-27/Previews/S01_Overview_v4_MINH_HOA.png" width="100%" alt="Bố cục trang Tổng quan với sơ đồ băng tải chữ T, đèn cảm biến, các nút vận hành và bảng sản lượng."></a>

*Bản minh họa thiết kế v4 của trang Tổng quan. Số liệu trên ảnh dùng để minh họa bố cục.*

[Điều khiển bằng tay](HMI_Unified_ScreenWindow_2026-11-27/Previews/S02_Control_v4_MINH_HOA.png) · [Cảnh báo](HMI_Unified_ScreenWindow_2026-11-27/Previews/S04_Alarms_v4_MINH_HOA.png) · [Cài đặt](HMI_Unified_ScreenWindow_2026-11-27/Previews/S05_Settings_v4_MINH_HOA.png)

## Kiến trúc mô phỏng

- **Factory I/O** mô phỏng cảm biến và cơ cấu chấp hành, trao đổi tín hiệu I/O với `PLC_1` qua driver **Siemens S7-PLCSIM**.
- **S7-PLCSIM** chạy logic S7-1200 trên CPU mô phỏng. PLC phân loại theo cảm biến chiều cao và đếm tại cuối nhánh vật lý.
- **WinCC Unified** đọc trạng thái và gửi lệnh qua `HMI_Connection_2`. Thiết bị cấu hình là `HMI_2` (MTP700 Unified Comfort, 800 × 480). Nhóm chạy thử giao diện bằng PC Runtime qua WebRH.

`S00_Main` giữ thanh trạng thái, cảnh báo ưu tiên và điều hướng. Sáu trang nội dung dùng chung `Main_Container` (800 × 312), mở đầu ở trang **Giới thiệu**.

<details>
<summary>Xem ảnh mô hình Factory I/O</summary>

<img src="assets/readme/factory-io-scene.png" width="192" alt="Mô hình Factory I/O nhìn từ đầu băng tải nạp, với hai nhánh ra trái và phải.">

*Ảnh thu nhỏ được lưu trong file scene.*

</details>

## Chạy mô phỏng

Trên Windows, chuẩn bị **TIA Portal V20** (STEP 7 và WinCC Unified Engineering), **S7-PLCSIM V20**, **Factory I/O 2.5.10** và **WinCC Unified PC Runtime V20 Second Edition** cùng giấy phép phù hợp. Đây là cấu hình nhóm đã dùng để chạy thử.

1. Clone toàn bộ kho và mở [dự án TIA Portal V20][tia-project]. Giữ nguyên thư mục đi kèm file `.ap20`.

   ```powershell
   git clone https://github.com/macminhtuan131/HMI_Project.git
   ```

2. Biên dịch `PLC_1` (CPU 1211C DC/DC/DC), nạp vào S7-PLCSIM rồi chuyển CPU sang **RUN**. Giữ khối `MHJ-PLC-Lab-Function-S71200` ở đầu `OB1`.
3. Mở [scene Factory I/O][factory-scene]. Chọn driver **Siemens S7-PLCSIM** cho S7-1200/PLCSIM V20, bấm **CONNECT**, rồi bấm **▶** và giữ scene ở **Run**. Khởi chạy scene trực tiếp từ Factory I/O.
4. Biên dịch `HMI_2`, khởi động WinCC Unified PC Runtime và mở địa chỉ WebRH của máy chạy Runtime. Nếu mất kết nối, đối chiếu `HMI_Connection_2` và địa chỉ cấu hình của PLC (`192.168.0.1`) và HMI (`192.168.0.3`) với môi trường mô phỏng.
5. Từ **Giới thiệu**, mở **Tổng quan** và kiểm tra có dữ liệu PLC. Nếu đang ở chế độ Bằng tay, vào **Điều khiển** để chọn **Tự động**, sau đó về **Tổng quan** và bấm **Khởi động**.

**Kết quả cần thấy.** Thùng đi đúng nhánh và bộ đếm tương ứng tăng sau khi thùng qua cảm biến cuối nhánh. Bấm **Đặt lại** để dừng dây chuyền, đưa bộ đếm về 0 và trả scene về trạng thái ban đầu. Dây chuyền chờ lệnh khởi động mới.

> Khi kiểm tra điều kiện chạy, `I_Stop (%I1.2)` và `I_EStop (%I1.3)` ở mức TRUE khi mạch bình thường. `I_FIO_Running (%I1.5)` phản ánh trạng thái Run của scene. Giữ nguyên các liên động và kiểm tra kết nối tại nguồn tín hiệu.

## Màn hình và tiến độ

| Màn hình | Kết quả ghi nhận |
| --- | --- |
| **S01 · Tổng quan** | Đã thử Khởi động, Dừng, Đặt lại scene và bộ đếm theo nhánh. |
| **S02 · Điều khiển** | Đã thử chuyển chế độ, điều khiển ba băng tải và các cơ cấu nạp/xả/chuyển. Cần kiểm tra độ trễ khoảng 1 giây ở đèn và ô trạng thái. |
| **S03 · Đồ thị** | Có bố cục và hướng dẫn gắn hai bộ đếm. Đồ thị trên Runtime còn chờ xác nhận. |
| **S04 · Cảnh báo** | Có trang riêng và cảnh báo ưu tiên trên khung chung. Danh sách và thao tác xác nhận còn cần hoàn thiện. |
| **S05 · Cài đặt** | Dùng lại công thức bốn tham số và giám sát I/O. Cần thử lại công thức trên S05. Đổi hướng ra theo loại thùng thuộc thiết kế v4. |
| **S06 · Giới thiệu** | Trang mở đầu của Runtime, giới thiệu đề tài và thiết bị. |

Các lượt chạy được ghi nhận trên máy phát triển. Việc kiểm tra trên máy thứ hai và trên PLC/HMI vật lý còn bỏ ngỏ. Xem [báo cáo tiến độ](README_TIEN_DO.md) để tra kết quả từng lượt thử. Workflow GitHub chỉ cập nhật lịch sử commit trong báo cáo.

## Công thức thời gian

| Tham số | Giá trị khởi tạo | Giới hạn |
| --- | ---: | ---: |
| Trễ nạp thùng | 1,0 s | 0–5 s |
| Giữ chuyển trái | 2,0 s | 0,5–5 s |
| Giữ chuyển phải | 2,0 s | 0,5–5 s |
| Timeout nạp/chuyển | 15,0 s | 5–60 s |

Dừng dây chuyền và các cơ cấu chạy tay trước khi sửa tham số. Trên **S05 · Cài đặt**, nhập giá trị rồi nhấn **Enter** ở từng ô. Nếu dùng bản ghi đã lưu, mở **Công thức** (`PS_TransferTiming`) và chọn **Write to PLC** để ghi bản nháp. Bấm **Áp dụng** để PLC kiểm tra cả bốn giá trị khi tự động đã dừng, sau đó đối chiếu giá trị **Đang dùng**. Khi chuyển máy, dùng **Export/Import** để chuyển bản ghi công thức đã tạo trong Runtime.

Timeout giám sát giai đoạn nạp/chuyển. Khi quá thời gian, PLC phát cảnh báo và giữ nguyên trạng thái vận hành.

## Tài liệu dự án

| Tài nguyên | Dùng để |
| --- | --- |
| [Dự án TIA Portal][tia-project] | Mở cấu hình PLC/HMI và biên dịch trong TIA Portal V20. |
| [Scene Factory I/O][factory-scene] · [Dữ liệu S7-PLCSIM](Nhom2_PLCSIMV20_Version1/) | Mở mô hình băng tải và tra cấu hình mô phỏng đi kèm. |
| [Hướng dẫn dựng HMI][hmi-guide] · [Ảnh nền](HMI_Unified_ScreenWindow_2026-11-27/Backgrounds/) | Tái tạo khung, sáu trang con và điều hướng trong WinCC Unified. |
| [Thiết kế v4][v4-notes] · [Vị trí đối tượng](HMI_Unified_ScreenWindow_2026-11-27/Docs/Vi_tri_doi_tuong.csv) | Tra bố cục và đặc tả đổi nhánh ra, nhãn động và bộ đếm theo loại thùng. |
| [Báo cáo tiến độ](README_TIEN_DO.md) | Tra I/O, logic PLC, lỗi đã ghi nhận và các lượt thử còn lại. |

[tia-project]: Nhom2_FactoryIO_Template_S7-1200_V20_Version1/Nhom2_FactoryIO_Template_S7-1200_V20_Version1.ap20
[factory-scene]: Nhom2_FactoryIO_My%20Scenes_Version1/Nhom2_IOFactory_Version1.factoryio
[hmi-guide]: HMI_Unified_ScreenWindow_2026-11-27/HUONG_DAN_TIA.md
[v4-notes]: HMI_Unified_ScreenWindow_2026-11-27/Docs/THAY_DOI_V4.md
