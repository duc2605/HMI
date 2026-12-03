# Tài liệu kỹ thuật hệ thống băng tải phân loại thùng cao/thấp (`Engineering_Docs`)

Bộ tài liệu kỹ thuật tham chiếu cho dự án **Mô phỏng băng tải phân loại thùng hàng theo chiều cao sử dụng PLC S7-1200, Factory I/O và WinCC Unified** (Nhóm 2, cập nhật ngày 03/12/2026).

## 1. Tổng quan dự án

Hệ thống mô phỏng dây chuyền băng tải phân loại tự động hai nhánh dựa trên chiều cao của thùng hàng đặt trên pallet:

- **Quy ước phân loại hiện tại:** Thùng cao chuyển sang **nhánh phải** (`Count_Right`, `%MW22`); thùng thấp chuyển sang **nhánh trái** (`Count_Left`, `%MW20`).
- **Chế độ vận hành:** Hỗ trợ chế độ Tự động (`Auto`), chế độ Bằng tay (`Manual`) có điều kiện cho phép `ManualPermit`, cài đặt công thức thời gian qua `Parameter Set`, theo dõi cảnh báo `AlarmWord` và đặt lại toàn hệ thống (`RESET`) đồng bộ với scene Factory I/O.
- **Kế hoạch mở rộng bản v4:** Cho phép chọn độc lập hướng ra (nhánh trái hoặc nhánh phải) cho từng loại thùng trên `S05_Settings`, hiển thị nhãn nhánh động trên `S01_Overview` và đếm sản lượng theo loại thùng thay vì theo nhánh vật lý.

## 2. Kiến trúc và ngăn xếp phần cứng/phần mềm

Luồng kết nối mô phỏng: **Factory I/O 2.5.10 <-> Siemens S7-PLCSIM V20 <-> PLC S7-1200 mô phỏng <-> WinCC Unified PC Runtime**.

| Thành phần | Cấu hình / Phiên bản | Ghi chú |
|---|---|---|
| Công cụ kỹ thuật | TIA Portal V20 (STEP 7 và WinCC Unified Engineering) | Dự án `Nhom2_FactoryIO_Template_S7-1200_V20_Version1.ap20` |
| PLC mô phỏng | `PLC_1` (`CPU 1211C DC/DC/DC`), S7-PLCSIM V20 | Địa chỉ cấu hình `192.168.0.1`, giữ `MHJ-PLC-Lab-Function-S71200` đầu `OB1` |
| HMI cấu hình | `HMI_2` (`MTP700 Unified Comfort`, 800 x 480) | Địa chỉ cấu hình `192.168.0.3`, kết nối `HMI_Connection_2` |
| Runtime chạy thử | WinCC Unified PC Runtime V20 Second Edition | Truy cập qua WebRH trên trình duyệt Edge |
| Mô hình hiện trường | Factory I/O 2.5.10 | Scene `Nhom2_IOFactory_Version1.factoryio`, driver `Siemens S7-PLCSIM` |

## 3. Tóm tắt tiến độ hiện tại

Theo báo cáo tiến độ ngày 03/12/2026 ([`README_TIEN_DO.md`](../README_TIEN_DO.md)):

- **Đã thử nghiệm vận hành:** Khung `S00_Main` nạp 6 trang con vào `Main_Container`; `S01_Overview` (Khởi động, Dừng, Đếm, Đặt lại dây chuyền và trả scene Factory I/O); `S02_Control` (chuyển Tự động/Bằng tay, điều khiển 3 băng tải và 4 cơ cấu giữ); công thức 4 tham số thời gian (`DelayLoad`, `DelayLeft`, `DelayRight`, `CycleTimeout`) và giám sát 7 DI / 7 DQ trên `S05_Settings`.
- **Đang tiếp tục hoàn thiện và kiểm tra:** Xác định nguyên nhân độ trễ hiển thị khoảng 1 giây ở đèn và ô trạng thái băng tải trên `S02_Control`; xác nhận đồ thị chạy thực tế trên `S03_Trends`; hoàn thiện danh sách và thử nghiệm xác nhận cảnh báo trên `S04_Alarms`; bổ sung danh sách thành viên trên `S06_About`; triển khai logic PLC cho tính năng đảo hướng và đếm theo loại thùng bản v4.

## 4. Quy ước nhãn trạng thái (`Status`)

Mọi bảng tra cứu, file CSV và phân tích kỹ thuật trong thư mục `Engineering_Docs/` sử dụng thống nhất 4 nhãn trạng thái sau để phân biệt rõ phần đã xác nhận với phần đề xuất:

| Nhãn `Status` | Ý nghĩa |
|---|---|
| `Verified` | Đã xác nhận tồn tại và hoạt động trong dự án TIA Portal V20, chương trình PLC/HMI hoặc kết quả chạy thử hiện tại. |
| `Observed_Scene` | Hành vi hoặc cấu hình quan sát trực tiếp trong file scene `Nhom2_IOFactory_Version1.factoryio` (ví dụ: `Emitter`/`Remover` đang Force TRUE, `I_Start` đang có `ShortCircuit=True`). |
| `Proposed_V4` | Thuộc thiết kế mở rộng bản v4 (chọn hướng ra theo loại thùng, nhãn nhánh động, đếm theo loại thùng), chưa nạp vào PLC native. |
| `Proposed_Fault` | Đề xuất mở rộng cơ chế chẩn đoán lỗi, bảo vệ liên động và ánh xạ `AlarmWord` (Bits 2 đến 15), chưa triển khai trong PLC hiện tại. |

## 5. Mục lục tài liệu kỹ thuật

| Thư mục | Tài liệu chính | Nội dung |
|---|---|---|
| `01_PLC_Tags/` | [`01_PLC_Tags/README.md`](01_PLC_Tags/README.md) | Bảng địa chỉ I/O vật lý (`%I`, `%Q`), vùng nhớ `%M`, bộ đếm `%MW` và cấu trúc khối dữ liệu `DB_HMI`. |
| `02_HMI_Tags/` | [`02_HMI_Tags/README.md`](02_HMI_Tags/README.md) | Danh mục HMI tags, kết nối `HMI_Connection_2`, Parameter set `PS_TransferTiming` và text list. |
| `03_PLC_Functions/` | [`03_PLC_Functions/README.md`](03_PLC_Functions/README.md) | Kiến trúc chương trình PLC (`OB1`, `FC_ResetSystem`, `FC_ModeSelect`, `FC_ManualEntry`, `FC_ApplyRecipe`, `FB_CycleTiming`) và lưu đồ điều khiển. |
| `04_Fault_Analysis/` | [`04_Fault_Analysis/README.md`](04_Fault_Analysis/README.md), [`fault_matrix.csv`](04_Fault_Analysis/fault_matrix.csv) | Phân tích 4 nhóm lỗi kỹ thuật, bảng ánh xạ `AlarmWord` 16-bit, hướng dẫn tiêm lỗi trong Factory I/O và ma trận lỗi đầy đủ. |
| `05_Operation_Guide/` | [`05_Operation_Guide/README.md`](05_Operation_Guide/README.md) | Sổ tay vận hành chuẩn (SOP): thứ tự khởi động, điều hướng 6 màn hình, vận hành Auto/Manual, công thức, cảnh báo, RESET, khôi phục sự cố và checklist. |

## 6. Tài liệu nguồn đối chiếu trong kho mã

- [`README.md`](../README.md): Tổng quan kho mã và hướng dẫn mở dự án.
- [`README_TIEN_DO.md`](../README_TIEN_DO.md): Báo cáo tiến độ, mức xác nhận và danh sách công việc còn lại.
- [`THAY_DOI_V4.md`](../HMI_Unified_ScreenWindow_2026-11-27/Docs/THAY_DOI_V4.md): Đặc tả thiết kế bản v4 về loại thùng, hướng ra và bố cục HMI.
- [`HUONG_DAN_TIA.md`](../HMI_Unified_ScreenWindow_2026-11-27/HUONG_DAN_TIA.md): Hướng dẫn cấu trúc 7 màn hình, `Screen window` và điều hướng `Main_Container`.
