# Báo cáo tiến độ dự án HMI băng tải phân loại

**Nhóm thực hiện:** Nhóm 2
**Cập nhật thủ công:** 03/12/2026, múi giờ Asia/Saigon
**Kho mã:** [duc2605/HMI](https://github.com/duc2605/HMI)

## 1. Phạm vi và mức xác nhận

Dự án hiện dùng **WinCC Unified**, không camera, mô phỏng PLC S7-1200 và scene Factory I/O hai nhánh phân loại thùng cao/thấp. Quy trình Comfort/Advanced, video và launcher trong báo cáo tháng 10 là lịch sử, không còn là hướng triển khai hiện tại.

Báo cáo dựa trên ảnh Runtime/PLC và các lượt thử do người thực hiện ghi nhận. Đã thử Tổng quan, Đặt lại scene và điều khiển bằng tay trên máy phát triển. Độ trễ hiển thị ở S02 và đồ thị S03 còn cần xác nhận. Chưa có biên bản thử toàn bộ trên thiết bị thật hoặc chạy dài hạn.

## 2. Cấu hình hiện tại

| Thành phần | Cấu hình/vai trò |
|---|---|
| TIA Portal | V20, WinCC Unified Engineering |
| PLC | `PLC_1 — CPU 1211C DC/DC/DC`, S7-PLCSIM V20 |
| HMI đang phát triển | `HMI_2 — MTP700 Unified Comfort`, 800 × 480 |
| HMI chạy thử trên PC | WinCC Unified PC Runtime V20 Second Edition, WebRH trên Edge |
| Kết nối HMI–PLC | `HMI_Connection_2`; PLC 192.168.0.1, HMI 192.168.0.3 |
| Mô hình | Factory I/O 2.5.10, scene `Nhom2_IOFactory_Version1.factoryio` |
| Khởi động mô phỏng | Bấm ▶ trên Factory I/O trước, sau đó Start/Stop trên HMI |

Luồng dữ liệu: **Factory I/O ↔ Siemens S7-PLCSIM ↔ PLC mô phỏng ↔ WinCC Unified**.

## 3. Tiến độ theo màn hình

| Màn hình | Kết quả hiện có | Mức xác nhận/phần còn lại |
|---|---|---|
| **S00_Main — Khung chung** | Thanh trạng thái PLC/máy/chế độ, đăng nhập, cảnh báo ưu tiên và sáu nút điều hướng. `Main_Container` hiển thị trang con. | Có ảnh chạy thử. S00 là màn hình khởi động, `S06_About` là nội dung mở đầu. |
| **S01_Overview — Tổng quan** | Sơ đồ phân loại, cảm biến, Khởi động/Dừng/Đặt lại, bộ đếm, mục tiêu và mức hoàn thành. | Đã thử khởi động, dừng và trả scene về ban đầu. Bộ đếm vẫn theo nhánh vật lý. |
| **S02_Control — Điều khiển** | Tự động/Bằng tay, Chạy/Dừng/Chạy nhấp cho ba băng tải, nút giữ cho nạp/xả/chuyển trái/phải, báo điều kiện và trạng thái đầu ra. | Đã thử chuyển chế độ và điều khiển. Người thực hiện báo đèn và ô trạng thái băng tải cập nhật trễ khoảng 1 giây. |
| **S03_Trends — Đồ thị** | Có bố cục với chỗ đặt đồ thị và ba ô sản lượng. Đã hướng dẫn gắn `HMI_Count_High` và `HMI_Count_Low` vào Trend control. | Chưa xác nhận đồ thị chạy trong Runtime. Lưu lịch sử cần cấu hình nhật ký nếu có yêu cầu. |
| **S04_Alarms — Cảnh báo** | Có trang riêng. Cảnh báo ưu tiên xem được từ khung chung. | Cần hoàn thiện danh sách cảnh báo, thao tác xác nhận và kiểm tra phát/hết cảnh báo. |
| **S05_Settings — Cài đặt** | Tái sử dụng giám sát 7 DI/7 DQ, bốn ô thời gian, giá trị đang dùng và popup công thức. | Đã thử công thức thời gian ở bố cục trước. Cần kiểm tra lại trên S05 sau khi chuyển trang. Chọn nhánh ra cho từng loại thùng còn trong kế hoạch. |
| **S06_About — Giới thiệu** | Giới thiệu đề tài và thiết bị. | Bảng tên thành viên để trống theo thống nhất, sẽ điền khi có danh sách. |

Màu trung tính là quy ước thiết kế theo hướng ISA-101, không phải bộ RGB bắt buộc của tiêu chuẩn.

## 4. Tổng quan, đặt lại và điều khiển

### S01 — Tổng quan

- Tách hai bộ bắt cạnh Start vật lý và HMI; xử lý trường hợp Start vật lý giữ TRUE khiến HMI không tạo cạnh khởi động.
- `M_Run` biểu diễn chạy tự động. Trạng thái **Máy** trên `S00_Main` dùng `DB_HMI.Sts_MachineRunning`, tổng hợp `M_Run` và các đầu ra cơ cấu để hiển thị cả khi có lệnh chạy tay.
- Cảm biến cao/thấp hiển thị bit thô; thùng cao có thể làm cả hai tác động. Đèn có vật tại nhánh và đèn lệnh đầu ra mang ý nghĩa khác nhau.
- Thùng cao → phải → `Count_Right (%MW22)`; thùng thấp → trái → `Count_Left (%MW20)`. Bộ đếm kiểu Int, reset qua PLC.
- Tổng sản lượng/phần trăm lấy từ giá trị thực. Mục tiêu 40/20 từng dùng để thử, không phải số liệu năng suất nghiệm thu.
- Chất lượng tag dùng cho trạng thái mất/chờ dữ liệu; chưa có heartbeat độc lập xác nhận PLC còn quét.
- Cảnh báo ưu tiên và đăng nhập nằm trên `S00_Main`. Tên người dùng lấy từ Runtime.

### Đặt lại dây chuyền và scene

Nút **ĐẶT LẠI** gửi `DB_HMI.ReqResetSystem`. `FC_ResetSystem` xử lý yêu cầu ở đầu vòng quét. `ResetSystemActive` chặn chạy và đưa hai bộ đếm về 0 qua chân `R` của CTU. `FB_CycleTiming` tạo xung 500 ms ở `Q_FIO_Reset (%Q1.2)`, nối tới actuator **FACTORY I/O (Reset)** trong driver.

Nhóm đã thử trả scene và các thùng về trạng thái ban đầu. HMI trở về Tự động, dây chuyền dừng và chờ lệnh khởi động mới. Tham số thời gian và mục tiêu đang dùng được giữ lại.

### S02 — Điều khiển bằng tay và báo trạng thái

- `FC_ModeSelect` xử lý yêu cầu chuyển chế độ khi tự động đang dừng. `FC_ManualEntry` tính `ManualPermit` từ chế độ, điều kiện Stop/dừng khẩn, trạng thái chạy của Factory I/O và yêu cầu đặt lại.
- Ba băng tải có lệnh Chạy/Dừng và Chạy nhấp. Nạp, Xả, Chuyển trái và Chuyển phải hoạt động khi giữ nút. Khối PLC xử lý bốn lệnh cơ cấu theo nguyên tắc loại trừ nhau.
- Khi rời S02, sự kiện `Cleared` gửi yêu cầu dừng băng tải và xóa các lệnh giữ. Chưa có cơ chế giám sát mất liên lạc HMI độc lập cho lệnh giữ.
- Đèn và ô chữ theo dõi lệnh đầu ra PLC. Ba nút Chạy/Dừng/Chạy nhấp dùng màu cố định theo thiết kế. Cần thử lại chu kỳ đọc 100 ms trên các tag đầu ra và kiểm tra trigger của ô chữ trước khi chốt độ trễ.

## 5. S05 — Tham số, công thức và thời gian

| Tham số | Biến nhập Real trong `DB_HMI` | Biến đang dùng Time | Giới hạn (s) |
|---|---|---|---|
| Trễ nạp | `Edit_DelayLoad_s` | `DelayLoad_Active` | 0–5 |
| Giữ chuyển trái | `Edit_DelayLeft_s` | `DelayLeft_Active` | 0,5–5 |
| Giữ chuyển phải | `Edit_DelayRight_s` | `DelayRight_Active` | 0,5–5 |
| Timeout nạp/chuyển | `Edit_CycleTimeout_s` | `CycleTimeout_Active` | 5–60 |

Các ô nhập là IO field, Mode Input/output, một chữ số thập phân. Các biến DInt `DelayLoad_Active_ms`, `DelayLeft_Active_ms`, `DelayRight_Active_ms`, `CycleTimeout_Active_ms` cung cấp giá trị đọc lại cho HMI.

`FC_ApplyRecipe` nhận rồi xóa `ReqRecipeApply`; kiểm tra cả bốn giá trị trước khi chuyển giây sang Time. Toàn bộ nhóm được áp dụng cùng nhau khi `M_Run = FALSE`.

| `RecipeApplyState` | Ý nghĩa |
|---|---|
| 0 | Khởi tạo/chưa có kết quả mới |
| 1 | PLC đã chấp nhận |
| 2 | Từ chối vì tự động đang chạy |
| 3 | Từ chối vì có tham số ngoài giới hạn |

HMI so sánh giá trị nháp/đang dùng để hiện **ĐANG DÙNG / CHỜ ÁP DỤNG / HÃY DỪNG MÁY / THAM SỐ SAI**. Nút ÁP DỤNG có điều kiện chất lượng dữ liệu, máy dừng và tham số hợp lệ; PLC kiểm tra độc lập khi nhận yêu cầu.

Popup `POP_RecipeTiming` chứa `PSC_TransferTiming`, dùng Simple tag `PS_TransferTiming`. **Write to PLC** ghi vào biến nháp. Nút **ÁP DỤNG** trên S05 yêu cầu PLC kiểm tra và cập nhật giá trị đang dùng. Công thức cũ cần bổ sung trễ nạp và timeout rồi lưu lại. Bản ghi tạo trong Runtime cần Export/Import riêng khi chuyển máy.

Một số nhãn hệ thống còn Đức/Anh do phiên bản đang cài; giữ bản hiện tại, bổ sung tên tham số/hướng dẫn tiếng Việt.

### Logic trễ nạp và timeout

`FB_CycleTiming`, instance `DB_CycleTiming`, được gọi sau logic `M_Loading`, trước điều khiển `Q_Load`:

- TON trễ nạp chạy khi `M_Run AND M_Loading`, xuất `LoadDelayDone`.
- Nhánh tự động của `Q_Load` dùng `M_Loading AND DB_HMI.LoadDelayDone`. Kết quả được kết hợp với lệnh nạp bằng tay tại đầu ra.
- Sau khi hết trễ, băng tải đầu vào và cơ cấu nạp chạy để pallet tới vị trí đã nạp. Điều kiện của nhánh tự động của băng tải đầu vào là:

  ```text
      M_Run
      AND NOT (S_Loaded OR M_GoLeft OR M_GoRight)
      AND (NOT M_Loading OR DB_HMI.LoadDelayDone)
  ```

- TON timeout xét trạng thái bận gồm `M_Loading`, `M_GoLeft`, `M_GoRight` và lệnh chuyển trái/phải.
- `CycleTimedOut` ghi `AlarmWord.%X1`. Cảnh báo **không chốt**, hết khi điều kiện timer hết; **không tự dừng máy**.
- Đây là giám sát nạp/chuyển, chưa bao phủ hành trình tới cuối hai nhánh.

Điều kiện áp dụng công thức hiện kiểm tra `M_Run`, nên trước khi áp dụng cần dừng cả các cơ cấu chạy tay. Khi bổ sung chọn nhánh ra, cần kiểm tra thêm cơ cấu đang hoạt động và kiện đang di chuyển trong dây chuyền.

## 6. I/O và liên động tham chiếu

| Địa chỉ | PLC tag | Chức năng |
|---|---|---|
| `%I0.0` / `%I0.1` | `S_High` / `S_Low` | Cảm biến cao/thấp |
| `%I0.2` / `%I0.3` | `S_Pallet` / `S_Loaded` | Có pallet/đã nạp |
| `%I0.4` / `%I0.5` | `S_LeftEntry` / `S_LeftExit` | Đầu/cuối nhánh trái |
| `%I0.6` / `%I0.7` | `S_RightEntry` / `S_RightExit` | Đầu/cuối nhánh phải |
| `%I1.0` / `%I1.1` | `I_Start` / `I_Reset` | Khởi động/reset |
| `%I1.2` | `I_Stop` | TRUE khi mạch Stop bình thường |
| `%I1.3` | `I_EStop` | TRUE khi mạch dừng khẩn bình thường |
| `%I1.5` | `I_FIO_Running` | Scene đang Run |
| `%Q0.0` | `Q_ConveyorEntry` | Băng tải đầu vào |
| `%Q0.1` / `%Q0.2` | `Q_Load` / `Q_Unload` | Nạp/xả |
| `%Q0.3` / `%Q0.4` | `Q_TransferLeft` / `Q_TransferRight` | Chuyển trái/phải |
| `%Q0.5` / `%Q0.6` | `Q_ConveyorLeft` / `Q_ConveyorRight` | Băng tải trái/phải |
| `%Q1.2` | `Q_FIO_Reset` | Xung đặt lại scene qua actuator của Factory I/O |

`M_Run = %M10.0`, `M_Loading = %M10.1`, `M_HighBox = %M10.2`, `M_GoRight = %M10.3`, `M_GoLeft = %M10.4`.

`AlarmWord.%X0 = NOT I_EStop`; `AlarmWord.%X1 = CycleTimedOut`. Đèn `%Q` là lệnh PLC, không phải phản hồi cơ khí. Không bỏ/force liên động Stop và dừng khẩn để sửa lỗi kết nối.

## 7. Lỗi đã xử lý và giới hạn

| Vấn đề | Kết quả/giới hạn |
|---|---|
| WebRH từng lỗi IIS 500.19 | Người thực hiện đã mở được Runtime; chưa xác định chắc thao tác sửa dứt điểm. Script IIS trong repo là tài liệu cũ, không tự chạy lại |
| Driver có dấu kết nối nhưng input luôn FALSE | Sau khi cài Factory I/O 2.5.10, người thực hiện xác nhận vận hành được |
| HMI hiện chạy nhưng scene chưa Run | Giữ bấm ▶ thủ công, `I_FIO_Running` tham gia điều kiện tự động; không triển khai tự bật scene |
| Trễ nạp/Timeout chỉ là dấu “—” | Đã thay bằng IO field và logic PLC tương ứng |
| Bảng công thức không nhìn đủ hàng | Đã hướng dẫn tăng vùng hiển thị/popup, chỉnh hàng và cuộn về đầu; người thực hiện chuyển bước tiếp theo |
| Pallet đứng sau khi thêm trễ | Đã sửa inlet theo `NOT M_Loading OR LoadDelayDone`, người thực hiện xác nhận tiếp tục |
| Timeout chỉ hiện cảnh báo chung | Đã hướng dẫn ưu tiên bit 1 thành thông báo quá thời gian cụ thể |
| Trạng thái S02 đổi trễ | Đã ghi nhận khoảng 1 giây ở đèn và ô chữ. Cần phân biệt độ trễ hiển thị với thời điểm PLC tắt đầu ra. |

## 8. Công việc tiếp theo

1. Kiểm tra độ trễ đèn và chữ trên S02 với ba băng tải. So sánh thời điểm đầu ra PLC tắt, cơ cấu trong Factory I/O dừng và HMI đổi trạng thái.
2. Hoàn thiện đồ thị S03 và danh sách cảnh báo S04. Thử hai bộ đếm thay đổi trên đồ thị và thử phát/xác nhận/hết cảnh báo theo tín hiệu PLC.
3. Kiểm tra lại quy trình áp dụng bốn tham số trên S05. Bổ sung lựa chọn trái/phải cho từng loại thùng, điều kiện đổi công thức và bộ đếm theo loại thùng khi thay hướng.
4. Điền danh sách thành viên S06, hoàn thiện nhãn tiếng Việt và lưu ảnh chạy thử các trang. Triển khai bản tiếng Anh khi có yêu cầu.
5. Thử clone sang thư mục hoặc máy khác, tạo lại Runtime và kết nối, xuất công thức Runtime riêng để bàn giao.

Chưa xác nhận máy thứ hai, PLC/HMI vật lý, phân quyền đầy đủ hay ổn định dài hạn. Không đặt tỷ lệ hoàn thành hoặc số liệu năng suất khi chưa đo và thống nhất tiêu chí.

## 9. Lưu trữ và tài liệu

Kho mã lưu dự án TIA, scene, dữ liệu PLCSIM, ảnh nền và tài liệu. Lưu dự án trong TIA trước khi commit để đưa thay đổi trên đĩa vào Git.

Xem [README](README.md) để mở và chạy mô phỏng. [Ghi chú v4](HMI_Unified_ScreenWindow_2026-11-27/Docs/THAY_DOI_V4.md) và [bảng vị trí](HMI_Unified_ScreenWindow_2026-11-27/Docs/Vi_tri_doi_tuong.csv) mô tả bộ nền đã thay thế `HMI_ISA101_Redesign`.

Phần tự động bên dưới ghi lịch sử Git tại lần chạy workflow gần nhất. Các commit đẩy lên với `[skip ci]` sẽ được ghi nhận vào lần workflow chạy tiếp theo. Kết quả thử nghiệm được cập nhật ở phần thủ công phía trên.

<!-- AUTO-PROGRESS:START -->
## Cập nhật tự động từ GitHub

> Mục này phản ánh lịch sử Git. Đánh giá hoàn thành và kết quả chạy thử ở các phần bên dưới thuộc mốc đánh giá thủ công, cần được nhóm xác nhận lại khi có thay đổi.

- **Thời điểm commit nguồn mới nhất:** 03/12/2026 19:29 (UTC+7).
- **Phiên bản nguồn:** [`9823d8d`](https://github.com/macminhtuan131/HMI_Project/commit/9823d8dce2559726e33c21b328e94cc8519baebb).
- **Nội dung cập nhật:** Delete obsolete conversion logs and documentation files related to HMI project improvements, including ConversionLog, LICH\_SU\_CHAT\_HMI, and TIEP\_TUC\_HMI, to streamline project resources and focus on current development efforts..

### 15 thay đổi gần nhất của người phát triển

Nội dung dưới đây lấy từ thông điệp commit do người thực hiện ghi, chưa phải kết quả nghiệm thu tự động.

| Ngày (UTC+7) | Commit | Nội dung | Ghi chú/kết quả do người thực hiện ghi |
|---|---|---|---|
| 03/12/2026 | [`9823d8d`](https://github.com/macminhtuan131/HMI_Project/commit/9823d8dce2559726e33c21b328e94cc8519baebb) | Delete obsolete conversion logs and documentation files related to HMI project improvements, including ConversionLog, LICH\_SU\_CHAT\_HMI, and TIEP\_TUC\_HMI, to streamline project resources and focus on current development efforts. | Chưa ghi thêm |
| 03/12/2026 | [`6b3cc9a`](https://github.com/macminhtuan131/HMI_Project/commit/6b3cc9a0f36e82a878ce2394bcca516eb76a478d) | Cap nhat README va bao cao tien do HMI \[skip ci\] | Chưa ghi thêm |
| 03/12/2026 | [`f90c420`](https://github.com/macminhtuan131/HMI_Project/commit/f90c4200195cbc8cfa1ef6ecc7cc57da2c8b40c1) | Cap nhat HMI va xoa bo giao dien cu \[skip ci\] | Chưa ghi thêm |
| 03/12/2026 | [`f629639`](https://github.com/macminhtuan131/HMI_Project/commit/f6296397a3327e9be18552b4408ade6c699b4e51) | Cap nhat du an TIA va giao dien HMI \[skip ci\] | Chưa ghi thêm |
| 19/11/2026 | [`6635d50`](https://github.com/macminhtuan131/HMI_Project/commit/6635d506a96e820952d0df08b113e4e892f6be86) | Update WinCC Unified project and S01/S02 documentation | Replace legacy camera/Advanced instructions with the Unified workflow. Record four S02 timing parameters, recipe draft/apply behavior, timeout limits, and Factory I/O 2.5.10 startup. Mark S03 mode selection as instructed but not yet verified. Include saved native project changes and design assets; exclude local backups, generated Unified runtime context, locks, and private certificates. Documentation checks passed; TIA build/runtime were not rerun for this commit. |
| 23/10/2026 | [`e080989`](https://github.com/macminhtuan131/HMI_Project/commit/e080989d6f29a68a43387660ecb7ead5eafeb62e) | Cap nhat toan bo du an HMI va bao cao tu dong | Cap nhat du lieu du an TIA, Runtime va script camera hien tai. |
| 23/10/2026 | [`e51e7e2`](https://github.com/macminhtuan131/HMI_Project/commit/e51e7e220c2b8d4cc9e946160132175802b6aa3c) | Them tu dong cap nhat bao cao tien do | Chưa ghi thêm |
| 21/10/2026 | [`7f00733`](https://github.com/macminhtuan131/HMI_Project/commit/7f0073394dc999ed2862ca05af9a3c852ab2d10c) | Update HMI project, portable runtime, AutoSync and README | Chưa ghi thêm |
| 07/10/2026 | [`1c8c3f7`](https://github.com/macminhtuan131/HMI_Project/commit/1c8c3f70d177834d332e3389013822d5ffe482e3) | Clean up README content | Removed inappropriate text and cleaned up the README. |
| 07/10/2026 | [`ed9cb5d`](https://github.com/macminhtuan131/HMI_Project/commit/ed9cb5deed55f8835219773946f842be6e6cceb9) | Update README.md | Chưa ghi thêm |
| 29/09/2026 | [`304e817`](https://github.com/macminhtuan131/HMI_Project/commit/304e81744a6f8f9e0454962cbddc9d4b80932d59) | Update README.md | Chưa ghi thêm |
| 29/09/2026 | [`eb07dc5`](https://github.com/macminhtuan131/HMI_Project/commit/eb07dc5dbff0d3bafab8da869473ff8f0c2857ac) | Format steps in README.md as bullet points | Chưa ghi thêm |
| 29/09/2026 | [`ad4a7a1`](https://github.com/macminhtuan131/HMI_Project/commit/ad4a7a1c23df1b2764091ec9a075276090d3b223) | Update README.md | Chưa ghi thêm |
| 29/09/2026 | [`16bfc4d`](https://github.com/macminhtuan131/HMI_Project/commit/16bfc4d48e66ad6cc76254866f9f9bd3e547b950) | Update README with monitoring instructions | Add instructions for monitoring in Factory IO. |
| 29/09/2026 | [`a18a79f`](https://github.com/macminhtuan131/HMI_Project/commit/a18a79f80369fb2fab2851e06dd6f47805cc4591) | Add semicolons to file references in README | Chưa ghi thêm |

Muốn bổ sung kết quả thử nghiệm vào mục này, ghi chúng trong phần mô tả commit. Cập nhật trực tiếp các phần đánh giá bên dưới khi đã xác nhận chức năng.
<!-- AUTO-PROGRESS:END -->
