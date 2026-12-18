# Hướng dẫn tích hợp nhánh HÀNG LỖI vào TIA Portal V20 (`PLC_1` & `HMI_2`)

## 1. Thêm 7 PLC Tags mới (`PLC_1 → PLC tags → Default tag table`)
Xem bảng đầy đủ tại `PLC_Tags_Reject_V5.csv`:

| Name | Data type | Address | Ghi chú |
|---|---|---|---|
| `S_TooHigh` | `Bool` | `%I1.6` | `LightCurtain beam4` (NO: TRUE khi quá cao) |
| `S_RejectEntry` | `Bool` | `%I1.7` | Cảm biến đầu nhánh lỗi (NC: FALSE khi có pallet) |
| `S_RejectExit` | `Bool` | `%I2.0` | Cảm biến cuối nhánh lỗi (NC: FALSE khi có pallet) |
| `Q_ConveyorReject` | `Bool` | `%Q1.3` | Băng tải nhánh hàng lỗi (đi thẳng) |
| `M_Loaded` | `Bool` | `%M10.5` | Trạng thái đã nạp (`= NOT S_Loaded` vì cảm biến chéo là NC) |
| `M_GoReject` | `Bool` | `%M10.6` | Cờ đang đẩy hàng lỗi đi thẳng |
| `M_RejectBox` | `Bool` | `%M10.7` | Cờ kiện hiện tại là hàng lỗi |

## 2. Thêm 5 biến mới vào `PLC_1 → Program blocks → DB_HMI`

| Name | Data type | Start value | Accessible | Writable | Ghi chú |
|---|---|---|---|---|---|
| `Count_RejectBox_Active` | `Int` | `0` | ✓ | - | Số thùng lỗi đã đẩy qua nhánh thẳng |
| `LastRejectReason` | `Int` | `0` | ✓ | - | `0=OK, 1=Quá cao, 2=Pallet trống, 3=Lỗi cảm biến` |
| `Cmd_RejectRun` | `Bool` | `FALSE` | ✓ | ✓ | Nút Chạy băng tải nhánh lỗi (Manual S02) |
| `Cmd_RejectStop` | `Bool` | `FALSE` | ✓ | ✓ | Nút Dừng băng tải nhánh lỗi (Manual S02) |
| `Cmd_RejectJog` | `Bool` | `FALSE` | ✓ | ✓ | Nút Jog (giữ) băng tải nhánh lỗi (Manual S02) |

*(Đảm bảo 6 biến đã thêm trước đó vẫn còn trong `DB_HMI`: `Edit_LowRoute`, `Edit_HighRoute`, `LowRoute_Active`, `HighRoute_Active`, `Count_HighBox_Active`, `Count_LowBox_Active`.)*

## 3. Import 2 file `.scl` trong 1 lượt (External source files)
1. Trong `PLC_1 → External source files`, nhấp đúp **`Add new external file`** → chọn:
   - `PLC_Sources_V5_Reject\FB_RouteAndReject.scl`
   - `PLC_Sources_V5_Reject\FC_ApplyRecipe_V5.scl`
2. Chuột phải từng file → **`Generate blocks from source`** (tự sinh `FB_RouteAndReject` và `FC_ApplyRecipe_V5`; có thể copy ruột `FC_ApplyRecipe_V5` dán đè vào `FC_ApplyRecipe` hiện tại để giữ nguyên lời gọi trong `OB1`).

## 4. Đấu nối trong `OB1` (đúng 5 điểm chỉnh)
1. **Gọi `FB_RouteAndReject` (instance `DB_RouteAndReject`)** ngay sau `MHJ-PLC-Lab-Function-S71200` / `FC_ResetSystem` và **trước Network logic `M_Loading` & Network 7**:
   - `i_Run` := `"M_Run"`
   - `i_ResetSystem` := `"DB_HMI".ResetSystemActive`
   - `i_S_Pallet` := `"S_Pallet"` (`%I0.2`)
   - `i_S_Low` := `"S_Low"` (`%I0.1`)
   - `i_S_High` := `"S_High"` (`%I0.0`)
   - `i_S_TooHigh` := `"S_TooHigh"` (`%I1.6`)
   - `i_S_Loaded_NC` := `"S_Loaded"` (`%I0.3`)
   - `i_S_RejectEntry_NC` := `"S_RejectEntry"` (`%I1.7`)
   - `i_LowRoute_Active` := `"DB_HMI".LowRoute_Active`
   - `i_HighRoute_Active` := `"DB_HMI".HighRoute_Active`
   - `i_M_GoLeft` := `"M_GoLeft"`
   - `i_M_GoRight` := `"M_GoRight"`
   - Đầu ra nối trực tiếp:
     - `o_Loaded` → `"M_Loaded"`
     - `o_M_GoReject` → `"M_GoReject"`
     - `o_IsRejectBox` → `"M_RejectBox"`
     - `o_RejectReason` → `"DB_HMI".LastRejectReason`
     - `o_CountHigh` → `"DB_HMI".Count_HighBox_Active`
     - `o_CountLow` → `"DB_HMI".Count_LowBox_Active`
     - `o_CountReject` → `"DB_HMI".Count_RejectBox_Active`
2. **Đổi tiếp điểm `S_Loaded` sang `M_Loaded` trong `OB1`** (vì cảm biến `Loaded` mới là quang phản xạ chéo NC nên `M_Loaded = NOT S_Loaded`):
   - Ở nhánh `Q_ConveyorEntry`, nhánh `M_Loading`, Network 7 (`M_GoRight`), Network 8 (`M_GoLeft`): thay `S_Loaded` bằng **`M_Loaded`**.
   - Ở nhánh `Q_ConveyorEntry` (tự động): thêm **`AND NOT "M_GoReject"`** vào cụm `NOT ("M_Loaded" OR "M_GoLeft" OR "M_GoRight" OR "M_GoReject")`.
3. **Sửa 2 tiếp điểm phân luồng ở Network 7 & Network 8**:
   - **Network 7 (Chuyển sang phải — `M_GoRight`)**: đổi `M_HighBox` thành **`"DB_RouteAndReject".o_RouteToRight`**.
   - **Network 8 (Chuyển sang trái — `M_GoLeft`)**: đổi `NOT M_HighBox` thành tiếp điểm thường mở **`"DB_RouteAndReject".o_RouteToLeft`**.
4. **Cập nhật đầu ra `Q_Load` và thêm đầu ra `Q_ConveyorReject (%Q1.3)`**:
   - Ở nhánh tự động của **`Q_Load (%Q0.1)`**: mắc song song (**OR**) thêm **`"DB_RouteAndReject".o_Q_LoadReject`** (để khi `M_GoReject = TRUE`, băng tải con lăn của `ChainTransfer` đẩy thẳng kiện lỗi sang nhánh 3).
   - Thêm Network cho **`Q_ConveyorReject (%Q1.3)`**:
     - Tự động: `"DB_RouteAndReject".o_Q_ConveyorRejectAuto` (`= "M_Run"`), kết hợp **OR** nhánh Manual (`ManualPermit` + `Cmd_RejectRun` / `Cmd_RejectStop` / `Cmd_RejectJog` giống hệt `Q_ConveyorLeft`/`Q_ConveyorRight`).
5. **Cập nhật `DB_HMI.Sts_MachineRunning`, `FB_CycleTiming` và `DB_HMI.AlarmWord`**:
   - Trong `Sts_MachineRunning`: bổ sung **`OR "Q_ConveyorReject"`**.
   - Trong `FB_CycleTiming` (TON timeout): nếu muốn giám sát cả chu trình đẩy thẳng, bổ sung `OR "M_GoReject"` vào điều kiện bận.
   - Trong `AlarmWord`:
     - `"DB_HMI".AlarmWord.%X2 := "DB_RouteAndReject".o_SensorFault;` *(Lỗi cảm biến chiều cao)*
     - `"DB_HMI".AlarmWord.%X3 := "DB_RouteAndReject".o_RejectAlert;` *(Đang đẩy hàng lỗi nhánh thẳng)*

## 5. Thêm HMI Tags mới (`HMI_2 → HMI tags → Default tag table`, `HMI_Connection_2`)

| HMI tag | Data type | PLC tag | Acquisition cycle |
|---|---|---|---|
| `HMI_Count_Reject` | `Int` | `DB_HMI.Count_RejectBox_Active` | `500 ms` |
| `HMI_RejectReason` | `Int` | `DB_HMI.LastRejectReason` | `500 ms` |
| `HMI_DI_TooHigh` | `Bool` | `S_TooHigh` | `100 ms` |
| `HMI_DI_RejectEntry` | `Bool` | `S_RejectEntry` | `100 ms` |
| `HMI_DI_RejectExit` | `Bool` | `S_RejectExit` | `100 ms` |
| `HMI_Q_Reject` | `Bool` | `Q_ConveyorReject` | `100 ms` |
| `HMI_CmdRejectRun` | `Bool` | `DB_HMI.Cmd_RejectRun` | `100 ms` |
| `HMI_CmdRejectStop` | `Bool` | `DB_HMI.Cmd_RejectStop` | `100 ms` |
| `HMI_CmdRejectJog` | `Bool` | `DB_HMI.Cmd_RejectJog` | `100 ms` |

*(Và đổi `HMI_DI_Loaded` trong `Default tag table` sang `M_Loaded` để đèn `Đã nạp` trên HMI vẫn sáng `1` khi có pallet!)*
