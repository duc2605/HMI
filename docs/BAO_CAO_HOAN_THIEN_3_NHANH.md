# Báo cáo trích dẫn chi tiết các thay đổi hoàn thiện hệ thống 3 nhánh (Factory I/O + PLC_1 + HMI_2)

**Ngày thực hiện:** 17/12/2026  
**Trạng thái biên dịch xác nhận qua TIA Portal Openness V20:**
- **`PLC_1`:** `0 errors`, `1 warning` *(chỉ còn cảnh báo mặc định PLCSIM về địa chỉ I/O vượt phần cứng vật lý 1211C; 0 cảnh báo trong tất cả khối chương trình)*.
- **`HMI_2`:** `0 errors`, `1 warning` *(cảnh báo mặc định ngôn ngữ runtime chưa đồng bộ PLC; 0 lỗi trên cả 9 màn hình và 72 tag)*.
- **Dự án TIA Portal đã được lưu (`Save`) trực tiếp trên đĩa.**

---

## 1. Factory I/O (`Nhom2_IOFactory_Version1.factoryio`)
- **Bản sao lưu gốc (trước chỉnh sửa):** `Nhom2_FactoryIO_My Scenes_Version1/Nhom2_IOFactory_Version1.backup_before_reject.factoryio`
- **File đã chỉnh sửa trực tiếp:** `Nhom2_FactoryIO_My Scenes_Version1/Nhom2_IOFactory_Version1.factoryio`

### Đối tượng đã tháo bỏ (mở đường đi thẳng `-X` qua `ChainTransfer`)
1. `Safeguard` tại `(243, 6, 142)` (1 đoạn rào chắn đường băng tải loại).
2. 5 khối `MetalCorner` tại `(251, 4..5, 139..141)` (tấm chặn cũ ở đầu bàn chuyển).
3. `CapacitiveSensor` (`Loaded`) tại `(251, 5, 140)` (thay bằng cảm biến quang chéo không chắn đường).

### Đối tượng đã thêm mới / đổi vị trí
| Đối tượng | Tên tín hiệu | Tọa độ `(X, Y, Z)` | Ghi chú |
|---|---|---|---|
| `RollerConveyor4M` (`Index=4`) | `Conveyor reject` | `(235, 2, 140)` | `Forward=(-1,0,0)`, đối xứng Entry `(275,2,140)` |
| `Remover` (`Index=3`) | `Remover reject` | `(224, 6, 140)` | `ForcedValue=True`, đối xứng Left/Right |
| `RetroreflectivePhotoelectricSensor` + Mirror | `Loaded` | `(261,5,146)` ↔ `(249,5,134)` | Chiếu chéo 45° qua tâm `(255,5,140)`, `Range=3.5m`, **NC** (`FALSE` khi có pallet) |
| `RetroreflectivePhotoelectricSensor` + Mirror | `At reject entry` | `(249,5,136)` ↔ `(249,5,144)` | Đầu nhánh lỗi, `Range=1.077927m`, **NC** |
| `RetroreflectivePhotoelectricSensor` + Mirror | `At reject exit` | `(229,5,136)` ↔ `(229,5,144)` | Cuối nhánh lỗi, `Range=1.077927m`, **NC** |
| `LightCurtainEmitter` (`beam4`) | `Too high sensor` | `(260, 9, 135)` | Đổi tên từ `"-"` → `"Too high sensor"` (**NO**) |

### Đấu dây Driver `SiemensS7PLCSIM` (và `SiemensS71200S71500TCP`)
- `BitInputCount`: `14` → **`17`** (`BitOutputCount = 16`).
- `BitInput3` (`%I0.3`): `Loaded` *(cảm biến quang chéo NC mới — giữ nguyên Key cũ)*.
- `BitInput14` (`%I1.6`): `Too high sensor` (`LightCurtain beam4`).
- `BitInput15` (`%I1.7`): `At reject entry`.
- `BitInput16` (`%I2.0`): `At reject exit`.
- `BitOutput11` (`%Q1.3`): `Conveyor reject`.

---

## 2. TIA Portal — `PLC_1` (Đã sửa trực tiếp & Compile `0 errors`)

### 2.1. 11 PLC Tags mới (`Standard-Variablentabelle`)
| Name | Data type | Address | Vai trò |
|---|---|---|---|
| `S_TooHigh` | `Bool` | `%I1.6` | Cảm biến quá cao (`beam4`, NO) |
| `S_RejectEntry` | `Bool` | `%I1.7` | Cảm biến đầu nhánh lỗi (NC) |
| `S_RejectExit` | `Bool` | `%I2.0` | Cảm biến cuối nhánh lỗi (NC) |
| `Q_ConveyorReject` | `Bool` | `%Q1.3` | Băng tải nhánh hàng lỗi (đi thẳng) |
| `M_Loaded` | `Bool` | `%M10.5` | `NOT S_Loaded` (TRUE khi có pallet trên `ChainTransfer`) |
| `M_GoReject` | `Bool` | `%M10.6` | Cờ đang đẩy hàng lỗi đi thẳng qua `ChainTransfer` |
| `M_RejectBox` | `Bool` | `%M10.7` | Cờ kiện hiện tại là hàng lỗi |
| `M_RouteToRight` | `Bool` | `%M11.0` | Cho phép rẽ phải (thay `M_HighBox` ở NW12) |
| `M_NotRouteToLeft` | `Bool` | `%M11.1` | Phủ định rẽ trái (thay `M_HighBox` đang đảo ở NW13) |
| `M_EntryBusy` | `Bool` | `%M11.2` | `M_Loaded OR M_GoReject` (chặn băng tải đầu vào khi bàn bận) |
| `M_LoadExtra` | `Bool` | `%M11.3` | `DB_HMI.ManualLoad OR o_Q_LoadReject` (giữ `Q_Load` đẩy hàng lỗi) |

### 2.2. 7 biến mới trong `DB_HMI` (DB5)
- `Count_RejectBox_Active` (`Int = 0`) — Bộ đếm hàng lỗi đi nhánh thẳng.
- `LastRejectReason` (`Int = 0`) — `0=OK, 1=Quá cao, 2=Pallet trống, 3=Lỗi CB`.
- `Cmd_RejectRun` (`Bool = false`, Writable) — Nút Chạy bằng tay nhánh lỗi.
- `Cmd_RejectStop` (`Bool = false`, Writable) — Nút Dừng bằng tay nhánh lỗi.
- `Cmd_RejectJog` (`Bool = false`, Writable) — Nút Chạy nhấp (giữ) nhánh lỗi.
- `ManualRejectLatched` (`Bool = false`) — Chốt chạy tay nhánh lỗi.
- `ManualRejectRun` (`Bool = false`) — Lệnh đầu ra chạy tay nhánh lỗi.

### 2.3. Các khối PLC đã tạo mới / cập nhật
1. **Tạo mới `FB_RouteAndReject` (FB2, SCL) + `DB_RouteAndReject` (DB9):**
   - Chuẩn hóa cực tính `o_Loaded := NOT i_S_Loaded_NC`, `o_RejectEntry := NOT i_S_RejectEntry_NC`.
   - Quét tích lũy `LightCurtain` suốt thời gian `S_Pallet = TRUE`, chốt phân loại khi `S_Pallet` xuống (hoặc chạm `o_Loaded`) để không nhận nhầm mép pallet `BoxS` thành pallet trống.
   - Phân loại 3 lỗi: Quá cao (`S_TooHigh` → `Reason=1`), Lỗi cảm biến (`S_High AND NOT S_Low` → `Reason=3`), Pallet trống (`NOT S_Low AND NOT S_High` → `Reason=2`).
   - Đẩy thẳng hàng lỗi (`s_GoReject` + `o_Q_LoadReject` bật `Q_Load`) cho tới khi kiện đi qua xong `At reject entry` và rời bàn chuyển.
   - Đếm tách biệt 3 loại (`s_CountHigh`, `s_CountLow`, `s_CountReject`), reset đồng thời khi `DB_HMI.ResetSystemActive = TRUE`.
2. **Tạo mới `FC_RouteAndReject_Step` (FC5, SCL):** Gọi `DB_RouteAndReject`, cập nhật `M_Loaded`, `M_GoReject`, `M_RejectBox`, `M_RouteToRight`, `M_NotRouteToLeft`, `M_EntryBusy`, `M_LoadExtra`, 3 bộ đếm `DB_HMI`, điều khiển `Q_ConveyorReject := o_Q_ConveyorRejectAuto OR DB_HMI.ManualRejectRun`, và ghi `AlarmWord.%X2` (lỗi CB) + `AlarmWord.%X3` (đang đẩy hàng lỗi).
3. **Tạo mới `FC_RejectOutput_Post` (FC6, SCL):** Bổ sung `OR "Q_ConveyorReject"` vào `DB_HMI.Sts_MachineRunning` ở cuối vòng quét.
4. **Cập nhật `FC_ManualEntry` (FC4, SCL):** Thêm nhóm điều khiển bằng tay (Chạy/Dừng/Jog) cho băng tải nhánh hàng lỗi.
5. **Cập nhật `FC_ApplyRecipe` (FC1, SCL):** Bổ sung `OR "M_GoReject"` vào điều kiện khóa áp dụng công thức khi máy bận.
6. **Cập nhật `FB_CycleTiming.` (FB1, SCL):** Bổ sung `OR "M_GoReject"` vào `CycleBusy` để giám sát timeout cho cả nhánh đi thẳng.
7. **Cập nhật `Main` (OB1, FBD — 25 networks):**
   - Chèn gọi `FC_RouteAndReject_Step` ngay trước `NW06` (`M_Loading`).
   - Thay `S_Loaded` → `M_Loaded` ở `M_Loading`, `M_GoRight`, `M_GoLeft`.
   - Thay `S_Loaded` → `M_EntryBusy` ở `Q_ConveyorEntry`.
   - Thay `DB_HMI.ManualLoad` → `M_LoadExtra` ở `Q_Load`.
   - Thay `M_HighBox` → `M_RouteToRight` ở `M_GoRight`, và `M_HighBox` (đảo) → `M_NotRouteToLeft` ở `M_GoLeft`.
   - Thay `Count_Left + Count_Right` → `DB_HMI.Count_LowBox_Active + DB_HMI.Count_HighBox_Active` ở `DB_HMI.Count_Total`.
   - Thay NW cuối rỗng thành gọi `FC_RejectOutput_Post`.

---

## 3. TIA Portal — `HMI_2` (Đã sửa trực tiếp & Compile `0 errors`)

### 3.1. Graphics & HMI Tags (`Default tag table` — 72 tags)
- Import 2 ảnh nền mới vào `Project.Graphics`: `S01_Overview_800x312_v5_reject`, `S02_Control_800x312_v5_reject`.
- Chuyển nguồn 3 tag cũ:
  - `HMI_Count_High` → `DB_HMI.Count_HighBox_Active`
  - `HMI_Count_Low` → `DB_HMI.Count_LowBox_Active`
  - `HMI_DI_Loaded` → `M_Loaded` (`T100ms`)
- Tăng tốc chu kỳ đọc lên **`T100ms`** cho 13 tag đầu ra `HMI_Q_*` và cảm biến `HMI_DI_*` (xử lý độ trễ ~1 giây trên `S02_Control`).
- Thêm 10 HMI tag mới (`HMI_Connection_2`): `HMI_Count_Reject`, `HMI_RejectReason`, `HMI_DI_TooHigh`, `HMI_DI_RejectEntry`, `HMI_DI_RejectExit`, `HMI_Q_Reject`, `HMI_DI_FIO_Running`, `HMI_CmdRejectRun`, `HMI_CmdRejectStop`, `HMI_CmdRejectJog`.

### 3.2. Cảnh báo rời rạc (`DiscreteAlarms`)
- Thêm `Discrete alarm_3` (`HMI_AlarmWord` Bit 2): *Lỗi cảm biến chiều cao (CB cao = 1, CB thấp = 0)*.
- Thêm `Discrete alarm_4` (`HMI_AlarmWord` Bit 3): *Phát hiện hàng lỗi — đang đẩy sang nhánh loại thẳng*.

### 3.3. Thay đổi từng màn hình
1. **`S00_Main`:** Thêm ô **`TXT_HeaderRecipe`** `(298, 9, 176×32)` hiển thị công thức đang dùng (4 thời gian + hướng phân loại Thấp/Cao) mọi lúc; căn lại `TXT_CurrentUser` `(480, 9, 124×32)`.
2. **`S01_Overview`:** Đổi nền `S01_Overview_800x312_v5_reject` (chữ thập 3 nhánh), xóa 2 đối tượng thừa (`Graphic view_1`, `NAV_6` lệch tọa độ `-162`), gắn script động theo `HMI_LowRoute_Active`/`HMI_HighRoute_Active` cho 4 nhãn nhánh (`NHÁNH THẤP`, `NHÁNH CAO`, `Thùng thấp`, `Thùng cao`), thêm 2 đèn mới (`LED_TooHigh`, `LED_RejectEntry`), thêm ô đếm **`IO_CountReject`** và lý do lỗi **`TXT_RejectReason`**, giữ `BTN_goal` (`MỤC TIÊU`) ở `(556, 202, 218×26)`.
3. **`S02_Control`:** Đổi nền `S02_Control_800x312_v5_reject` (sơ đồ chữ thập 3 nhánh bên trái + 4 hàng điều khiển băng tải bằng tay bên phải), dời toàn bộ 19 nút/ô cũ khớp Guide, thêm hàng 4 cho nhánh hàng lỗi (**`BTN_RejectRun`**, **`BTN_RejectStop`**, **`BTN_RejectJog`**, **`TXT_RejectState`**), bổ sung lệnh dừng nhánh lỗi vào sự kiện `Cleared` khi rời trang, thêm đủ **17 đèn** trạng thái cảm biến/đầu ra/liên động (`Q_Lỗi`, `CB Lỗi`, `CB Quá cao`, `Q_Trái/Phải/Vào`, `CB Trái/Phải/Cao/Thấp/Đã nạp`, `Pallet`, `E-Stop`, `FIO Run`, `Nạp/Xả`, `Chuyển T/P`, `Lỗi/Quá giờ`).
4. **`S05_Settings`:** Đổi tên `Symbolic IO field_1/2` → `IN_LowRoute`/`IN_HighRoute`, cập nhật cả 3 script (`TXT_RecipeActive`, `TXT_RecipeApplyState`, `BTN_RecipeApply`) theo dõi đủ **6 tham số** (4 thời gian + 2 hướng ra) và `HMI_MachineRunning`.
5. **`S06_About`:** Bổ sung nút **`BTN_EnterOverview`** (`VÀO TỔNG QUAN`, `612, 266, 160×32`, chuyển sang `S01_Overview` qua `~/Main_Container` và đặt `HMI_Page = 1`) cùng 4 hàng ô `TXT_Member1..4_Name/StudentID/Role` để điền danh sách nhóm.
6. **`POP_RecipeTiming`:** Dời `TXT_RecipeHelp` xuống `(8, 388, 704×32)` hết bị đè bảng và sửa nội dung thành *"Tạo/chọn công thức → Write to PLC → Đóng hộp → Bấm ÁP DỤNG trên 05 CÀI ĐẶT."*


---

## 4. Lượt hoàn thiện & tối ưu đợt 2 (17/12/2026 — ngoại trừ đổi ngôn ngữ & `S06_About`)

### 4.1. Tối ưu `PLC_1` (`0 errors`, `0 block warnings`)
- **Thêm 6 biến vào `DB_HMI`:** `HMI_Heartbeat` (`Int`, Writable), `PLC_Heartbeat` (`Int`), `FaultWord` (`Word`), `CommFault` (`Bool`), `JamFault` (`Bool`), `SensorFault` (`Bool`).
- **Tạo mới `FB_FaultMonitor` (FB3, SCL) + `DB_FaultMonitor`:**
  - Tăng `PLC_Heartbeat` mỗi 1 giây (`1..32000`) xác nhận CPU đang quét `OB1`.
  - Giám sát `HMI_Heartbeat` (tự kích hoạt sau khi HMI gửi nhịp > 0; nếu đóng băng > 4s → bật `CommFault` và **tự động xóa toàn bộ lệnh giữ/chốt bằng tay** `Cmd_Load`, `Cmd_Unload`, `Cmd_TransferLeft/Right`, `Cmd_*Jog`, `Manual*Latched`).
  - Phát hiện kẹt kiện 3 nhánh (`JamFault`): bất kỳ cảm biến nào trong 6 cảm biến nhánh (`S_LeftEntry/Exit`, `S_RightEntry/Exit`, `S_RejectEntry/Exit`) bị che liên tục > 6s khi `M_Run = TRUE`.
  - Cảnh báo `I_FIO_Running = FALSE` (Factory I/O chưa bật ▶).
- **Cập nhật `FC_RejectOutput_Post` (OB1 NW25):** gọi `DB_FaultMonitor`, xử lý nhả lệnh tay an toàn khi `CommFault = TRUE`, xuất đủ **7 bit `AlarmWord`** (`%X0` E-Stop, `%X1` Timeout, `%X2` SensorFault, `%X3` RejectAlert, `%X4` JamFault, `%X5` FIO Stopped, `%X6` CommFault) và `FaultWord`.

### 4.2. Tối ưu `HMI_2` (`0 errors`, đã lưu & đóng sạch TIA Openness nền)
- **Phân quyền đầy đủ 3 cấp (`Security settings → Users and roles`):**
  - `user` (`user1234`, `HMI Operator`): toàn bộ `01 TỔNG QUAN` (gồm cả `BTN_goal` + `POP_Targets`) & `04 CẢNH BÁO` (`Operate`).
  - `maint` (`maint123`, `HMI Operator` + `HMI_Maintenance` / quyền `MaintenanceControl`): toàn bộ quyền `user` + mở khóa **`02 ĐIỀU KHIỂN`** (chạy tay 4 băng tải & 4 cơ cấu).
  - `admin` (`admin123`, `HMI Administrator` + `HMI_Maintenance`): toàn quyền cả **`05 CÀI ĐẶT`** (`User management`).
- **`S00_Main`:** thay `IO_Priority` bằng **`TXT_Priority`** phân biệt rõ đủ **7 mức cảnh báo ưu tiên** kèm màu đỏ/vàng/xám; bổ sung timer **`HMI_Heartbeat` 1 giây** trong `Loaded` và dọn timer trong `Unloaded`; cập nhật `TXT_CurrentUser` hiển thị đủ 3 vai trò (`Quản trị` / `Bảo trì` / `Vận hành`).
- **`S01_Overview`:** bổ sung thanh tiến độ **`BAR_Completion`** (`HmiBar`, `(556, 278, 218×10)`, `0..100%`).
- **`S02_Control`:** cập nhật `Unloaded` tự dừng băng tải nhánh lỗi khi rời trang.
- **`S03_Trends`:** đổi nền `S03_Trends_800x312_v5_reject`, thêm đường đồ thị thứ 4 **`Trend_Reject`** (`HMI_Count_Reject`, màu đỏ gạch) và ô **`IO_CountReject`**.
- **`S04_Alarms`:** thêm 3 cảnh báo rời rạc mới (`Discrete alarm_5` Bit 4 Kẹt kiện, `Discrete alarm_6` Bit 5 Factory I/O chưa Run, `Discrete alarm_7` Bit 6 Mất nhịp sống HMI) — đủ **7 cảnh báo**.
- **`S05_Settings`:** đổi nền `S05_Settings_800x312_v5_reject`, căn 10 đèn DI (thêm `LED_DITooHigh`, `LED_DIRejectEntry`, `LED_DIRejectExit`), 8 đèn DQ (thêm `LED_QReject`), và 2 ô nhịp sống trực tiếp **`IO_PLC_HB`** / **`IO_HMI_HB`**.

### 4.3. Kết quả tự động kiểm thử
- **TIA Portal V20 Compile:** `PLC_1` = **0 errors** (0 block warnings), `HMI_2` = **0 errors**.
- **Factory I/O XML & 3D geometry check:** PASS (39 objects, 76 unique GUIDs, 17 DI / 12 DQ PLCSIM, tia `Loaded` chéo qua đúng tâm `(255,5,140)`, khoảng cách `3.39m < 3.5m`, đã dỡ sạch rào/chặn chắn đường).
- **Mô phỏng 10 kịch bản logic PLC (`FB_RouteAndReject` + `FB_FaultMonitor`):** **10/10 PASS** (BoxS không bị báo nhầm pallet trống, thùng cao, quá cao `beam4`, pallet trống, lỗi cảm biến, đảo hướng vẫn đếm theo loại thùng, cả 2 về 1 nhánh, kẹt kiện 6s, mất Heartbeat 4s tự nhả lệnh chạy tay, ResetSystem giữ nguyên công thức).
- **Lưu ý 1 điểm nhỏ ngoài API Openness:** Nếu bạn muốn lưu lịch sử `DataLog` cho `S03_Trends` (giữ đường đồ thị khi chuyển trang), vào TIA Portal tick 1 chỗ duy nhất: `HMI_2 → Runtime settings → Storage system → Tag logging → Main database location = USB-X61` rồi tạo `DataLog` (hiện 4 đường đồ thị live đã chạy bình thường với 0 lỗi).
