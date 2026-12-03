# Kiến trúc Chương trình và Khối hàm PLC (S7-1200)

Tài liệu này mô tả kiến trúc chương trình PLC `PLC_1` (CPU 1211C DC/DC/DC, TIA Portal V20), thứ tự thực thi trong vòng quét `OB1`, danh mục các khối `OB`, `FC`, `FB`, `DB` đã xác nhận (`Verified`) và các khối đề xuất mở rộng (`Proposed_V4`, `Proposed_Fault`).

## Tài liệu dữ liệu kèm theo

- [functions_catalog.json](functions_catalog.json) mô tả có cấu trúc toàn bộ khối OB/FC/FB/DB, đầu vào, đầu ra, liên động và ghi chú kỹ thuật.

## 1. Kiến trúc vòng quét `OB1`

Mỗi vòng quét `OB1` thực hiện tuần tự từ đồng bộ I/O Factory I/O, xử lý yêu cầu đặt lại, chọn chế độ, điều khiển bằng tay, áp dụng công thức, chạy chu trình tự động, điều khiển đầu ra, đếm sản lượng và tổng hợp trạng thái/cảnh báo.

```mermaid
flowchart TD
    A["1. MHJ-PLC-Lab-Function-S71200 (Dong bo I/O Factory I/O)"] --> B["2. FC_ResetSystem (Xu ly ReqResetSystem -> ResetSystemActive)"]
    B --> C["3. FC_ModeSelect (Chon Auto=1 / Manual=2 khi M_Run=FALSE)"]
    C --> D["4. FC_ManualEntry (Tinh ManualPermit & lenh bang tay)"]
    D --> E["5. FC_ApplyRecipe (Kiem tra & nap cong thuc)"]
    E --> F["6. Auto Start/Stop (Tach R_TRIG I_Start va DB_HMI.Cmd_Start -> M_Run)"]
    F --> G["7. Nhan dang thung & M_Loading (S_Pallet, S_High, S_Low -> M_HighBox)"]
    G --> H["8. FB_CycleTiming / DB_CycleTiming (TON tre nap, timeout, xung Q_FIO_Reset)"]
    H --> I["9. [Proposed_V4] FC_RouteSelect (Phan luong & dem theo loai thung)"]
    I --> J["10. Tong hop dau ra Q0.0..Q0.6 (Auto OR Manual)"]
    J --> K["11. Bo dem CTU Count_Left / Count_Right (Chan R = ResetSystemActive)"]
    K --> L["12. Cap nhat Sts_MachineRunning & AlarmWord (%X0, %X1)"]
    L --> M["13. [Proposed_Fault] FC_FaultMonitor (Ket kien, cam bien, heartbeat)"]
```

## 2. Danh mục các khối đã xác nhận (`Verified`)

### 2.1. `MHJ-PLC-Lab-Function-S71200` (FC)

- **Vai trò:** Khối thư viện giao tiếp của Factory I/O cho S7-1200/PLCSIM, đồng bộ vùng ảnh đầu vào `%I` và đầu ra `%Q`.
- **Liên động bắt buộc:** Luôn đặt tại Network 1 ở đầu `OB1` trước mọi lệnh đọc/ghi I/O.

### 2.2. `FC_ResetSystem` (FC)

- **Đầu vào:** `DB_HMI.ReqResetSystem`, `I_Reset`.
- **Đầu ra / InOut:** `DB_HMI.ResetSystemActive`, `M_Run`, `M_Loading`, `M_GoLeft`, `M_GoRight`.
- **Logic và liên động:** Xử lý ở đầu vòng quét. Khi kích hoạt, dừng dây chuyền (`M_Run = FALSE`), xóa các cờ chu trình, đưa `Count_Left` và `Count_Right` về `0` thông qua chân `R` của bộ đếm `CTU`, đồng thời kích xung 500 ms ở `Q_FIO_Reset (%Q1.2)` (qua `FB_CycleTiming`) để trả scene Factory I/O về trạng thái ban đầu. Tham số thời gian và mục tiêu sản lượng được giữ nguyên.

### 2.3. `FC_ModeSelect` (FC)

- **Đầu vào:** `DB_HMI.ReqManualMode`, `M_Run`, `DB_HMI.ResetSystemActive`.
- **Đầu ra:** `DB_HMI.Sts_Mode` (`1 = Auto`, `2 = Manual`).
- **Liên động:** Chỉ cho phép chuyển sang chế độ Bằng tay khi dây chuyền tự động đang dừng (`M_Run = FALSE`). Khi `ResetSystemActive = TRUE`, hệ thống tự trả về chế độ Tự động (`Sts_Mode = 1`).

### 2.4. `FC_ManualEntry` (FC)

- **Đầu vào:** `DB_HMI.Sts_Mode`, `I_Stop`, `I_EStop`, `I_FIO_Running`, `DB_HMI.ResetSystemActive`, các lệnh `DB_HMI.Cmd_EntryRun..Cmd_TransferRight`.
- **Đầu ra:** `DB_HMI.ManualPermit` và các nhánh lệnh điều khiển bằng tay cho 7 cơ cấu `%Q0.0..%Q0.6`.
- **Liên động:**
  - `ManualPermit = (Sts_Mode = 2) AND I_Stop AND I_EStop AND I_FIO_Running AND NOT ResetSystemActive`.
  - Bốn lệnh giữ cơ cấu (`Cmd_Load`, `Cmd_Unload`, `Cmd_TransferLeft`, `Cmd_TransferRight`) được xử lý theo nguyên tắc loại trừ lẫn nhau (mutual exclusion).
  - Khi rời màn hình `S02_Control`, sự kiện `Cleared` trên HMI gửi lệnh dừng băng tải và xóa các bit giữ nút.

### 2.5. `FC_ApplyRecipe` (FC)

- **Đầu vào:** `M_Run`, 4 biến nháp `DB_HMI.Edit_DelayLoad_s`, `Edit_DelayLeft_s`, `Edit_DelayRight_s`, `Edit_CycleTimeout_s` (bản v4 bổ sung `Edit_LowRoute`, `Edit_HighRoute`).
- **InOut / Đầu ra:** `DB_HMI.ReqRecipeApply` (tự xóa sau khi xử lý), 4 biến đang dùng `Time`, 4 biến `DInt` (`*_Active_ms`), và `DB_HMI.RecipeApplyState`.
- **Mã trạng thái `RecipeApplyState`:**
  - `0`: Khởi tạo hoặc chưa có yêu cầu mới.
  - `1`: PLC đã kiểm tra và chấp nhận toàn bộ tham số.
  - `2`: Từ chối vì chế độ tự động đang chạy (`M_Run = TRUE`).
  - `3`: Từ chối vì có ít nhất một tham số ngoài giới hạn hợp lệ (`DelayLoad`: `0..5` s, `DelayLeft/Right`: `0.5..5` s, `CycleTimeout`: `5..60` s).
- **Liên động:** Áp dụng nguyên tử (all-or-nothing), không cập nhật một phần nếu có tham số sai. Bản v4 cần mở rộng điều kiện chặn khi `Sts_MachineRunning = TRUE` (bao gồm cả chạy tay) hoặc còn kiện đang di chuyển.

### 2.6. `FB_CycleTiming` / `DB_CycleTiming` (FB)

- **Vị trí gọi:** Sau logic `M_Loading`, trước mạng điều khiển `Q_Load`.
- **Đầu vào:** `M_Run`, `M_Loading`, `M_GoLeft`, `M_GoRight`, `Q_TransferLeft`, `Q_TransferRight`, `DB_HMI.ResetSystemActive`, `DB_HMI.DelayLoad_Active`, `DB_HMI.CycleTimeout_Active`.
- **Đầu ra:** `DB_HMI.LoadDelayDone`, `DB_HMI.CycleTimedOut`, `Q_FIO_Reset`.
- **Logic chính:**
  - Timer `TON` trễ nạp chạy khi `M_Run AND M_Loading`, xuất `LoadDelayDone`.
  - Nhánh tự động của `Q_Load` dùng điều kiện `M_Loading AND DB_HMI.LoadDelayDone`.
  - Nhánh tự động của `Q_ConveyorEntry` dùng điều kiện:

    ```text
    M_Run
    AND NOT (S_Loaded OR M_GoLeft OR M_GoRight)
    AND (NOT M_Loading OR DB_HMI.LoadDelayDone)
    ```

  - Timer `TON` timeout giám sát trạng thái bận (`M_Loading`, `M_GoLeft`, `M_GoRight`, `Q_TransferLeft`, `Q_TransferRight`), xuất `CycleTimedOut` ghi vào `DB_HMI.AlarmWord.%X1`. Cảnh báo này không chốt và không tự dừng máy.
  - Tạo xung 500 ms ra `Q_FIO_Reset (%Q1.2)` khi `ResetSystemActive` kích hoạt.

### 2.7. `DB_HMI` (DB)

- Khối dữ liệu toàn cục lưu toàn bộ giao diện biến giữa `PLC_1` và `HMI_2`. Xem bảng trường chi tiết tại [../01_PLC_Tags/db_hmi_tags.csv](../01_PLC_Tags/db_hmi_tags.csv).

## 3. Các khối đề xuất mở rộng

### 3.1. `FC_RouteSelect` (`Proposed_V4`)

- **Mục tiêu:** Hiện thực hóa yêu cầu bản v4 cho phép chọn độc lập hướng ra cho thùng thấp (`LowRoute_Active`) và thùng cao (`HighRoute_Active`) với cả 4 tổ hợp (Trái/Phải, Phải/Trái, cả hai Trái, cả hai Phải).
- **Đầu vào:** `M_Run`, `S_Loaded`, `M_HighBox`, `DB_HMI.LowRoute_Active`, `DB_HMI.HighRoute_Active`, `S_LeftExit`, `S_RightExit`, `DB_HMI.ResetSystemActive`.
- **Đầu ra:** `M_GoLeft`, `M_GoRight`, `DB_HMI.Count_HighBox_Active`, `DB_HMI.Count_LowBox_Active`.
- **Nguyên tắc đếm đúng loại thùng:** Khi kiện rời cụm chuyển xích sang nhánh trái hoặc phải, lưu cờ loại thùng vào hàng đợi FIFO nhỏ của nhánh đó; khi cảm biến cuối nhánh (`S_LeftExit` hoặc `S_RightExit`) bắt cạnh lên, lấy phần tử đầu FIFO để tăng `Count_HighBox_Active` hoặc `Count_LowBox_Active`. Cách này tránh sai lệch số liệu tích lũy khi người vận hành đảo hướng ra giữa ca.

### 3.2. `FC_FaultMonitor` (`Proposed_Fault`)

- **Mục tiêu:** Khắc phục các giới hạn hiện tại về giám sát hành trình cuối nhánh, bất thường cảm biến và mất kết nối HMI khi đang giữ nút chạy tay.
- **Đầu vào:** `M_Run`, `S_High`, `S_Low`, `S_LeftEntry`, `S_LeftExit`, `S_RightEntry`, `S_RightExit`, `I_EStop`, `I_FIO_Running`, `DB_HMI.CycleTimedOut`, `DB_HMI.HMI_Heartbeat`.
- **Đầu ra:** `M_FaultActive`, `M_JamFault`, `M_SensorFault`, `M_CommFault`, `DB_HMI.FaultWord`, `DB_HMI.PLC_Heartbeat`.
- **Liên động an toàn đề xuất:**
  - Nếu `HMI_Heartbeat` không thay đổi quá 3 giây (`M_CommFault = TRUE`), PLC tự động xóa toàn bộ lệnh giữ bằng tay (`Cmd_Load`, `Cmd_Unload`, `Cmd_TransferLeft`, `Cmd_TransferRight`, `Cmd_*Jog`) để tránh kẹt cơ cấu.
  - Nếu `S_High = TRUE` trong khi `S_Low = FALSE` kéo dài quá thời gian lọc nhiễu (ví dụ 200 ms), bật `M_SensorFault` và ghi vào `FaultWord`.
  - Nếu kiện vào đầu nhánh (`S_LeftEntry` hoặc `S_RightEntry`) nhưng không tới cuối nhánh sau thời gian giới hạn khi băng tải nhánh đang chạy, bật `M_JamFault`.

## Liên kết chéo

- Xem bảng địa chỉ I/O và `DB_HMI` tại [../01_PLC_Tags/README.md](../01_PLC_Tags/README.md).
- Xem bảng HMI Tags và màn hình `S00..S06` tại [../02_HMI_Tags/README.md](../02_HMI_Tags/README.md).
