# Sổ tay vận hành hệ thống phân loại thùng cao/thấp (Operator SOP)

Tài liệu hướng dẫn quy trình vận hành chuẩn cho người vận hành và nhóm thuyết trình khi chạy mô phỏng dây chuyền phân loại thùng hàng theo chiều cao trên nền tảng PLC S7-1200, Factory I/O 2.5.10 và WinCC Unified PC Runtime.

## 1. Phạm vi và cấu hình hệ thống

Hệ thống mô phỏng dây chuyền băng tải hai nhánh phân loại thùng hàng theo chiều cao. Theo logic PLC hiện tại, **thùng cao chuyển sang nhánh phải** (`Count_Right`, `%MW22`) và **thùng thấp chuyển sang nhánh trái** (`Count_Left`, `%MW20`).

| Thành phần | Thông số cấu hình |
|---|---|
| Môi trường lập trình | TIA Portal V20 (STEP 7 và WinCC Unified Engineering) |
| PLC mô phỏng | `PLC_1` (`CPU 1211C DC/DC/DC`) chạy trên S7-PLCSIM V20 |
| Giao diện HMI | `HMI_2` (`MTP700 Unified Comfort`, độ phân giải 800 x 480), chạy thử qua WinCC Unified PC Runtime V20 Second Edition (WebRH trên Edge) |
| Kết nối truyền thông | `HMI_Connection_2` (PLC `192.168.0.1`, HMI `192.168.0.3`) |
| Mô hình 3D | Factory I/O 2.5.10, scene `Nhom2_IOFactory_Version1.factoryio` |

Luồng dữ liệu vận hành: **Factory I/O <-> Siemens S7-PLCSIM <-> PLC mô phỏng <-> WinCC Unified**.

## 2. Quy trình khởi động mô phỏng theo đúng thứ tự

Thực hiện tuần tự đúng 5 bước sau để bảo đảm tín hiệu PLC, Factory I/O và HMI đồng bộ trước khi chạy dây chuyền:

1. **Mở dự án trong TIA Portal V20:** Mở file `Nhom2_FactoryIO_Template_S7-1200_V20_Version1/Nhom2_FactoryIO_Template_S7-1200_V20_Version1.ap20` và giữ nguyên toàn bộ thư mục dự án đi kèm. Bảo đảm khối kết nối `MHJ-PLC-Lab-Function-S71200` vẫn nằm ở đầu `OB1`.
2. **Compile và chạy `PLC_1` trên S7-PLCSIM V20:** Biên dịch `PLC_1` (xử lý lỗi nếu có), mở mô phỏng, nạp chương trình vào S7-PLCSIM V20 và chuyển CPU sang trạng thái **RUN**.
3. **Kết nối Factory I/O 2.5.10:** Mở scene `Nhom2_FactoryIO_My Scenes_Version1/Nhom2_IOFactory_Version1.factoryio`. Vào mục **Drivers**, chọn **Siemens S7-PLCSIM** (model S7-1200 / PLCSIM V20), sau đó bấm **CONNECT** và chờ biểu tượng kết nối chuyển sang màu xanh.
4. **Bấm nút Run (▶) trên Factory I/O và giữ ở trạng thái Run:** Đây là thao tác bắt buộc vì HMI không tự bật scene. Khi scene chạy, tín hiệu `I_FIO_Running (%I1.5)` chuyển sang `TRUE`.
5. **Khởi động WinCC Unified PC Runtime (WebRH):** Biên dịch `HMI_2`, khởi chạy mô phỏng trên WinCC Unified PC Runtime V20, sau đó mở địa chỉ WebRH trên trình duyệt Microsoft Edge và đăng nhập tài khoản vận hành.

> Quy tắc an toàn đầu vào: Các tín hiệu thường đóng `I_Stop (%I1.2)` và `I_EStop (%I1.3)` phải ở mức `TRUE` khi mạch bình thường, và `I_FIO_Running (%I1.5)` phải `TRUE`. Không bỏ liên động và không force các đầu vào này để xử lý lỗi kết nối.

## 3. Bản đồ điều hướng 6 màn hình trong khung `S00_Main`

Màn hình gốc khởi động là `S00_Main` (800 x 480), giữ cố định phần khung chung và nạp 6 trang nội dung (800 x 312) vào cửa sổ `Main_Container`. Khi mới mở Runtime, `Main_Container` mặc định hiển thị `S06_About`.

### 3.1. Bố cục khung `S00_Main`

| Vùng hiển thị | Tọa độ (Left, Top, W x H) | Chức năng chính |
|---|---|---|
| Header và thanh trạng thái | `0, 0, 800 x 88` | Hiển thị kết nối **PLC** (theo Quality Code), trạng thái **Máy** (`DB_HMI.Sts_MachineRunning`, tổng hợp cả chạy tự động `M_Run` và các đầu ra chạy tay), **Chế độ** (Tự động / Bằng tay), tên người dùng và nút Login/Logout. |
| `Main_Container` | `0, 88, 800 x 312` | Vùng hiển thị nội dung của từng trang con (`S01` đến `S06`) theo tỷ lệ 1:1. |
| Thanh cảnh báo ưu tiên | `0, 400, 800 x 40` | Hiển thị dòng cảnh báo ưu tiên cao nhất hiện đang tác động (ví dụ: Dừng khẩn cấp `AlarmWord.%X0` hoặc Quá thời gian nạp/chuyển `AlarmWord.%X1`) kèm nút **XEM CẢNH BÁO** dẫn thẳng tới `S04_Alarms`. |
| Thanh điều hướng | `0, 440, 800 x 40` | Gồm 6 nút chọn màn hình, cập nhật biến nội bộ `HMI_Page` (1 đến 6) để tô sáng nút đang chọn và gọi `ChangeScreen` vào đường dẫn `~/Main_Container`. |

### 3.2. Danh sách 6 trang nội dung

| Giá trị `HMI_Page` | Nút điều hướng | Tên màn hình | Mục đích sử dụng |
|---:|---|---|---|
| 1 | `01 TỔNG QUAN` | `S01_Overview` | Sơ đồ công nghệ chữ T, điều khiển Khởi động/Dừng/Đặt lại chế độ Tự động, giám sát 5 đèn cảm biến/nhánh, bộ đếm sản lượng, mục tiêu và mức hoàn thành. |
| 2 | `02 ĐIỀU KHIỂN` | `S02_Control` | Chuyển chế độ Tự động/Bằng tay, điều khiển chạy/dừng/chạy nhấp cho 3 băng tải và nút giữ cho cụm nạp/xả/chuyển. |
| 3 | `03 ĐỒ THỊ` | `S03_Trends` | Đồ thị theo dõi trực tiếp sản lượng `HMI_Count_High` và `HMI_Count_Low` cùng các ô thống kê (hiện chưa xác nhận chạy thực tế trên Runtime). |
| 4 | `04 CẢNH BÁO` | `S04_Alarms` | Bảng danh sách cảnh báo đang tác động, lịch sử cảnh báo và thao tác xác nhận `ACK`. |
| 5 | `05 CÀI ĐẶT` | `S05_Settings` | Cài đặt 4 tham số thời gian, mở popup công thức `POP_RecipeTiming`, áp dụng tham số xuống PLC và giám sát 7 DI / 7 DQ. |
| 6 | `06 GIỚI THIỆU` | `S06_About` | Trang mở đầu giới thiệu đề tài, thiết bị/phần mềm và nút **VÀO TỔNG QUAN**. |

## 4. Quy trình vận hành chế độ Tự động (`Auto`) trên `S01_Overview`

1. Từ trang mở đầu `S06_About`, bấm **VÀO TỔNG QUAN** hoặc nút **01 TỔNG QUAN** trên thanh điều hướng.
2. Quan sát thanh Header trên `S00_Main`: xác nhận **PLC** đã kết nối (không báo mất/chờ dữ liệu) và không có cảnh báo dừng khẩn cấp trên thanh cảnh báo ưu tiên.
3. Nếu hệ thống đang ở chế độ **Bằng tay**, chuyển sang `02 ĐIỀU KHIỂN`, bảo đảm các băng tải đã dừng, rồi bấm chọn **TỰ ĐỘNG** (`FC_ModeSelect` chỉ cho phép đổi chế độ khi `M_Run = FALSE`).
4. Quay lại `01 TỔNG QUAN`, kiểm tra ô điều kiện cho phép đã sẵn sàng (`I_Stop = TRUE`, `I_EStop = TRUE`, `I_FIO_Running = TRUE`, không đang trong xung `ResetSystemActive`).
5. Bấm **KHỞI ĐỘNG** để chạy dây chuyền tự động (`M_Run = TRUE`).
6. Trong quá trình chạy, theo dõi sơ đồ chữ T và hàng 5 đèn tín hiệu bên dưới:
   - Cảm biến cao (`S_High`) và thấp (`S_Low`) hiển thị bit thô; thùng cao đi qua sẽ làm cả hai cảm biến cùng sáng.
   - Đèn có vật tại nhánh và đèn lệnh đầu ra mang ý nghĩa khác nhau; theo dõi song song với bộ đếm `Count_Right` (thùng cao) và `Count_Left` (thùng thấp), tổng sản lượng và tỷ lệ hoàn thành mục tiêu.
7. Khi cần tạm dừng dây chuyền, bấm **DỪNG** trên `S01_Overview` (`M_Run` về `FALSE`).

## 5. Quy trình vận hành chế độ Bằng tay (`Manual`) trên `S02_Control`

Chế độ Bằng tay dùng để thử nghiệm từng cơ cấu, xả thùng kẹt hoặc kiểm tra chiều quay băng tải.

### 5.1. Điều kiện chuyển và cho phép chạy tay (`ManualPermit`)

1. Dừng dây chuyền tự động (`M_Run = FALSE`).
2. Chuyển sang màn hình **02 ĐIỀU KHIỂN** (`S02_Control`).
3. Bấm chọn chế độ **BẰNG TAY** (`FC_ModeSelect`).
4. Kiểm tra đèn/ô báo điều kiện cho phép `ManualPermit` (do `FC_ManualEntry` tính toán): chỉ kích hoạt khi hệ thống đang ở chế độ Bằng tay, `I_Stop = TRUE`, `I_EStop = TRUE`, `I_FIO_Running = TRUE` và không có yêu cầu Đặt lại.

### 5.2. Thao tác điều khiển cơ cấu

- **Ba băng tải (`ConveyorEntry`, `ConveyorLeft`, `ConveyorRight`):** Mỗi băng tải có 3 nút đồng nhất là **CHẠY** (giữ chạy liên tục), **DỪNG** và **CHẠY NHẤP** (Jog, chỉ chạy trong lúc nhấn giữ).
- **Cụm nạp, xả và chuyển nhánh (`Load`, `Unload`, `TransferLeft`, `TransferRight`):** Hoạt động theo cơ chế **nút giữ** (nhấn giữ để cơ cấu chạy, nhả tay để dừng). PLC xử lý 4 lệnh này theo nguyên tắc loại trừ lẫn nhau để tránh xung đột chiều chuyển động.
- Nhãn thao tác trên `S02_Control` luôn gắn với cơ cấu vật lý TRÁI/PHẢI, không thay đổi tác dụng khi đổi công thức hướng ra v4.

### 5.3. Lưu ý an toàn và hiển thị trên `S02_Control`

- **Sự kiện `Cleared` khi rời trang:** Khi chuyển từ `S02_Control` sang trang khác, sự kiện `Cleared` tự động gửi lệnh dừng 3 băng tải và xóa các lệnh giữ. Tuy nhiên, PLC hiện **chưa có watchdog giám sát mất liên lạc HMI độc lập**. Vì vậy, người vận hành bắt buộc phải nhả hết nút giữ và bấm **DỪNG** các băng tải trước khi tắt trình duyệt hoặc ngắt mạng.
- **Độ trễ hiển thị khoảng 1 giây:** Trong bản thử nghiệm hiện tại, đèn và ô chữ trạng thái ba băng tải cập nhật chậm khoảng 1 giây so với thời điểm PLC ngắt đầu ra `%Q`. Cần chờ trạng thái ổn định trước khi bấm thao tác lặp, đồng thời nhớ rằng đèn `%Q` chỉ phản ánh lệnh PLC, không phải phản hồi cơ khí.

## 6. Quy trình chỉnh tham số và công thức trên `S05_Settings`

### 6.1. Bảng tham số hiện có và phần dự kiến v4

| Tham số | Tag nhập trong `DB_HMI` / HMI | Đơn vị | Khởi tạo | Giới hạn hợp lệ | Trạng thái |
|---|---|---|---:|---|---|
| Trễ nạp thùng | `Edit_DelayLoad_s` | s | 1,0 | 0 đến 5 | `Verified` |
| Giữ chuyển nhánh trái | `Edit_DelayLeft_s` | s | 2,0 | 0,5 đến 5 | `Verified` |
| Giữ chuyển nhánh phải | `Edit_DelayRight_s` | s | 2,0 | 0,5 đến 5 | `Verified` |
| Timeout nạp/chuyển | `Edit_CycleTimeout_s` | s | 15,0 | 5 đến 60 | `Verified` |
| Hướng ra thùng thấp | `HMI_Edit_LowRoute` (`TL_Route`) | Int | 1 (`NHÁNH TRÁI`) | 1 hoặc 2 | `Proposed_V4` |
| Hướng ra thùng cao | `HMI_Edit_HighRoute` (`TL_Route`) | Int | 2 (`NHÁNH PHẢI`) | 1 hoặc 2 | `Proposed_V4` |

Lưu ý: Hai tham số `DelayLeft` và `DelayRight` luôn gắn với cơ cấu chuyển TRÁI/PHẢI vật lý, không đổi ý nghĩa khi mở rộng chọn hướng ra bản v4.

### 6.2. Các bước chỉnh sửa và áp dụng công thức

1. **Dừng hoàn toàn dây chuyền:** Bấm **DỪNG** ở chế độ Tự động (`M_Run = FALSE`) và bảo đảm không còn cơ cấu nào đang chạy ở chế độ Bằng tay.
2. **Nạp giá trị vào biến nháp (chọn một trong hai cách):**
   - **Cách A (Nhập trực tiếp):** Nhập giá trị vào từng ô IO field trên `S05_Settings` (định dạng một chữ số thập phân) và nhấn phím **Enter** để xác nhận từng ô.
   - **Cách B (Dùng công thức):** Bấm nút **CÔNG THỨC** để mở popup `POP_RecipeTiming` (`PSC_TransferTiming`, kiểu `PS_TransferTiming`). Chọn hoặc tạo bản ghi công thức, sau đó bấm **Write to PLC** để nạp giá trị vào các biến nháp, rồi đóng popup.
3. **Áp dụng xuống PLC:** Bấm nút **ÁP DỤNG** trên `S05_Settings` để gửi `DB_HMI.ReqRecipeApply`. Khối `FC_ApplyRecipe` sẽ kiểm tra đồng thời `M_Run = FALSE` và toàn bộ giới hạn tham số trước khi ghi sang các biến đang dùng (`*_Active`). Không có tình trạng áp dụng một phần nếu có một giá trị sai.
4. **Kiểm tra kết quả áp dụng:** Đối chiếu giá trị **đang dùng** hiển thị trên `S05_Settings` và dòng trạng thái tương ứng với `DB_HMI.RecipeApplyState`:

| `RecipeApplyState` | Thông báo trên HMI | Ý nghĩa và hành động |
|---:|---|---|
| `0` | `CHỜ ÁP DỤNG` / khởi tạo | Giá trị nháp khác giá trị đang dùng hoặc chưa bấm áp dụng. |
| `1` | `ĐANG DÙNG` | PLC đã chấp nhận và cập nhật toàn bộ nhóm tham số. |
| `2` | `HÃY DỪNG MÁY` | PLC từ chối vì dây chuyền tự động đang chạy (`M_Run = TRUE`). Dừng máy rồi bấm **ÁP DỤNG** lại. |
| `3` | `THAM SỐ SAI` | PLC từ chối vì có ít nhất một tham số ngoài dải hợp lệ. Kiểm tra lại giới hạn và nhập lại. |

> Lưu ý khi chuyển máy hoặc nâng cấp công thức: Các bản ghi công thức tạo trong Runtime cần **Export/Import** riêng khi chuyển sang máy tính khác. Với các bản ghi cũ chỉ lưu `DelayLeft`/`DelayRight`, cần bổ sung đầy đủ `DelayLoad` và `CycleTimeout` (và hai hướng ra khi nâng cấp v4) rồi lưu lại trước khi dùng.

## 7. Quy trình theo dõi Đồ thị (`S03_Trends`) và xử lý Cảnh báo (`S04_Alarms`)

### 7.1. Theo dõi Đồ thị trên `S03_Trends`

- Trang `S03_Trends` bố trí vùng Trend control theo dõi trực tiếp hai bộ đếm `HMI_Count_High` và `HMI_Count_Low` cùng ba ô sản lượng tổng hợp.
- Tình trạng hiện tại: Đã hướng dẫn gắn tag vào Trend control nhưng **chưa xác nhận đồ thị chạy thực tế trong Runtime**. Nếu có yêu cầu xem lại lịch sử dài hạn, cần cấu hình thêm Logging tag trong WinCC Unified.

### 7.2. Xử lý Cảnh báo trên `S04_Alarms`

1. Khi thanh cảnh báo ưu tiên trên `S00_Main` hiện thông báo bất thường, bấm **XEM CẢNH BÁO** hoặc nút **04 CẢNH BÁO** để mở `S04_Alarms`.
2. Đọc thời gian phát sinh, nội dung và trạng thái cảnh báo trên bảng Alarm control.
3. Dùng hai nút chế độ xem ở hàng dưới để chuyển giữa **ĐANG TÁC ĐỘNG** (Active alarms) và **LỊCH SỬ** (Alarm history, chỉ dùng khi đã cấu hình lưu trữ).
4. Chọn dòng cảnh báo tương ứng và bấm **XÁC NHẬN (ACK)** để ghi nhận đã tiếp nhận cảnh báo.

> Nguyên tắc bắt buộc: Thao tác **XÁC NHẬN (ACK)** chỉ xác nhận cảnh báo trên giao diện HMI. **ACK KHÔNG xóa điều kiện lỗi trong PLC, KHÔNG reset dây chuyền, KHÔNG xóa bộ đếm và KHÔNG xóa lịch sử cảnh báo.** Người vận hành bắt buộc phải khắc phục nguyên nhân gốc dưới hiện trường/Factory I/O trước khi khởi động lại.

## 8. Quy trình `ĐẶT LẠI` (`RESET`) toàn hệ thống và khôi phục sau sự cố

### 8.1. Cơ chế nút `ĐẶT LẠI` (`RESET`) trên `S01_Overview`

Khi bấm **ĐẶT LẠI** trên `S01_Overview`:

1. HMI gửi yêu cầu `DB_HMI.ReqResetSystem` xuống PLC.
2. `FC_ResetSystem` thực thi ngay đầu vòng quét, bật `ResetSystemActive` để chặn chạy và đưa cả hai bộ đếm `Count_Left` / `Count_Right` về `0` qua chân `R` của bộ đếm `CTU`.
3. `FB_CycleTiming` tạo xung dài 500 ms ra ngõ ra `Q_FIO_Reset (%Q1.2)`, nối tới actuator **FACTORY I/O (Reset)** để trả toàn bộ thùng hàng và scene về trạng thái ban đầu.
4. Hệ thống trở về chế độ **Tự động**, trạng thái **Dừng**, chờ lệnh **KHỞI ĐỘNG** mới. Các tham số thời gian đang dùng và giá trị mục tiêu được giữ nguyên.

### 8.2. Quy trình khôi phục từng bước theo loại sự cố

#### Sự cố 1: Dừng khẩn cấp (E-Stop, `AlarmWord.%X0 = 1`)

1. Kiểm tra hiện trường/scene Factory I/O và loại bỏ nguyên nhân gây mất an toàn.
2. Xoay nhả nút dừng khẩn cấp trên tủ điện ảo (hoặc gỡ `OpenCircuit` trên `I_EStop` trong Factory I/O).
3. Mở `S05_Settings` kiểm tra đèn `I_EStop (%I1.3)` đã sáng (`TRUE`) và `I_Stop (%I1.2)` ở mức `TRUE`.
4. Mở `S04_Alarms`, xác nhận (`ACK`) cảnh báo nếu cần và kiểm tra dòng cảnh báo dừng khẩn đã hết tác động.
5. Quay lại `S01_Overview`, bấm **ĐẶT LẠI** (nếu cần làm sạch hàng trên băng tải) rồi bấm **KHỞI ĐỘNG**.

#### Sự cố 2: Kẹt hàng hoặc quá thời gian nạp/chuyển (Timeout, `AlarmWord.%X1 = 1`)

1. Vì `CycleTimedOut` hiện **không tự dừng máy**, lập tức bấm **DỪNG** trên `S01_Overview` để ngắt động cơ tránh ép tải.
2. Quan sát vị trí thùng kẹt tại bàn chuyển `S_Loaded` trong Factory I/O.
3. Nếu cần xử lý thủ công, chuyển sang `S02_Control`, chọn **BẰNG TAY** và dùng nút giữ `Unload` / `TransferLeft` / `TransferRight` để giải phóng thùng kẹt, sau đó chuyển lại **TỰ ĐỘNG**.
4. Nếu chạy mô phỏng thử nghiệm, quay về `S01_Overview` và bấm **ĐẶT LẠI** để trả scene về trạng thái sạch ban đầu.
5. Kiểm tra lại `Edit_CycleTimeout_s` trên `S05_Settings` nếu timeout xảy ra lặp lại khi không có kẹt cơ khí.

#### Sự cố 3: Lỗi cảm biến (kẹt ON/OFF hoặc mâu thuẫn tín hiệu)

1. Bấm **DỪNG** dây chuyền trên `S01_Overview`.
2. Mở `S05_Settings` để quan sát trực tiếp 7 đèn DI (`S_High`, `S_Low`, `S_Pallet`, `S_Loaded`, `S_LeftEntry`, `S_RightEntry`...).
3. Trong Factory I/O, kiểm tra danh sách tag xem có cảm biến nào đang bị bật `OpenCircuit`, `ShortCircuit` hoặc `Force` (màu cam) ngoài ý muốn hay không.
4. Gỡ bỏ trạng thái lỗi trên cảm biến, xác nhận đèn DI trên `S05_Settings` phản hồi đúng khi có/không có thùng, sau đó bấm **ĐẶT LẠI** và chạy lại.

#### Sự cố 4: Mất kết nối `HMI_Connection_2` hoặc Factory I/O ngừng Run

1. Kiểm tra cửa sổ S7-PLCSIM V20: bảo đảm CPU đang ở chế độ **RUN** (đèn xanh) và địa chỉ PLC đúng `192.168.0.1`.
2. Kiểm tra Factory I/O 2.5.10: xác nhận driver **Siemens S7-PLCSIM** đang **CONNECT** và nút **Run (▶)** đang bật (`I_FIO_Running = TRUE`).
3. Kiểm tra WinCC Unified PC Runtime Manager và tải lại trang WebRH trên Edge nếu mất kết nối `HMI_Connection_2`.
4. Sau khi thanh Header trên `S00_Main` báo kết nối **PLC** ổn định trở lại, kiểm tra lại trạng thái máy trên `S01_Overview` trước khi cho chạy tiếp.

## 9. Checklist kiểm tra nhanh trước khi chạy ca hoặc thuyết trình

| STT | Hạng mục kiểm tra | Tiêu chí đạt | Đánh dấu |
|---:|---|---|:---:|
| 1 | TIA Portal V20 và S7-PLCSIM V20 | `PLC_1` đã nạp chương trình, `MHJ-PLC-Lab-Function-S71200` ở đầu `OB1`, CPU ở trạng thái `RUN`. | [ ] |
| 2 | Kết nối Factory I/O 2.5.10 | Đúng scene `Nhom2_IOFactory_Version1.factoryio`, driver `Siemens S7-PLCSIM` đã `CONNECT` màu xanh. | [ ] |
| 3 | Trạng thái chạy scene | Đã bấm nút **Run (▶)** trên Factory I/O và `I_FIO_Running (%I1.5) = TRUE`. | [ ] |
| 4 | Kiểm tra tiêm lỗi sót trong Factory I/O | Không có cảm biến hoặc cơ cấu nào bị sót `OpenCircuit`/`ShortCircuit`; `Emitter`, `Remover left/right` đang hoạt động bình thường. | [ ] |
| 5 | Kết nối HMI WebRH | `S00_Main` mở được trên trình duyệt, `HMI_Connection_2` có dữ liệu thật, không báo mất kết nối. | [ ] |
| 6 | Mạch an toàn đầu vào | Trên `S05_Settings`, `I_Stop (%I1.2) = TRUE`, `I_EStop (%I1.3) = TRUE`, thanh cảnh báo ưu tiên không có lỗi E-Stop. | [ ] |
| 7 | Tham số công thức đang dùng | Kiểm tra 4 tham số trên `S05_Settings` (mặc định: Trễ nạp `1,0 s`, Trái `2,0 s`, Phải `2,0 s`, Timeout `15,0 s`) và trạng thái **ĐANG DÙNG**. | [ ] |
| 8 | Chạy thử 1 chu trình ngắn | Bấm **ĐẶT LẠI**, bấm **KHỞI ĐỘNG** trên `S01_Overview`, xác nhận thùng cao sang phải (`Count_Right` tăng), thùng thấp sang trái (`Count_Left` tăng). | [ ] |
