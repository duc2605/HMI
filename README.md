# HMI — Phân loại thùng cao/thấp với WinCC Unified

**Nhóm 2 · Cập nhật ngày 19/11/2026 · TIA Portal V20**

Dự án mô phỏng băng tải phân loại hàng theo chiều cao, tích hợp PLC S7-1200, Factory I/O và WinCC Unified. Theo logic hiện tại, **thùng cao sang phải**, **thùng thấp sang trái**.

Giao diện đang phát triển là `HMI_2 — MTP700 Unified Comfort`, 800 × 480, chạy thử bằng WinCC Unified PC Runtime trên trình duyệt. `HMI_1 — TP900 Comfort` được giữ để tham khảo. Phương án camera, Runtime Advanced và launcher `HMI_Portable` thuộc giai đoạn cũ, đã bỏ khỏi quy trình hiện tại.

## Tiến độ

| Màn hình | Tình trạng |
|---|---|
| `S01_Overview` — Tổng quan | Đã chạy thử trạng thái PLC, Start/Stop, cảm biến, bộ đếm, mục tiêu và cảnh báo ưu tiên trên máy phát triển |
| `S02_RecipeIO` — Công thức & I/O | Đã triển khai bốn tham số thời gian, công thức, áp dụng qua PLC, trạng thái đang dùng/chờ áp dụng và giám sát DI/DQ; người thực hiện đã xác nhận tiếp tục |
| `S03_Manual` — Bằng tay | Đã có màn hình; vừa hướng dẫn chuyển Auto/Manual, chưa xác nhận triển khai và chạy thử |
| `S04_StatsAlarm` — Thống kê & cảnh báo | Đã có màn hình; chức năng chi tiết còn cần hoàn thiện |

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
| `HMI_ISA101_Redesign/Graphics/` | Bốn ảnh nền sạch 800 × 480 để nhập vào TIA |
| `HMI_ISA101_Redesign/Preview/` | Ảnh thiết kế có dữ liệu minh họa, không dùng làm nền hoặc bằng chứng chạy thử |
| `HMI_ISA101_Redesign/Docs/` | Bảng màu, bố cục, Properties và tag đề xuất ban đầu |
| `docs/` | Ghi chú và lịch sử các giai đoạn trước |
| `scripts/update_progress.py` | Cập nhật phần lịch sử Git tự động trong báo cáo |

Các ghi chú ngày 04–07/11 và bảng thiết kế ban đầu còn nội dung cũ. Khi có khác biệt về tiến độ, cao/thấp hoặc nền tảng Runtime, ưu tiên hai README ngày 19/11 và cấu hình thực tế trong TIA.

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
6. Compile `HMI_2`, khởi động simulation bằng WinCC Unified PC Runtime và mở WebRH. Máy phát triển dùng `https://desktop-6mvc4r4/WebRH`; không dùng nguyên tên máy này trên máy khác.
7. Kiểm tra HMI có dữ liệu PLC, Stop/dừng khẩn ở trạng thái bình thường, rồi bấm **KHỞI ĐỘNG** trên S01. Dùng **DỪNG** trên HMI để dừng dây chuyền; khi kết thúc mô phỏng mới dừng scene.

`I_Stop (%I1.2)` và `I_EStop (%I1.3)` phải TRUE khi mạch bình thường. `I_FIO_Running (%I1.5)` phản ánh scene đang chạy. Không bỏ liên động hoặc force các đầu vào này để xử lý lỗi kết nối.

## Công thức trên S02

| Tham số | Đơn vị | Khởi tạo | Giới hạn đang dùng |
|---|---|---|---|
| Trễ nạp thùng | s | 1,0 | 0–5 |
| Giữ chuyển nhánh trái | s | 2,0 | 0,5–5 |
| Giữ chuyển nhánh phải | s | 2,0 | 0,5–5 |
| Timeout chu trình | s | 15,0 | 5–60 |

Khởi tạo là giá trị cấu hình, có thể khác giá trị đang lưu trong Runtime. Các giới hạn trên là lựa chọn cho dự án mô phỏng.

1. Dừng dây chuyền, nhập tham số và nhấn Enter xác nhận từng ô; hoặc mở **CÔNG THỨC**, tạo/chọn bản ghi trong `PS_TransferTiming`.
2. Trong hộp công thức, **Write to PLC** đưa giá trị vào các biến nháp. Đóng hộp rồi bấm **ÁP DỤNG** trên S02 để PLC kiểm tra và đổi tham số đang dùng.
3. PLC chỉ chấp nhận khi tự động đang dừng và cả bốn tham số hợp lệ. Kiểm tra giá trị **đang dùng** và trạng thái **ĐANG DÙNG / CHỜ ÁP DỤNG** sau thao tác.
4. Công thức tạo trong Runtime cần **Export/Import** riêng khi chuyển máy; không giả định bản ghi tự đi theo commit hoặc file TIA. Kiểm tra, bổ sung hai tham số mới và lưu lại các công thức tạo lúc chỉ có trái/phải.

Một số nhãn hệ thống của Parameter set control còn tiếng Đức/Anh trên phiên bản đang cài; hướng dẫn và tên tham số dùng tiếng Việt. Không yêu cầu nâng cấp chỉ để đổi các nhãn này.

**Timeout hiện chỉ phát cảnh báo cho giai đoạn nạp/chuyển**; chưa tự dừng máy hoặc giám sát toàn bộ đường đi tới cuối nhánh.

## Lưu và bàn giao

- Lưu dự án bằng TIA trước khi commit. File `.ap20` riêng lẻ không thay thế toàn bộ thư mục dự án.
- Máy nhận cần compile và tạo lại dữ liệu Runtime/chứng chỉ kết nối khi cần. Không đưa chứng chỉ riêng, file khóa và backup cục bộ vào Git.
- Nhập ảnh nền vào Graphics của dự án; PNG gốc trong repo phục vụ chỉnh sửa/tái tạo.
- Chưa xác nhận chạy trên máy thứ hai hoặc PLC/HMI vật lý. Cần kiểm tra lại kết nối, phân quyền và toàn bộ chuỗi vận hành trước bàn giao.
- Workflow GitHub chỉ cập nhật lịch sử commit trong báo cáo; không tự compile TIA hoặc nghiệm thu chức năng.
