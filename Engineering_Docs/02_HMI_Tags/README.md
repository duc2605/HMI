# Tài liệu HMI Tags (WinCC Unified V20)

Tài liệu này tổng hợp toàn bộ tag giao diện trên thiết bị `HMI_2` (MTP700 Unified Comfort, độ phân giải 800 x 480, chạy thử qua WinCC Unified PC Runtime V20 Second Edition), phân nhóm theo bảy màn hình `S00..S06`, cùng các Text List và Parameter Set đi kèm.

## Cấu hình kết nối

| Tham số | Giá trị |
|---|---|
| Thiết bị HMI | `HMI_2` (MTP700 Unified Comfort, 800 x 480) |
| Kết nối PLC | `HMI_Connection_2` tới `PLC_1` (CPU 1211C DC/DC/DC) |
| Địa chỉ IP | PLC `192.168.0.1`, HMI `192.168.0.3` |
| Màn hình khởi động | `S00_Main` (chứa `Main_Container` mở mặc định `S06_About`) |

## Tài liệu dữ liệu kèm theo

- [hmi_tags.csv](hmi_tags.csv) liệt kê đầy đủ 61 HMI tags (bao gồm toàn bộ 49 tag tham chiếu trong `Vi_tri_doi_tuong.csv`, các tag trạng thái `DB_HMI` đã xác nhận và các tag đề xuất v4/chẩn đoán).
- [hmi_tags.json](hmi_tags.json) nhóm toàn bộ tag theo từng màn hình (`by_screen`), theo trạng thái (`by_status`), kèm định nghĩa `TL_Route` và `PS_TransferTiming`.

## 1. Tag hệ thống và Tag nội bộ

| HMI Tag | Kiểu | Kết nối | Màn hình | Quyền | Trạng thái | Mục đích |
|---|---|---|---|---|---|---|
| `@UserName` | WString | System | `S00_Main` | Read | Verified | Hiển thị tên tài khoản đang đăng nhập tại `TXT_CurrentUser`. |
| `HMI_Page` | Int | Internal | `S00_Main`, `S06_About` | ReadWrite | Verified | Lưu chỉ số trang hiện tại (`1..6`) để tô sáng nút điều hướng `NAV_1..NAV_6`. |

## 2. Nhóm tag theo màn hình (`S00..S06`)

### `S00_Main` (Khung chung, thanh trạng thái và điều hướng)

| HMI Tag | Kiểu | Nguồn PLC | Trạng thái | Đối tượng sử dụng |
|---|---|---|---|---|
| `@UserName` | WString | System Runtime | Verified | `TXT_CurrentUser` |
| `HMI_Page` | Int | Internal | Verified | `NAV_1..NAV_6`, `BTN_Alarms` |
| `HMI_Mode` | Int | `DB_HMI.Sts_Mode` | Verified | `IO_Mode` (1 = Tự động, 2 = Bằng tay) |
| `HMI_AlarmWord` | Word | `DB_HMI.AlarmWord` | Verified | `TXT_AlarmSummary`, `PriorityStatus` |
| `HMI_Sts_MachineRunning` | Bool | `DB_HMI.Sts_MachineRunning` | Verified | `IO_Machine` (trạng thái máy tổng hợp) |
| `HMI_FaultWord` | Word | `DB_HMI.FaultWord` | Proposed_Fault | Vùng cảnh báo mở rộng |
| `HMI_Heartbeat` | Int | `DB_HMI.HMI_Heartbeat` | Proposed_Fault | Script nhịp sống HMI gửi xuống PLC |
| `HMI_PLC_Heartbeat` | Int | `DB_HMI.PLC_Heartbeat` | Proposed_Fault | Giám sát CPU đang quét tại `IO_Comm` |

### `S01_Overview` (Tổng quan dây chuyền và sản lượng)

| HMI Tag | Kiểu | Nguồn PLC | Trạng thái | Ghi chú |
|---|---|---|---|---|
| `HMI_Start` | Bool | `DB_HMI.Cmd_Start` | Verified | `BTN_Start` (`Press=1`, `Release=0`). |
| `HMI_Stop` | Bool | `DB_HMI.Cmd_Stop` | Verified | `BTN_Stop` (`Press=1`, `Release=0`). |
| `HMI_ReqResetSystem` | Bool | `DB_HMI.ReqResetSystem` | Verified | `BTN_ResetSystem`, đặt lại dây chuyền, bộ đếm và scene. |
| `HMI_Count_High` | Int | `Count_Right` (`%MW22`) | Verified | `IO_CountHigh`. Bản v4 cần đổi nguồn sang `DB_HMI.Count_HighBox_Active`. |
| `HMI_Count_Low` | Int | `Count_Left` (`%MW20`) | Verified | `IO_CountLow`. Bản v4 cần đổi nguồn sang `DB_HMI.Count_LowBox_Active`. |
| `HMI_Target_High` | Int | `DB_HMI.Target_High` | Verified | `IO_TargetHigh`. |
| `HMI_Target_Low` | Int | `DB_HMI.Target_Low` | Verified | `IO_TargetLow`. |
| `HMI_DI_High` | Bool | `S_High` (`%I0.0`) | Verified | `LED_High` (bit thô cảm biến). |
| `HMI_DI_Low` | Bool | `S_Low` (`%I0.1`) | Verified | `LED_Low` (bit thô cảm biến). |
| `HMI_DI_LeftEntry` | Bool | `S_LeftEntry` (`%I0.4`) | Verified | `LED_Left` (cảm biến đầu nhánh trái). |
| `HMI_DI_RightEntry` | Bool | `S_RightEntry` (`%I0.6`) | Verified | `LED_Right` (cảm biến đầu nhánh phải). |
| `HMI_DI_FIO_Running` | Bool | `I_FIO_Running` (`%I1.5`) | Verified | Kiểm tra điều kiện cho phép tại `IO_Permissive`. |
| `HMI_Q_Entry` | Bool | `Q_ConveyorEntry` (`%Q0.0`) | Verified | `LED_Entry` (lệnh đầu ra băng tải đầu vào). |
| `HMI_LowRoute_Active` | Int | `DB_HMI.LowRoute_Active` | Proposed_V4 | Nhãn nhánh động `TXT_BranchLeftProduct`, `TXT_BranchRightProduct`, `TXT_LED*Product`. |
| `HMI_HighRoute_Active` | Int | `DB_HMI.HighRoute_Active` | Proposed_V4 | Nhãn nhánh động theo hướng ra đang áp dụng (không đọc bản nháp). |

### `S02_Control` (Chuyển chế độ và điều khiển bằng tay)

| Nhóm chức năng | HMI Tag | Nguồn PLC | Trạng thái | Ghi chú |
|---|---|---|---|---|
| Chế độ | `HMI_ReqManualMode` | `DB_HMI.ReqManualMode` | Verified | `BTN_ModeAuto` (`=0`), `BTN_ModeManual` (`=1`). |
| Cho phép | `HMI_ManualPermit` | `DB_HMI.ManualPermit` | Verified | Hiển thị trạng thái tại `TXT_ManualPermit`. |
| Băng tải đầu vào | `HMI_CmdEntryRun`, `HMI_CmdEntryStop`, `HMI_CmdEntryJog` | `DB_HMI.Cmd_Entry*` | Verified | 3 nút kích thước 106 x 40 px. |
| Băng tải nhánh trái | `HMI_CmdLeftRun`, `HMI_CmdLeftStop`, `HMI_CmdLeftJog` | `DB_HMI.Cmd_Left*` | Verified | 3 nút kích thước 106 x 40 px. |
| Băng tải nhánh phải | `HMI_CmdRightRun`, `HMI_CmdRightStop`, `HMI_CmdRightJog` | `DB_HMI.Cmd_Right*` | Verified | 3 nút kích thước 106 x 40 px. |
| Cơ cấu giữ nút | `HMI_CmdLoad`, `HMI_CmdUnload`, `HMI_CmdTransferLeft`, `HMI_CmdTransferRight` | `DB_HMI.Cmd_*` | Verified | 4 nút giữ kích thước 172 x 40 px, loại trừ lẫn nhau trong PLC. |
| Đèn đầu ra | `HMI_Q_Entry`, `HMI_Q_Left`, `HMI_Q_Right` | `%Q0.0`, `%Q0.5`, `%Q0.6` | Verified | Chỉ báo lệnh đầu ra PLC (không phải phản hồi cơ khí). |

### `S03_Trends` (Đồ thị sản lượng)

- `HMI_Count_High` và `HMI_Count_Low` gắn vào `Trend_Production`, `IO_TrendsHigh`, `IO_TrendsLow`, và script cộng tổng `IO_TrendsTotal`.

### `S04_Alarms` (Cảnh báo)

- `HMI_AlarmWord` (`DB_HMI.AlarmWord`) cấp bit 0 (`NOT I_EStop`) và bit 1 (`CycleTimedOut`) cho `AV_Main`.
- `HMI_FaultWord` (`Proposed_Fault`) dự kiến mở rộng danh sách cảnh báo chi tiết cho kẹt kiện, lỗi cảm biến và mất kết nối.

### `S05_Settings` (Công thức, hướng ra và giám sát I/O)

- **4 tham số thời gian nháp (`Verified`):** `HMI_Edit_DelayLoad`, `HMI_Edit_DelayLeft`, `HMI_Edit_DelayRight`, `HMI_Edit_CycleTimeout` (kiểu `Real`, định dạng `{F1}`).
- **4 tham số thời gian đang dùng (`Verified`):** `HMI_DelayLoad_Active_ms`, `HMI_DelayLeft_Active_ms`, `HMI_DelayRight_Active_ms`, `HMI_CycleTimeout_Active_ms` (kiểu `DInt`) dùng để hiển thị tại `TXT_RecipeActive` và so sánh với bản nháp.
- **Lệnh và trạng thái áp dụng (`Verified`):** `HMI_ReqRecipeApply`, `HMI_RecipeApplyState`.
- **2 hướng ra thùng (`Proposed_V4`):** `HMI_Edit_LowRoute`, `HMI_Edit_HighRoute` (Symbolic IO field dùng `TL_Route`), và hai tag đang dùng `HMI_LowRoute_Active`, `HMI_HighRoute_Active`.
- **Giám sát 7 DI (`Verified`):** `HMI_DI_Start`, `HMI_DI_Stop`, `HMI_DI_High`, `HMI_DI_Low`, `HMI_DI_Pallet`, `HMI_DI_Loaded`, `HMI_DI_EStop`.
- **Giám sát 7 DQ (`Verified`):** `HMI_Q_Entry`, `HMI_Q_Load`, `HMI_Q_Unload`, `HMI_Q_TransferLeft`, `HMI_Q_TransferRight`, `HMI_Q_Left`, `HMI_Q_Right`.

### `S06_About` (Giới thiệu)

- Không dùng PLC tag. Nút `BTN_EnterOverview` gán `HMI_Page = 1` rồi gọi `ChangeScreen` tới `S01_Overview` trong `~/Main_Container`.

## 3. Text List và Parameter Set

### Text List `TL_Route` (`Proposed_V4`)

Dùng cho hai Symbolic IO field `IN_LowRoute` và `IN_HighRoute` trên `S05_Settings` (chế độ `Input/output`).

| Giá trị (`Int`) | Văn bản hiển thị |
|---|---|
| `1` | `NHÁNH TRÁI` |
| `2` | `NHÁNH PHẢI` |

### Parameter Set `PS_TransferTiming`

Mở qua popup `POP_RecipeTiming` chứa control `PSC_TransferTiming`. Thao tác **Write to PLC** chỉ nạp giá trị vào các biến nháp `HMI_Edit_*`; người vận hành phải bấm nút **ÁP DỤNG** (`HMI_ReqRecipeApply`) trên `S05_Settings` để PLC kiểm tra và chuyển sang giá trị đang dùng.

| Item | HMI Tag | Kiểu | Giới hạn | Trạng thái |
|---|---|---|---|---|
| `DelayLoad` | `HMI_Edit_DelayLoad` | Real | `0..5` s | Verified |
| `DelayLeft` | `HMI_Edit_DelayLeft` | Real | `0.5..5` s | Verified |
| `DelayRight` | `HMI_Edit_DelayRight` | Real | `0.5..5` s | Verified |
| `CycleTimeout` | `HMI_Edit_CycleTimeout` | Real | `5..60` s | Verified |
| `LowRoute` | `HMI_Edit_LowRoute` | Int | `1..2` | Proposed_V4 |
| `HighRoute` | `HMI_Edit_HighRoute` | Int | `1..2` | Proposed_V4 |

## Liên kết chéo

- Xem định nghĩa PLC tags và `DB_HMI` tại [../01_PLC_Tags/README.md](../01_PLC_Tags/README.md).
- Xem logic xử lý công thức và điều khiển tại [../03_PLC_Functions/README.md](../03_PLC_Functions/README.md).
