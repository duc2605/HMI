# Phân tích lỗi và chẩn đoán sự cố hệ thống băng tải phân loại thùng cao/thấp

Tài liệu kỹ thuật phân tích các dạng lỗi trên dây chuyền mô phỏng phân loại thùng hàng theo chiều cao sử dụng PLC S7-1200 (`CPU 1211C DC/DC/DC`), Factory I/O 2.5.10 và WinCC Unified (`MTP700 Unified Comfort`, 800 x 480).

## 1. Phạm vi và quy ước trạng thái (`Status`)

Toàn bộ tài liệu và bảng ma trận lỗi [`fault_matrix.csv`](fault_matrix.csv) phân tách rõ những hành vi đã có trong chương trình PLC/HMI hiện tại với các đề xuất mở rộng, theo 4 nhãn trạng thái chuẩn:

| Nhãn `Status` | Ý nghĩa |
|---|---|
| `Verified` | Đã xác nhận có trong dự án TIA Portal V20, chương trình PLC/HMI hoặc báo cáo thử nghiệm hiện tại. |
| `Observed_Scene` | Quan sát trực tiếp trong file cấu hình scene `Nhom2_IOFactory_Version1.factoryio`. |
| `Proposed_V4` | Thuộc kế hoạch mở rộng bản v4 (chọn hướng ra độc lập theo loại thùng và đếm theo loại thùng), chưa triển khai trong PLC native. |
| `Proposed_Fault` | Đề xuất mở rộng cho cơ chế phát hiện lỗi, bảo vệ và ánh xạ `AlarmWord` (từ Bit 2 đến Bit 15), chưa có trong PLC hiện tại. |

Các giới hạn quan trọng của hệ thống hiện tại cần lưu ý khi đọc phân tích lỗi:

1. `AlarmWord` hiện mới xác nhận 2 bit cảnh báo: Bit 0 (`NOT I_EStop`) và Bit 1 (`CycleTimedOut`).
2. Bộ định thời `CycleTimeout_Active` trong `FB_CycleTiming` chỉ giám sát giai đoạn nạp và chuyển hướng tại bàn chuyển (`M_Loading`, `M_GoLeft`, `M_GoRight`, lệnh chuyển trái/phải), chưa bao phủ hành trình thùng đi tới cuối hai nhánh và **không tự dừng máy** khi quá thời gian.
3. Toàn bộ đèn trạng thái cơ cấu trên HMI đọc trực tiếp từ lệnh ngõ ra `%Q` của PLC, chưa có cảm biến phản hồi cơ khí (feedback) để xác nhận động cơ thực sự quay.
4. Kết nối `HMI_Connection_2` hiện dùng chất lượng tag (Quality Code) để phát hiện mất dữ liệu, chưa có xung nhịp sống (heartbeat) độc lập giữa PLC và HMI.

## 2. Phân tích chi tiết các nhóm lỗi

### 2.1. Nhóm 1: Lỗi cảm biến và ngõ vào điều khiển (Sensor & Input Faults)

#### Lỗi cảm biến đo chiều cao `S_High` (`%I0.0`) và `S_Low` (`%I0.1`)

- **`S_High` kẹt ON (`ShortCircuit`):** Mọi thùng hàng đi qua cụm đo đều bị PLC ghi nhận là thùng cao (`M_HighBox = TRUE`). Theo logic hiện tại, toàn bộ thùng thấp bị phân sai sang nhánh phải và làm sai lệch bộ đếm `Count_Right (%MW22)`.
- **`S_High` kẹt OFF (`OpenCircuit`):** Thùng cao không kích hoạt được `S_High`, bị PLC nhận nhầm thành thùng thấp và chuyển hết sang nhánh trái (`Count_Left (%MW20)` tăng sai).
- **`S_Low` kẹt ON (`ShortCircuit`):** Cảm biến luôn báo có vật ở tầng thấp kể cả khi không có thùng. Nếu kết hợp với pallet trống đi qua, hệ thống vẫn phân loại pallet trống như thùng thấp thay vì phát hiện bất thường.
- **`S_Low` kẹt OFF (`OpenCircuit`):** Thùng thấp đi qua không được nhận diện chiều cao ở tầng thấp. Khi thùng cao đi qua sẽ xuất hiện trạng thái vô lý `S_High = TRUE AND S_Low = FALSE`.
- **Mâu thuẫn vật lý `S_High = TRUE AND S_Low = FALSE`:** Về mặt hình học, thùng hàng đặt trên pallet chạm tới cảm biến tầng cao (`S_High`) bắt buộc phải che cảm biến tầng thấp (`S_Low`). Khi `S_High = TRUE` nhưng `S_Low = FALSE` duy trì liên tục quá thời gian chống nhiễu (đề xuất 200 ms), nguyên nhân chắc chắn là đứt dây `S_Low`, chập `S_High`, lệch gá cảm biến hoặc thùng nghiêng đổ bất thường. Đề xuất đưa vào `AlarmWord.%X4` (`Proposed_Fault`).

#### Lỗi cảm biến vị trí pallet `S_Pallet` (`%I0.2`) và đã nạp `S_Loaded` (`%I0.3`)

- **`S_Pallet` kẹt ON:** PLC hiểu rằng luôn có pallet chờ tại cửa nạp. Trong chế độ tự động, chu trình nạp `M_Loading` có thể bị kích liên tục ngay cả khi băng tải đầu vào không có hàng.
- **`S_Pallet` kẹt OFF:** Pallet mang thùng hàng đi qua cụm cảm biến nhưng không kích hoạt được `M_Loading`. Thùng có thể chạy trôi qua bàn chuyển hoặc dừng kẹt mà chu trình phân loại không khởi động.
- **`S_Loaded` kẹt ON:** Logic tự động của băng tải đầu vào có điều kiện `NOT (S_Loaded OR M_GoLeft OR M_GoRight)`, nên băng tải đầu vào bị chặn chạy. Đồng thời, bàn chuyển nhận tín hiệu đã nạp ngay lập tức dù pallet chưa vào đúng tâm, gây kích hoạt chuyển nhánh sớm và làm kẹt thùng.
- **`S_Loaded` kẹt OFF:** Khi `M_Loading = TRUE`, cơ cấu `Q_Load` và `Q_ConveyorEntry` chạy mãi vì không thấy tín hiệu xác nhận đã vào vị trí. Sau khoảng `CycleTimeout_Active` (mặc định 15,0 s), `FB_CycleTiming` bật `CycleTimedOut` lên `AlarmWord.%X1` (`Verified`), nhưng máy không tự dừng.

#### Lỗi cảm biến đầu và cuối hai nhánh (`S_LeftEntry`, `S_LeftExit`, `S_RightEntry`, `S_RightExit`)

- **`S_LeftEntry` (`%I0.4`) / `S_RightEntry` (`%I0.6`) kẹt ON:** Cảm biến đầu nhánh luôn báo có vật, làm mất cạnh lên/xuống dùng để xác nhận thùng đã rời bàn chuyển và gây sai lệch bộ đếm nhánh (`Count_Left`, `Count_Right`) hoặc giữ cờ bận `M_GoLeft`/`M_GoRight` dẫn tới timeout.
- **`S_LeftEntry` / `S_RightEntry` kẹt OFF:** Thùng đã được đẩy sang nhánh nhưng PLC không nhận được tín hiệu xác nhận vào nhánh. Bộ đếm tương ứng không tăng (hoặc sai nhịp), và chu trình chuyển nhánh kéo dài cho tới khi phát cảnh báo `AlarmWord.%X1`.
- **`S_LeftExit` (`%I0.5`) / `S_RightExit` (`%I0.7`) kẹt ON:** Hệ thống hiểu nhầm cuối nhánh đang bị ùn tắc liên tục. Nếu sau này bổ sung liên động dừng khi đầy nhánh (`Proposed_Fault`), lỗi này sẽ chặn toàn bộ nhánh tương ứng.
- **`S_LeftExit` / `S_RightExit` kẹt OFF:** Không phát hiện được thùng ra khỏi nhánh hoặc không phát hiện được tình trạng ùn tắc thực tế khi `Remover left` / `Remover right` gặp sự cố.

#### Lỗi nút nhấn điều khiển `I_Start`, `I_Stop`, `I_EStop`

- **`I_Start` (`%I1.0`) kẹt TRUE (`Observed_Scene`):** Trong file scene hiện tại `Nhom2_IOFactory_Version1.factoryio` (dòng 475), đầu vào `Start` đang ở trạng thái `ShortCircuit="True"`, `UseForcedValue="True"`, `ForcedValue="True"`. Nếu gộp chung mạch bắt cạnh lên với nút Khởi động trên HMI, trạng thái kẹt TRUE này sẽ chặn hoàn toàn lệnh khởi động từ HMI. Chương trình PLC hiện tại đã tách riêng hai bộ bắt cạnh cho Start vật lý và Start HMI (`Verified`) để khắc phục triệt để hiện tượng này. Tuy nhiên, cần tắt `ShortCircuit` và `UseForcedValue` trên nút `Start` trong Factory I/O khi nghiệm thu chuẩn, đồng thời đề xuất giám sát thời gian giữ nút `I_Start` quá 5 s (`AlarmWord.%X13`, `Proposed_Fault`).
- **`I_Stop` (`%I1.2`) và `I_EStop` (`%I1.3`) đứt dây / hở mạch NC (`Verified`):** Cả hai ngõ vào đều thiết kế theo nguyên tắc thường đóng (NC, mức `TRUE` khi mạch bình thường). Khi đứt dây, mất nguồn 24 VDC hoặc nhấn nút, tín hiệu về `FALSE`, PLC lập tức ngắt `M_Run`, khóa `ManualPermit` trong `FC_ManualEntry`, và riêng `NOT I_EStop` bật `AlarmWord.%X0`. Tuyệt đối không force `I_Stop` hoặc `I_EStop` lên `TRUE` để bỏ qua lỗi kết nối.

### 2.2. Nhóm 2: Lỗi hàng hóa và pallet (Product & Pallet Faults)

- **Pallet trống không có thùng hàng (`S_Pallet = TRUE`, `S_Low = FALSE`, `S_High = FALSE`):** Pallet đi qua cụm cảm biến mà không mang thùng. Hiện tại PLC không có nhánh loại bỏ riêng cho pallet trống nên pallet có thể bị phân nhầm sang nhánh mặc định (thùng thấp) và làm sai lệch sản lượng. Đề xuất phát cảnh báo `AlarmWord.%X6` (`Proposed_Fault`) khi pallet vào vị trí nạp mà không có tín hiệu chiều cao.
- **Thùng lệch, nghiêng hoặc đổ mấp mé ngưỡng cao-thấp:** Thùng cao bị nghiêng hoặc lệch tâm có thể làm `S_High` không bắt được hoặc nhấp nháy cạnh tín hiệu, dẫn đến nhận nhầm thành thùng thấp hoặc gây kẹt cơ khí tại cửa bàn chuyển.
- **Hai thùng bám sát nhau do `DelayLoad` quá ngắn hoặc Emitter cấp liên tục:** Trong scene `Nhom2_IOFactory_Version1.factoryio`, đầu ra `Emitter` (Address 7) đang được cấu hình `UseForcedValue="True"`, `ForcedValue="True"`, liên tục sinh thùng mới. Nếu đặt `Edit_DelayLoad_s` quá ngắn (gần 0 s) trong khi thùng trước chưa thoát khỏi bàn chuyển, hai pallet có thể dồn sát vào cụm cảm biến, làm nhiễu việc chốt loại thùng `M_HighBox` và gây va chạm tại cụm nạp.
- **Kẹt hàng tại bàn chuyển (`S_Loaded`):** Thùng bị vướng mép con lăn dẫn tới không vào hết bàn chuyển (`S_Loaded = FALSE` kéo dài) hoặc không thoát ra được nhánh (`S_Loaded = TRUE` kéo dài). Hiện tại `FB_CycleTiming` sẽ kích hoạt `CycleTimedOut` (`AlarmWord.%X1`, `Verified`) sau `CycleTimeout_Active` giây, nhưng chưa tự dừng băng tải để tránh hư hại cơ khí.
- **Ùn tắc cuối nhánh trái/phải:** Xảy ra khi `Remover left` hoặc `Remover right` ngừng hoạt động (hoặc bị tắt force trong Factory I/O), khiến thùng xếp đầy ngược về đầu nhánh và `S_LeftExit`/`S_RightExit` giữ `TRUE` liên tục. Hiện tại PLC chưa có timer giám sát ùn tắc cuối nhánh; đề xuất thêm bộ định thời giám sát `S_LeftExit` (`AlarmWord.%X7`) và `S_RightExit` (`AlarmWord.%X8`).
- **Rơi hoặc mất hàng trên đường chuyển nhánh:** Thùng đã kích hoạt `S_LeftEntry` hoặc `S_RightEntry` nhưng bị rơi khỏi băng tải trước khi tới `S_LeftExit` / `S_RightExit`. Do `FB_CycleTiming` hiện chỉ giám sát vùng nạp/chuyển, sự cố này chưa được phát hiện tự động. Đề xuất bổ sung timer theo dõi hành trình nhánh (`AlarmWord.%X9`, `Proposed_Fault`).

### 2.3. Nhóm 3: Lỗi cơ cấu chấp hành (Actuator Faults)

- **`Q_Load`, `Q_Unload`, `Q_TransferLeft`, `Q_TransferRight` có lệnh PLC nhưng cơ khí không chạy:** Khi xảy ra hở mạch cuộn dây, đứt cáp, lỗi biến tần/rơ-le hoặc tiêm lỗi `OpenCircuit` trong Factory I/O, đèn trạng thái trên HMI vẫn sáng (vì đọc trực tiếp từ `%Q`), nhưng thùng hàng đứng yên trên bàn chuyển. Sau thời gian `CycleTimeout_Active`, hệ thống mới gián tiếp phát cảnh báo `AlarmWord.%X1`. Đề xuất bổ sung giám sát đối chiếu lệnh `%Q` với thay đổi cảm biến (`AlarmWord.%X10`, `Proposed_Fault`).
- **Băng tải (`Q_ConveyorEntry`, `Q_ConveyorLeft`, `Q_ConveyorRight`) dừng ngoài ý muốn:** Khi băng tải nhánh dừng đột ngột trong lúc `M_Run = TRUE`, hàng từ bàn chuyển vẫn tiếp tục đẩy sang gây dồn ứ tại đầu nhánh. Khi băng tải đầu vào dừng đột ngột, chu trình bị gián đoạn nhưng không phát cảnh báo nếu pallet chưa vào vùng `M_Loading`.
- **Lệnh giữ bằng tay (`Manual` hold) bị treo khi mất liên lạc HMI:** Trên `S02_Control`, 4 nút Nạp (`Q_Load`), Xả (`Q_Unload`), Chuyển trái (`Q_TransferLeft`) và Chuyển phải (`Q_TransferRight`) hoạt động theo kiểu nhấn giữ (loại trừ lẫn nhau trong PLC). Khi người vận hành chuyển sang trang khác một cách bình thường, sự kiện `Cleared` của `S02_Control` gửi yêu cầu dừng băng tải và xóa các lệnh giữ (`Verified`). Tuy nhiên, nếu trình duyệt WebRH bị đóng đột ngột, treo máy hoặc đứt mạng đúng lúc đang giữ nút, sự kiện nhả nút và `Cleared` không tới được PLC, làm lệnh giữ có nguy cơ bị treo `TRUE` vĩnh viễn. Đề xuất bổ sung cơ chế watchdog/heartbeat HMI-PLC để tự động xóa toàn bộ lệnh chạy tay khi mất liên lạc quá 2 s (`AlarmWord.%X11`, `Proposed_Fault`).

### 2.4. Nhóm 4: Lỗi công thức, vận hành và kết nối hệ thống (Recipe, Operation & System Faults)

- **`DelayLeft` / `DelayRight` quá ngắn hoặc quá dài:**
  - Nếu đặt quá ngắn (ví dụ 0,5 s trong khi chiều dài pallet cần thời gian đẩy dài hơn), cơ cấu chuyển nhánh ngắt sớm khi pallet chưa sang hẳn băng tải nhánh, gây kẹt chéo giữa bàn chuyển và băng tải nhánh.
  - Nếu đặt quá dài (gần 5,0 s), giảm năng suất dây chuyền; nếu tổng thời gian nạp và chuyển vượt ngưỡng `CycleTimeout_Active`, hệ thống phát cảnh báo timeout giả.
- **`CycleTimeout` đặt sai ngưỡng:** Giới hạn hiện cho phép từ 5 đến 60 s (`Verified`). Nếu đặt quá thấp (ví dụ 5 s) trong khi `DelayLoad` = 3 s và `DelayLeft` = 3 s, mỗi chu trình bình thường đều kích hoạt báo giả `AlarmWord.%X1`. Nếu đặt quá cao (60 s), khi kẹt hàng thật thì cơ cấu phải chạy ép tải rất lâu mới phát hiện.
- **Áp dụng công thức sai điều kiện (`FC_ApplyRecipe`):**
  - Bấm `ÁP DỤNG` khi dây chuyền tự động đang chạy (`M_Run = TRUE`): PLC từ chối và trả `RecipeApplyState = 2` (`HÃY DỪNG MÁY`, `Verified`).
  - Có ít nhất một tham số ngoài dải cho phép (hoặc giá trị hướng ra v4 khác 1 và 2): PLC từ chối toàn bộ nhóm tham số và trả `RecipeApplyState = 3` (`THAM SỐ SAI`, `Verified`).
  - Lỗ hổng điều kiện hiện tại: `FC_ApplyRecipe` mới chỉ kiểm tra `M_Run = FALSE`, chưa kiểm tra cơ cấu đang chạy tay hoặc kiện hàng đang nằm dở dang trên bàn chuyển. Cần bổ sung khóa điều kiện này khi nâng cấp v4 (`Proposed_V4`).
- **Factory I/O chưa bấm ▶ Run (`I_FIO_Running = FALSE`):** Người vận hành đã kết nối driver thành công nhưng quên bấm nút Run (▶) trên Factory I/O. PLC đọc `I_FIO_Running (%I1.5) = FALSE`, tự động chặn chạy Auto và đặt `ManualPermit = FALSE` (`Verified`).
- **Mất kết nối `HMI_Connection_2`:** PLC (`192.168.0.1`) và HMI (`192.168.0.3`) mất liên lạc do PLCSIM chưa ở chế độ `RUN`, sai địa chỉ IP, chứng chỉ Runtime lỗi hoặc tắt dịch vụ WebRH. HMI phát hiện thông qua Quality Code của tag (`Verified`), nhưng chưa có heartbeat độc lập xác nhận CPU PLC còn đang quét chu kỳ.
- **Độ trễ hiển thị khoảng 1 giây trên `S02_Control`:** Đã ghi nhận trong quá trình chạy thử thực tế (`Verified` là vấn đề đang mở trong `README_TIEN_DO.md`), đèn và ô chữ trạng thái ba băng tải cập nhật chậm khoảng 1 giây so với thời điểm PLC ngắt `%Q`. Nguyên nhân nghi ngờ liên quan đến chu kỳ đọc tag (cần thử 100 ms) hoặc trigger cập nhật của ô chữ. Rủi ro vận hành là người dùng tưởng băng tải chưa dừng và bấm thao tác lặp.
- **Sai số bộ đếm tích lũy khi đảo hướng bản v4 (`Proposed_V4`):** Hiện tại `Count_Left (%MW20)` đếm nhánh trái và `Count_Right (%MW22)` đếm nhánh phải (tương ứng thùng thấp và thùng cao theo cấu hình cố định). Khi mở rộng v4 cho phép đổi hướng ra độc lập (`HMI_LowRoute_Active`, `HMI_HighRoute_Active`), nếu chỉ đổi nhãn hiển thị hoặc đổi alias mà không lưu thuộc tính loại thùng theo từng kiện hàng tới thời điểm đếm, bộ đếm tích lũy theo loại thùng sẽ bị sai lệch hoàn toàn sau mỗi lần đổi công thức.

## 3. Bảng ánh xạ `AlarmWord` 16-bit

Tất cả cảnh báo PLC được gom vào từ cảnh báo `AlarmWord` (kiểu `Word`, 16 bit). Hai bit đầu tiên đã được xác nhận trong chương trình hiện tại; 14 bit còn lại là đề xuất chuẩn hóa cho giai đoạn mở rộng bảo vệ và chẩn đoán.

| Bit | Mặt nạ Hex | Tên cảnh báo | Điều kiện kích hoạt | Tự dừng máy | Trạng thái (`Status`) |
|---:|---|---|---|---|---|
| 0 | `16#0001` | Dừng khẩn cấp (E-Stop) | `NOT I_EStop` (`%I1.3 = FALSE`) | Có (ngắt `M_Run` và `ManualPermit`) | `Verified` |
| 1 | `16#0002` | Quá thời gian nạp/chuyển (Cycle Timeout) | `DB_CycleTiming.CycleTimedOut = TRUE` (quá `CycleTimeout_Active`) | Không (chỉ cảnh báo, tự xóa khi hết bận) | `Verified` |
| 2 | `16#0004` | Mạch dừng bình thường hở (`I_Stop`) | `NOT I_Stop` (`%I1.2 = FALSE`) kéo dài bất thường hoặc mất mạch NC | Có | `Proposed_Fault` |
| 3 | `16#0008` | Factory I/O chưa ở trạng thái Run | `NOT I_FIO_Running` (`%I1.5 = FALSE`) khi có lệnh chạy | Có (khóa chạy) | `Proposed_Fault` |
| 4 | `16#0010` | Mâu thuẫn cảm biến chiều cao | `S_High = TRUE AND S_Low = FALSE` liên tục >= 200 ms | Có | `Proposed_Fault` |
| 5 | `16#0020` | Lỗi cảm biến bàn nạp `S_Loaded` | `S_Loaded = TRUE` khi chưa nạp hoặc không tắt sau xả/chuyển | Có | `Proposed_Fault` |
| 6 | `16#0040` | Phát hiện pallet trống | `S_Pallet = TRUE AND NOT S_Low AND NOT S_High` tại cửa đo | Tùy chọn (cảnh báo hoặc đẩy loại) | `Proposed_Fault` |
| 7 | `16#0080` | Ùn tắc cuối nhánh trái | `S_LeftExit = TRUE` liên tục >= 5,0 s khi băng tải trái chạy | Có (dừng nạp nhánh trái) | `Proposed_Fault` |
| 8 | `16#0100` | Ùn tắc cuối nhánh phải | `S_RightExit = TRUE` liên tục >= 5,0 s khi băng tải phải chạy | Có (dừng nạp nhánh phải) | `Proposed_Fault` |
| 9 | `16#0200` | Mất hàng hoặc kẹt dọc đường nhánh | Đã qua `S_LeftEntry`/`S_RightEntry` nhưng quá thời gian không tới `Exit` | Cảnh báo | `Proposed_Fault` |
| 10 | `16#0400` | Cơ cấu chấp hành không phản hồi | Có lệnh `Q_Load`/`Q_Transfer*` nhưng trạng thái cảm biến không đổi | Có | `Proposed_Fault` |
| 11 | `16#0800` | Mất nhịp sống HMI / Treo lệnh Manual | Mất heartbeat HMI > 2,0 s khi đang có lệnh giữ Manual | Có (xóa toàn bộ lệnh Manual) | `Proposed_Fault` |
| 12 | `16#1000` | Từ chối áp dụng công thức | `RecipeApplyState = 2` (đang chạy) hoặc `3` (tham số ngoài dải) | Không | `Proposed_Fault` |
| 13 | `16#2000` | Nút `I_Start` kẹt mức cao | `I_Start = TRUE` liên tục >= 5,0 s | Không (chặn cạnh lặp) | `Proposed_Fault` |
| 14 | `16#4000` | Lỗi cảm biến đầu nhánh kẹt ON | `S_LeftEntry` hoặc `S_RightEntry` giữ `TRUE` liên tục >= 5,0 s | Có | `Proposed_Fault` |
| 15 | `16#8000` | Lỗi đồng bộ phân luồng / bộ đếm v4 | Xung đột cấu hình hướng ra v4 hoặc tràn bộ đếm Int (> 32000) | Cảnh báo | `Proposed_Fault` |

## 4. Hướng dẫn mô phỏng và tiêm lỗi trong Factory I/O

Factory I/O 2.5.10 cho phép tiêm lỗi trực tiếp lên từng cảm biến và cơ cấu chấp hành để kiểm thử phản ứng của PLC và HMI mà không cần sửa chương trình.

### 4.1. Ý nghĩa các chế độ tiêm lỗi trong Factory I/O

1. **OpenCircuit (Hở mạch / Đứt dây):** Ngắt tín hiệu giữa thiết bị mô phỏng và PLC. Với ngõ vào cảm biến hoặc nút nhấn, giá trị gửi về PLC bị giữ ở `FALSE`. Với ngõ ra cơ cấu, lệnh `TRUE` từ PLC không làm cơ cấu chạy.
2. **ShortCircuit (Chập mạch):** Cưỡng bức tín hiệu ở mức cao liên tục (`TRUE`), bất kể trạng thái vật lý trong scene.
3. **Force (Cưỡng bức thủ công):** Khóa một ngõ vào hoặc ngõ ra về giá trị `TRUE` hoặc `FALSE` do người kiểm thử chọn trong bảng tag của Factory I/O (nhãn tag đổi màu cam khi đang Force).

> Lưu ý quan trọng: Trước khi chạy kịch bản kiểm thử mới, kiểm tra danh sách tag trong Factory I/O để bảo đảm không còn tag cảm biến nào bị sót `OpenCircuit` hoặc `ShortCircuit`. Riêng `Emitter`, `Remover left`, `Remover right` trong scene hiện tại đang đặt `Force = TRUE` để tự cấp và thu hồi hàng; còn `Start` (`%I1.0`) đang bị `ShortCircuit = TRUE` và `UseForcedValue = TRUE` (cần ghi nhận khi thử nghiệm nút Start vật lý).

### 4.2. Kịch bản tiêm lỗi kiểm thử tiêu biểu

| Ca kiểm thử | Thiết bị trong Factory I/O | Thao tác tiêm lỗi | Phản ứng kỳ vọng trên PLC / HMI | Cách khôi phục |
|---|---|---|---|---|
| KT-01: Dừng khẩn cấp | `Emergency stop` (`I_EStop`, `%I1.3`) | Nhấn nút trên tủ ảo hoặc bật `OpenCircuit` | `M_Run` tắt ngay lập tức, `ManualPermit = FALSE`, `AlarmWord.%X0 = 1`, thanh cảnh báo ưu tiên trên `S00_Main` hiện lỗi dừng khẩn. | Gỡ `OpenCircuit` / xoay nhả nút E-Stop, kiểm tra `I_EStop = TRUE`, xác nhận trên `S04_Alarms` rồi khởi động lại. |
| KT-02: Quá thời gian nạp | `At load` (`S_Loaded`, `%I0.3`) hoặc `Load` (`Q_Load`, `%Q0.1`) | Bật `OpenCircuit` trên `S_Loaded` hoặc `Q_Load` khi đang chạy Auto | Pallet đứng kẹt tại cụm nạp; sau `CycleTimeout_Active` giây, `CycleTimedOut` bật `AlarmWord.%X1 = 1` và hiện cảnh báo quá thời gian. Lưu ý máy chưa tự dừng. | Bấm `DỪNG` trên `S01_Overview`, gỡ `OpenCircuit` trong Factory I/O, bấm `ĐẶT LẠI` để trả scene về ban đầu. |
| KT-03: Mâu thuẫn cảm biến chiều cao | `High sensor` (`S_High`, `%I0.0`) và `Low sensor` (`S_Low`, `%I0.1`) | Bật `ShortCircuit` trên `S_High` và `OpenCircuit` trên `S_Low` | Hệ thống hiện tại phân loại sai nhánh (tất cả bị ép theo trạng thái `S_High`). Khi triển khai `Proposed_Fault`, `AlarmWord.%X4` phải kích hoạt và dừng máy. | Gỡ lỗi trên cả hai cảm biến, kiểm tra lại đèn `S_High`/`S_Low` trên `S05_Settings`. |
| KT-04: Ùn tắc cuối nhánh | `Remover left` hoặc `Remover right` | Tắt `Force` (đặt về `FALSE`) trên Remover khi máy đang chạy | Thùng dồn ngược tại cuối nhánh, `S_LeftExit`/`S_RightExit` sáng liên tục trên `S05_Settings`. Kiểm tra khả năng phát hiện ùn tắc khi nâng cấp `AlarmWord.%X7`/`%X8`. | Bấm `DỪNG`, đặt lại `Force = TRUE` cho Remover, bấm `ĐẶT LẠI` để làm sạch băng tải. |
| KT-05: Mất tín hiệu Run của scene | Nút ▶ / ⏸ trên thanh công cụ Factory I/O | Bấm Pause hoặc Stop trên Factory I/O khi HMI đang mở | `I_FIO_Running (%I1.5)` về `FALSE`; PLC chặn khởi động Auto và tắt `ManualPermit` trên `S02_Control`. | Bấm ▶ Run trở lại trên Factory I/O, kiểm tra `I_FIO_Running = TRUE` trên `S05_Settings`. |
| KT-06: Kiểm tra kẹt `I_Start` | `Start` (`I_Start`, `%I1.0`) | Giữ nguyên trạng thái `ShortCircuit = TRUE` quan sát được trong scene | Bấm `DỪNG` rồi `KHỞI ĐỘNG` trên `S01_Overview`; dây chuyền vẫn khởi động bình thường nhờ PLC đã tách cạnh Start HMI riêng biệt. | Gỡ `ShortCircuit` và `UseForcedValue` trên `Start` nếu muốn kiểm thử nút Start vật lý trên tủ điện ảo. |

## 5. Bảng tra cứu ma trận lỗi đầy đủ

Chi tiết đầy đủ mã lỗi (`FLT-101` đến `FLT-408`), điều kiện kích hoạt, danh sách tag bị ảnh hưởng, bit `AlarmWord`, hành vi hiện tại và khuyến nghị xử lý được lưu trong file chuẩn CSV (UTF-8 có BOM, mở trực tiếp bằng Excel):

- [`fault_matrix.csv`](fault_matrix.csv)
