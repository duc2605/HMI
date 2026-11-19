# Báo cáo tiến độ dự án HMI băng tải phân loại

**Nhóm thực hiện:** Nhóm 2
**Cập nhật thủ công:** 19/11/2026, múi giờ Asia/Saigon
**Kho mã:** [duc2605/HMI](https://github.com/duc2605/HMI)

## 1. Phạm vi và mức xác nhận

Dự án hiện dùng **WinCC Unified**, không camera, mô phỏng PLC S7-1200 và scene Factory I/O hai nhánh phân loại thùng cao/thấp. Quy trình Comfort/Advanced, video và launcher trong báo cáo tháng 10 là lịch sử, không còn là hướng triển khai hiện tại.

Báo cáo tổng hợp ảnh Runtime/PLC trong quá trình hướng dẫn và phản hồi của người thực hiện. S01/S02 đã được phản hồi hoạt động để chuyển bước tiếp theo. Chưa có biên bản kiểm thử toàn bộ, chạy dài hạn hoặc nghiệm thu trên thiết bị thật. Lần cập nhật Git này không compile hoặc chạy lại TIA.

## 2. Cấu hình hiện tại

| Thành phần | Cấu hình/vai trò |
|---|---|
| TIA Portal | V20, WinCC Unified Engineering |
| PLC | `PLC_1 — CPU 1211C DC/DC/DC`, S7-PLCSIM V20 |
| HMI đang phát triển | `HMI_2 — MTP700 Unified Comfort`, 800 × 480 |
| HMI giữ tham khảo | `HMI_1 — TP900 Comfort` |
| HMI chạy thử trên PC | WinCC Unified PC Runtime V20 Second Edition, WebRH trên Edge |
| Kết nối HMI–PLC | `HMI_Connection_2`; PLC 192.168.0.1, HMI 192.168.0.3 |
| Mô hình | Factory I/O 2.5.10, scene `Nhom2_IOFactory_Version1.factoryio` |
| Khởi động mô phỏng | Bấm ▶ trên Factory I/O trước, sau đó Start/Stop trên HMI |

Luồng dữ liệu: **Factory I/O ↔ Siemens S7-PLCSIM ↔ PLC mô phỏng ↔ WinCC Unified**.

## 3. Tiến độ theo màn hình

| Màn hình | Kết quả hiện có | Mức xác nhận/phần còn lại |
|---|---|---|
| **S01_Overview** | Trạng thái PLC, chạy/dừng, chế độ, cảm biến, Start/Stop, bộ đếm, tổng/mục tiêu, mức hoàn thành, cảnh báo ưu tiên, đăng nhập/đăng xuất và điều hướng | Có ảnh chạy thử và phản hồi chức năng; chuyển Auto/Manual thực sự thuộc phần S03 chưa xác nhận |
| **S02_RecipeIO** | 7 DI/7 DQ, bốn ô thời gian, giá trị đang dùng, trạng thái nháp/áp dụng, popup công thức | Đã được xác nhận tiếp tục sau các lượt sửa; cần lưu ảnh cuối và bảng kết quả kiểm thử bốn tham số để bàn giao |
| **S03_Manual** | Có màn hình/bố cục; vừa hướng dẫn `ReqManualMode`, `ManualActive`, `FC_ModeSelect`, liên động `M_Run` và `TL_Mode` | **Chưa xác nhận đã nhập, compile, nạp hoặc chạy thử chuyển chế độ.** Các nút chạy/dừng/jog và phân xử đầu ra chưa hoàn thiện |
| **S04_StatsAlarm** | Có màn hình và điều hướng | Chưa hoàn thiện thống kê, danh sách cảnh báo, xác nhận và hướng dẫn xử lý |

Màu trung tính là quy ước thiết kế theo hướng ISA-101, không phải bộ RGB bắt buộc của tiêu chuẩn.

## 4. S01 — Chức năng đã triển khai

- Tách hai bộ bắt cạnh Start vật lý và HMI; xử lý trường hợp Start vật lý giữ TRUE khiến HMI không tạo cạnh khởi động.
- Đọc `M_Run` để hiển thị chạy/dừng; lệnh HMI đi qua `DB_HMI`, PLC xét điều kiện.
- Cảm biến cao/thấp hiển thị bit thô; thùng cao có thể làm cả hai tác động. Đèn có vật tại nhánh và đèn lệnh đầu ra mang ý nghĩa khác nhau.
- Thùng cao → phải → `Count_Right (%MW22)`; thùng thấp → trái → `Count_Left (%MW20)`. Bộ đếm kiểu Int, reset qua PLC.
- Tổng sản lượng/phần trăm lấy từ giá trị thực. Mục tiêu 40/20 từng dùng để thử, không phải số liệu năng suất nghiệm thu.
- Chất lượng tag dùng cho trạng thái mất/chờ dữ liệu; chưa có heartbeat độc lập xác nhận PLC còn quét.
- Cảnh báo dừng khẩn/quá thời gian đưa vào nội dung ưu tiên. Đăng nhập dùng chức năng Unified, tên người dùng đọc từ Runtime.

## 5. S02 — Tham số, công thức và thời gian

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

Popup `POP_RecipeTiming` chứa `PSC_TransferTiming`, dùng Simple tag `PS_TransferTiming`. Đã hướng dẫn mở rộng từ hai sang bốn tham số. **Write to PLC ghi vào biến nháp**; **ÁP DỤNG trên S02** mới đổi tham số đang dùng. Công thức cũ phải kiểm tra, bổ sung hai tham số và lưu lại. Bản ghi tạo trong Runtime cần Export/Import riêng khi chuyển máy.

Một số nhãn hệ thống còn Đức/Anh do phiên bản đang cài; giữ bản hiện tại, bổ sung tên tham số/hướng dẫn tiếng Việt.

### Logic trễ nạp và timeout

`FB_CycleTiming`, instance `DB_CycleTiming`, được gọi sau logic `M_Loading`, trước điều khiển `Q_Load`:

- TON trễ nạp chạy khi `M_Run AND M_Loading`, xuất `LoadDelayDone`.
- `Q_Load = M_Loading AND DB_HMI.LoadDelayDone`.
- Sau khi hết trễ, inlet và cơ cấu Load phải chạy để pallet tới vị trí đã nạp. Điều kiện đã sửa sau lần thử bị đứng pallet:

  ```text
  Q_ConveyorEntry =
      M_Run
      AND NOT (S_Loaded OR M_GoLeft OR M_GoRight)
      AND (NOT M_Loading OR DB_HMI.LoadDelayDone)
  ```

- TON timeout xét trạng thái bận gồm `M_Loading`, `M_GoLeft`, `M_GoRight` và lệnh chuyển trái/phải.
- `CycleTimedOut` ghi `AlarmWord.%X1`. Cảnh báo **không chốt**, hết khi điều kiện timer hết; **không tự dừng máy**.
- Đây là giám sát nạp/chuyển, chưa bao phủ hành trình tới cuối hai nhánh.

Khi triển khai chạy tay, cần rà lại điều kiện áp dụng công thức theo trạng thái cơ cấu tay; hiện `M_Run` biểu diễn chạy tự động.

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
| Chạy tay | Mới hướng dẫn chuyển chế độ; chưa xác nhận chạy thử. Nhãn Auto/Manual không chứng minh phân xử đầu ra đã xong |

## 8. Công việc tiếp theo

1. **S03:** xác nhận khối chọn chế độ, bỏ MOVE cố định, cập nhật text list, thử chỉ đổi chế độ khi tự động dừng. Đây là hướng dẫn mới nhất trước yêu cầu cập nhật GitHub.
2. Hoàn thiện chạy/dừng/jog băng tải và nạp/xả/chuyển; phân xử Auto/Manual tại PLC, ưu tiên Stop/dừng khẩn, xử lý lệnh còn giữ khi đổi màn hình/mất liên lạc. Xét điều kiện đổi chế độ khi cơ cấu tay đang hoạt động.
3. **S04:** hoàn thiện cảnh báo, thống kê và xác nhận theo các bit thực tế.
4. Lưu ảnh cuối S01/S02, bảng thử đủ bốn tham số, từ chối khi chạy/ngoài giới hạn, công thức cũ/mới, trễ nạp/chuyển và phát/hết timeout.
5. Thử clone sang thư mục/máy khác, tạo lại Runtime/kết nối, xuất công thức Runtime riêng để bàn giao.

Chưa xác nhận máy thứ hai, PLC/HMI vật lý, phân quyền đầy đủ hay ổn định dài hạn. Không đặt tỷ lệ hoàn thành hoặc số liệu năng suất khi chưa đo và thống nhất tiêu chí.

## 9. Lưu trữ và tài liệu

Kho mã lưu dự án native đã có trên đĩa, scene, dữ liệu PLCSIM, ảnh nền và tài liệu. Cần lưu bằng TIA trước commit; Git không lưu thay đổi chỉ còn trong bộ nhớ ứng dụng. Lần này không sửa trực tiếp cơ sở dữ liệu native bằng công cụ văn bản.

Hai README ngày 19/11 là điểm đọc đầu tiên. Ghi chú `docs/TIEP_TUC_HMI.md`, lịch sử chat và bảng thiết kế cũ được giữ theo thời điểm, không thay thế tiến độ hiện tại.

Workflow dưới đây chỉ phản ánh Git, không xác nhận build hoặc kết quả thử nghiệm.

<!-- AUTO-PROGRESS:START -->
## Cập nhật tự động từ GitHub

> Mục này phản ánh lịch sử Git. Đánh giá hoàn thành và kết quả chạy thử ở các phần bên dưới thuộc mốc đánh giá thủ công, cần được nhóm xác nhận lại khi có thay đổi.

- **Thời điểm commit nguồn mới nhất:** 19/11/2026 20:27 (UTC+7).
- **Phiên bản nguồn:** [`6635d50`](https://github.com/duc2605/HMI/commit/6635d506a96e820952d0df08b113e4e892f6be86).
- **Nội dung cập nhật:** Update WinCC Unified project and S01/S02 documentation.

### 15 thay đổi gần nhất của người phát triển

Nội dung dưới đây lấy từ thông điệp commit do người thực hiện ghi, chưa phải kết quả nghiệm thu tự động.

| Ngày (UTC+7) | Commit | Nội dung | Ghi chú/kết quả do người thực hiện ghi |
|---|---|---|---|
| 19/11/2026 | [`6635d50`](https://github.com/duc2605/HMI/commit/6635d506a96e820952d0df08b113e4e892f6be86) | Update WinCC Unified project and S01/S02 documentation | Replace legacy camera/Advanced instructions with the Unified workflow. Record four S02 timing parameters, recipe draft/apply behavior, timeout limits, and Factory I/O 2.5.10 startup. Mark S03 mode selection as instructed but not yet verified. Include saved native project changes and design assets; exclude local backups, generated Unified runtime context, locks, and private certificates. Documentation checks passed; TIA build/runtime were not rerun for this commit. |
| 23/10/2026 | [`e080989`](https://github.com/duc2605/HMI/commit/e080989d6f29a68a43387660ecb7ead5eafeb62e) | Cap nhat toan bo du an HMI va bao cao tu dong | Cap nhat du lieu du an TIA, Runtime va script camera hien tai. |
| 23/10/2026 | [`e51e7e2`](https://github.com/duc2605/HMI/commit/e51e7e220c2b8d4cc9e946160132175802b6aa3c) | Them tu dong cap nhat bao cao tien do | Chưa ghi thêm |
| 21/10/2026 | [`7f00733`](https://github.com/duc2605/HMI/commit/7f0073394dc999ed2862ca05af9a3c852ab2d10c) | Update HMI project, portable runtime, AutoSync and README | Chưa ghi thêm |
| 07/10/2026 | [`1c8c3f7`](https://github.com/duc2605/HMI/commit/1c8c3f70d177834d332e3389013822d5ffe482e3) | Clean up README content | Removed inappropriate text and cleaned up the README. |
| 07/10/2026 | [`ed9cb5d`](https://github.com/duc2605/HMI/commit/ed9cb5deed55f8835219773946f842be6e6cceb9) | Update README.md | Chưa ghi thêm |
| 29/09/2026 | [`304e817`](https://github.com/duc2605/HMI/commit/304e81744a6f8f9e0454962cbddc9d4b80932d59) | Update README.md | Chưa ghi thêm |
| 29/09/2026 | [`eb07dc5`](https://github.com/duc2605/HMI/commit/eb07dc5dbff0d3bafab8da869473ff8f0c2857ac) | Format steps in README.md as bullet points | Chưa ghi thêm |
| 29/09/2026 | [`ad4a7a1`](https://github.com/duc2605/HMI/commit/ad4a7a1c23df1b2764091ec9a075276090d3b223) | Update README.md | Chưa ghi thêm |
| 29/09/2026 | [`16bfc4d`](https://github.com/duc2605/HMI/commit/16bfc4d48e66ad6cc76254866f9f9bd3e547b950) | Update README with monitoring instructions | Add instructions for monitoring in Factory IO. |
| 29/09/2026 | [`a18a79f`](https://github.com/duc2605/HMI/commit/a18a79f80369fb2fab2851e06dd6f47805cc4591) | Add semicolons to file references in README | Chưa ghi thêm |
| 29/09/2026 | [`3dabe29`](https://github.com/duc2605/HMI/commit/3dabe29522ffafbb568cc346c446da5c66b848d0) | Add usage instructions for Factory IO and TIA Portal | Added step-by-step instructions for using Factory IO and TIA Portal. |
| 29/09/2026 | [`1cb971c`](https://github.com/duc2605/HMI/commit/1cb971c88c2c4c76541748848f95eabcc61192f2) | Upload dự án HMI | Chưa ghi thêm |
| 25/09/2026 | [`307a108`](https://github.com/duc2605/HMI/commit/307a1089ab2997196b91dd25dcb82be052117dbf) | Upload dự án TIA | Chưa ghi thêm |

Muốn bổ sung kết quả thử nghiệm vào mục này, ghi chúng trong phần mô tả commit. Cập nhật trực tiếp các phần đánh giá bên dưới khi đã xác nhận chức năng.
<!-- AUTO-PROGRESS:END -->
