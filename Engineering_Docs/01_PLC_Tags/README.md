# Tài liệu PLC Tags và Ánh xạ I/O (S7-1200 & Factory I/O)

Tài liệu này mô tả hệ thống biến PLC (`PLC_1`, CPU 1211C DC/DC/DC, S7-PLCSIM V20), cấu trúc khối dữ liệu giao tiếp `DB_HMI`, và bảng ánh xạ chi tiết giữa driver `SiemensS7PLCSIM` trong Factory I/O 2.5.10 với các địa chỉ vùng nhớ PLC.

## Tài liệu dữ liệu kèm theo

- [plc_tags.csv](plc_tags.csv) chứa danh mục đầy đủ các tag `%I`, `%Q`, `%M`, `%MW` và `%QW` (định dạng UTF-8 BOM mở trực tiếp bằng Excel).
- [db_hmi_tags.csv](db_hmi_tags.csv) liệt kê toàn bộ trường dữ liệu trong khối `DB_HMI` kèm giá trị khởi tạo, giới hạn và trạng thái xác nhận.
- [io_mapping.json](io_mapping.json) lưu cấu trúc ánh xạ máy đọc được giữa Factory I/O, PLCSIM, PLC tag và HMI tag.

## Quy ước trạng thái (`Status`)

| Trạng thái | Ý nghĩa |
|---|---|
| `Verified` | Đã đối chiếu trực tiếp từ `Instance_1_Tags.JSON`, [báo cáo tiến độ](../../README_TIEN_DO.md) hoặc chương trình đang chạy thử. |
| `Observed_Scene` | Quan sát trực tiếp trong file scene `Nhom2_IOFactory_Version1.factoryio` nhưng chưa khai báo trong `Instance_1_Tags.JSON`. |
| `Proposed_V4` | Đề xuất mở rộng cho bản v4 (chọn nhánh ra độc lập và đếm theo loại thùng). |
| `Proposed_Fault` | Đề xuất mở rộng phục vụ giám sát lỗi cảm biến, kẹt kiện và mất kết nối HMI. |

> [!WARNING]
> **Ghi nhận thực tế từ file scene `Nhom2_IOFactory_Version1.factoryio`:**
> 1. Điểm đầu vào `Start` (`BitInput8`, địa chỉ `%I1.0`, tag `I_Start`) đang bị cấu hình `ShortCircuit="True"`, `UseForcedValue="True"`, `ForcedValue="True"`. Điều này khiến `I_Start` luôn ở mức `TRUE` khi chạy scene và giải thích nguyên nhân chương trình OB1 phải tách riêng hai bộ bắt cạnh `R_TRIG` cho `I_Start` vật lý và `DB_HMI.Cmd_Start`.
> 2. Điểm `NumericOutput0` tên `Counter` (`IntOutput`) được ánh xạ trong driver `SiemensS7PLCSIM` tại `NumericOutputOffset="30"` với thuộc tính `UseWords="True"` (tương ứng địa chỉ `%QW30`, ghi nhận trạng thái `Observed_Scene`), nhưng chưa có tag tương ứng trong `Instance_1_Tags.JSON`.
> 3. Ba cơ cấu `Emitter`, `Remover left` và `Remover right` không ánh xạ vào driver PLCSIM mà được đặt `UseForcedValue="True"`, `ForcedValue="True"` cố định trong scene.

## 1. Bảng đầu vào số (`%I0.0..%I1.5`)

Driver `SiemensS7PLCSIM` cấu hình `BitInputCount = 14`, `BitInputOffset = 0`, `InstanceName = factoryio`.

| Địa chỉ | PLC Tag | Kiểu | Điểm Factory I/O | Trạng thái | Chức năng |
|---|---|---|---|---|---|
| `%I0.0` | `S_High` | Bool | `BitInput0: High sensor` | Verified | Cảm biến phát hiện thùng cao trên băng tải đầu vào. |
| `%I0.1` | `S_Low` | Bool | `BitInput1: Low sensor` | Verified | Cảm biến phát hiện thùng thấp (thùng cao có thể tác động cả `S_High` và `S_Low`). |
| `%I0.2` | `S_Pallet` | Bool | `BitInput2: Pallet sensor` | Verified | Cảm biến phát hiện pallet tới đầu bàn nạp. |
| `%I0.3` | `S_Loaded` | Bool | `BitInput3: Loaded` | Verified | Cảm biến xác nhận pallet đã vào vị trí nạp trên cụm chuyển xích. |
| `%I0.4` | `S_LeftEntry` | Bool | `BitInput4: At left entry` | Verified | Cảm biến phát hiện kiện hàng tại đầu nhánh trái. |
| `%I0.5` | `S_LeftExit` | Bool | `BitInput5: At left exit` | Verified | Cảm biến cuối nhánh trái (kích bộ đếm `Count_Left`). |
| `%I0.6` | `S_RightEntry` | Bool | `BitInput6: At right entry` | Verified | Cảm biến phát hiện kiện hàng tại đầu nhánh phải. |
| `%I0.7` | `S_RightExit` | Bool | `BitInput7: At right exit` | Verified | Cảm biến cuối nhánh phải (kích bộ đếm `Count_Right`). |
| `%I1.0` | `I_Start` | Bool | `BitInput8: Start` | Verified | Nút nhấn Start vật lý (scene hiện đang force TRUE và short-circuit). |
| `%I1.1` | `I_Reset` | Bool | `BitInput9: Reset` | Verified | Nút nhấn Reset vật lý trên tủ điện. |
| `%I1.2` | `I_Stop` | Bool | `BitInput10: Stop` | Verified | Nút Stop thường đóng (NC): `TRUE` khi mạch bình thường. |
| `%I1.3` | `I_EStop` | Bool | `BitInput11: Emergency stop` | Verified | Nút dừng khẩn thường đóng (NC): `TRUE` khi mạch an toàn bình thường. |
| `%I1.4` | `I_Auto` | Bool | `BitInput12: Auto` | Verified | Công tắc chế độ tự động vật lý. |
| `%I1.5` | `I_FIO_Running` | Bool | `BitInput13: FACTORY I/O (RunInput)` | Verified | Tín hiệu hệ thống Factory I/O báo scene đang Run. |

> [!IMPORTANT]
> `I_Stop (%I1.2)` và `I_EStop (%I1.3)` là tiếp điểm thường đóng (NC), bắt buộc ở mức `TRUE` khi mạch an toàn bình thường. Không force hoặc bỏ liên động hai đầu vào này khi xử lý lỗi kết nối.

## 2. Bảng đầu ra số và đầu ra số nguyên (`%Q0.0..%Q1.2`, `%QW30`)

Driver `SiemensS7PLCSIM` cấu hình `BitOutputCount = 16`, `BitOutputOffset = 0`, `NumericOutputCount = 1`, `NumericOutputOffset = 30`, `UseWords = True`.

| Địa chỉ | PLC Tag | Kiểu | Điểm Factory I/O | Trạng thái | Chức năng |
|---|---|---|---|---|---|
| `%Q0.0` | `Q_ConveyorEntry` | Bool | `BitOutput0: Conveyor entry` | Verified | Băng tải đầu vào. |
| `%Q0.1` | `Q_Load` | Bool | `BitOutput1: Load` | Verified | Cơ cấu nạp pallet vào cụm chuyển xích. |
| `%Q0.2` | `Q_Unload` | Bool | `BitOutput2: Unload` | Verified | Cơ cấu xả/đẩy ngược pallet (dùng khi chạy tay). |
| `%Q0.3` | `Q_TransferLeft` | Bool | `BitOutput3: Transf. left` | Verified | Cơ cấu chuyển xích sang nhánh trái. |
| `%Q0.4` | `Q_TransferRight` | Bool | `BitOutput4: Transf. right` | Verified | Cơ cấu chuyển xích sang nhánh phải. |
| `%Q0.5` | `Q_ConveyorLeft` | Bool | `BitOutput5: Conveyor left` | Verified | Băng tải nhánh trái. |
| `%Q0.6` | `Q_ConveyorRight` | Bool | `BitOutput6: Conveyor right` | Verified | Băng tải nhánh phải. |
| `%Q0.7` | `Q_StartLight` | Bool | `BitOutput7: Start light` | Verified | Đèn báo nút Start tủ điện. |
| `%Q1.0` | `Q_ResetLight` | Bool | `BitOutput8: Reset light` | Verified | Đèn báo nút Reset tủ điện. |
| `%Q1.1` | `Q_StopLight` | Bool | `BitOutput9: Stop light` | Verified | Đèn báo nút Stop tủ điện. |
| `%Q1.2` | `Q_FIO_Reset` | Bool | `BitOutput10: FACTORY I/O (ResetOutput)` | Verified | Xung 500 ms đặt lại scene Factory I/O về trạng thái ban đầu. |
| `%QW30` | `Q_FIO_Counter` | Int | `NumericOutput0: Counter` | Observed_Scene | Bộ hiển thị số trên tủ điện Factory I/O (chưa khai báo trong PLC tag table). |

## 3. Vùng nhớ trung gian (`%M` và `%MW`)

| Địa chỉ | PLC Tag | Kiểu | Trạng thái | Chức năng |
|---|---|---|---|---|
| `%M10.0` | `M_Run` | Bool | Verified | Cờ trạng thái dây chuyền đang chạy chế độ tự động. |
| `%M10.1` | `M_Loading` | Bool | Verified | Cờ trạng thái đang nạp pallet lên cụm chuyển xích. |
| `%M10.2` | `M_HighBox` | Bool | Verified | Cờ chốt kết quả nhận dạng thùng cao (`TRUE` = cao, `FALSE` = thấp). |
| `%M10.3` | `M_GoRight` | Bool | Verified | Cờ đang chuyển kiện hàng sang nhánh phải. |
| `%M10.4` | `M_GoLeft` | Bool | Verified | Cờ đang chuyển kiện hàng sang nhánh trái. |
| `%MW20` | `Count_Left` | Int | Verified | Bộ đếm nhánh trái (hiện tương ứng thùng thấp). |
| `%MW22` | `Count_Right` | Int | Verified | Bộ đếm nhánh phải (hiện tương ứng thùng cao). |
| `%MW24` | `Count_HighBox` | Int | Proposed_V4 | Bộ đếm đề xuất theo loại thùng cao độc lập với nhánh vật lý. |
| `%MW26` | `Count_LowBox` | Int | Proposed_V4 | Bộ đếm đề xuất theo loại thùng thấp độc lập với nhánh vật lý. |
| `%M11.0` | `M_FaultActive` | Bool | Proposed_Fault | Cờ tổng hợp trạng thái có lỗi từ `FC_FaultMonitor`. |
| `%M11.1` | `M_JamFault` | Bool | Proposed_Fault | Cờ báo kẹt kiện hàng trên nhánh hoặc cụm nạp. |
| `%M11.2` | `M_SensorFault` | Bool | Proposed_Fault | Cờ báo bất thường logic cảm biến (`S_High` và `NOT S_Low`). |
| `%M11.3` | `M_CommFault` | Bool | Proposed_Fault | Cờ báo mất nhịp heartbeat HMI hoặc mất `I_FIO_Running` khi đang chạy. |

## 4. Cấu trúc khối dữ liệu `DB_HMI`

Khối `DB_HMI` là giao diện dữ liệu duy nhất cho các lệnh điều khiển và tham số giữa `HMI_2` và `PLC_1`. Toàn bộ lệnh từ HMI phải đi qua `DB_HMI`, không ghi trực tiếp vào vùng `%Q`. Danh sách đầy đủ 49 trường được lưu tại [db_hmi_tags.csv](db_hmi_tags.csv), chia thành sáu nhóm chính:

1. **Điều khiển tự động và đặt lại (`Verified`):** `Cmd_Start`, `Cmd_Stop`, `ReqResetSystem`, `ResetSystemActive`.
2. **Trạng thái, chế độ và cảnh báo (`Verified`):** `Sts_Mode`, `Sts_MachineRunning`, `AlarmWord` (`%X0 = NOT I_EStop`, `%X1 = CycleTimedOut`), `ReqManualMode`, `ManualPermit`.
3. **Mục tiêu sản lượng (`Verified`):** `Target_High`, `Target_Low`.
4. **Điều khiển bằng tay S02 (`Verified`):** 9 lệnh băng tải (`Cmd_EntryRun/Stop/Jog`, `Cmd_LeftRun/Stop/Jog`, `Cmd_RightRun/Stop/Jog`) và 4 lệnh giữ cơ cấu (`Cmd_Load`, `Cmd_Unload`, `Cmd_TransferLeft`, `Cmd_TransferRight`).
5. **Công thức thời gian S05 (`Verified`):** 4 biến nháp `Edit_*_s` (`Real`), 4 biến đang dùng `*_Active` (`Time`), 4 biến đọc lại `*_Active_ms` (`DInt`), cùng `ReqRecipeApply`, `RecipeApplyState`, `LoadDelayDone`, `CycleTimedOut`.
6. **Mở rộng v4 và chẩn đoán (`Proposed_V4`, `Proposed_Fault`):** `Edit_LowRoute`, `Edit_HighRoute`, `LowRoute_Active`, `HighRoute_Active`, `Count_HighBox_Active`, `Count_LowBox_Active`, `FaultWord`, `HMI_Heartbeat`, `PLC_Heartbeat`.

## Liên kết chéo

- Xem bảng ánh xạ HMI Tags tại [../02_HMI_Tags/README.md](../02_HMI_Tags/README.md).
- Xem kiến trúc khối hàm PLC tại [../03_PLC_Functions/README.md](../03_PLC_Functions/README.md).
