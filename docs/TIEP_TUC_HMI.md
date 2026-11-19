# Ngữ cảnh tiếp tục cải tiến HMI

Cập nhật: 07/11/2026, múi giờ Asia/Saigon.

## Tiến độ và yêu cầu hướng dẫn ngày 07/11/2026

### Đối chiếu OB1 từ sáu ảnh người dùng gửi sau khi Runtime mở được

### Cập nhật sau kiểm thử Start/Stop và đèn nhánh

- Compare Online/Offline từng cho thấy OB1 khác và DB_HMI (DB5) chưa tồn tại online; đã hướng dẫn nạp đầy đủ chương trình vào PLCSIM. Người dùng xác nhận Stop hoạt động sau đó.
- I_Start được người dùng xác nhận luôn TRUE. Network 2 cũ OR hai nguồn trước một R_TRIG làm HMI không tạo cạnh mới. Đã hướng dẫn tách R_TRIG vật lý và RTrig_Start_HMI (DB7), dùng OR 3 ngõ: hai xung Q và M_Run; giữ NOT Cmd_Stop, I_Stop, I_EStop. Người dùng đã xác nhận Start/Stop chạy được sau sửa; chưa có ảnh cuối Network 2 để lưu toàn bộ cấu hình đã nghiệm thu.
- CB cao/thấp trở về khi hết vật. Hai cảm biến cùng tác động với thùng cao có thể đúng; giữ chỉ báo cảm biến thô, không biến S_Low thành chỉ báo phân loại thấp.
- Người dùng muốn đèn nhánh theo cảm biến đầu nhánh. Đã hướng dẫn LED_Left đọc HMI_DI_LeftEntry -> S_LeftEntry (%I0.4), LED_Right đọc HMI_DI_RightEntry -> S_RightEntry (%I0.6). Người dùng quan sát màu đảo: có vật nhạt, không có vật đậm. Đã đổi riêng hai đèn này: bit0 đậm RGB82,97,107; bit1 nhạt RGB203,208,212. Phản hồi mới nhất: "oke rồi, tiếp tục đi".
- Tiếp tục hoàn thiện S01 trước. Nhóm ba hạng mục đang chuẩn bị: chế độ từ DB_HMI.Sts_Mode (hiện MOVE cố định 1), bộ đếm thực tế cao=Count_Right/Int/%MW22 và thấp=Count_Left/Int/%MW20, tổng sản lượng. Không tự thêm mục tiêu/công thức chưa có logic thật.

- Người dùng yêu cầu hoàn thiện từng màn hình; chỉ làm S01 cho tới khi kiểm thử xong, mỗi lượt 3 hạng mục. Không tiếp tục Trang 2 chỉ vì đã có nền/khung.
- Runtime S01 hiển thị ĐANG CHẠY và ba đèn đầu ra đậm. Người dùng báo hai đèn nhánh luôn sáng và nút Start/Stop không tác dụng; chưa có giá trị monitor trực tiếp để xác định lỗi ghi HMI.
- Network 2 đã đọc DB_HMI.Cmd_Start và DB_HMI.Cmd_Stop. Không thêm lần nữa. Logic từ ảnh: RTrig_Start.CLK = Cmd_Start OR I_Start; M_Run = (RTrig_Start.Q OR M_Run) AND NOT Cmd_Stop AND I_Stop AND I_EStop. I_Stop/I_EStop phải TRUE để cho phép chạy theo logic hiện tại; phải kiểm tra giá trị thực, không tự đảo hay force bỏ liên động.
- Network 11: Q_ConveyorRight (%Q0.6) = M_Run. Network 12: Q_ConveyorLeft (%Q0.5) = M_Run. Hai đèn lệnh nhánh sáng liên tục khi M_Run=TRUE là đúng theo chương trình, không phải cảm biến phát hiện hàng.
- Network 7 chuyển thùng có M_HighBox sang phải; Network 8 chuyển thùng NOT M_HighBox sang trái. Đã xác định ánh xạ theo logic: thùng cao -> Count_Right (%MW22), thùng thấp -> Count_Left (%MW20). CTU trong Network 13/14 dùng Int. Vẫn cần kiểm thử thực tế scene trước nghiệm thu độ đúng phân loại.
- Network 15 MOVE Int#1 vào DB_HMI.Sts_Mode mỗi vòng quét; đây là mã cố định, chưa có cơ chế chuyển Auto/Manual trong phần ảnh đã thấy.
- Network 16: DB_HMI.AlarmWord.%X0 = NOT I_EStop. Đây là bit cảnh báo dừng khẩn theo logic hiện tại; ACK không thay đổi điều kiện đầu vào.
- Bước xử lý lỗi điều khiển tiếp theo: monitor Network 2/Watch table và giữ từng nút HMI để kiểm tra Cmd_Start/Stop có thật sự tới PLC và trở về FALSE khi nhả. Kiểm tra Events, symbolic tags HMI_Connection_2, điều kiện NC nếu cần, chưa chỉnh mạng PLC khi chưa có dữ liệu online.

- Đã thấy trong ảnh: giữ HMI_1 TP900 Comfort và thêm HMI_2 MTP700 Unified Comfort; HMI_2 có HMI_Connection_2 tới PLC_1, HMI 192.168.0.3, PLC 192.168.0.1.
- Đã tạo bốn screen S01_Overview, S02_RecipeIO, S03_Manual, S04_StatsAlarm; start screen S01_Overview, độ phân giải 800×480.
- Ảnh Trang 1 có nền, ô trạng thái chạy/dừng, nút Start/Stop và bốn nút NAV. Chưa có biên bản kiểm thử tín hiệu/lệnh; không coi nhìn thấy đối tượng là chức năng đã được nghiệm thu.
- Compile đã đạt 0 errors / 0 warnings sau khi xử lý mật khẩu truyền mã hóa.
- Đã cài WinCC Unified PC Runtime V20 Second Edition. Từng gặp IIS 500.19 / 0x80070021 tại modules của WebRH. Có script scripts/Repair-UnifiedWebRH.ps1 và đã tạo backup IIS; những lần chạy script được người dùng phản hồi lỗi. Không kết luận script đã sửa thành công.
- Phản hồi mới nhất của người dùng: "thế chạy được rồi, tiếp tục đi". Ghi nhận Runtime mở được theo phản hồi, chưa xác định thao tác nào đã khắc phục IIS. Không tiếp tục thay đổi IIS khi người dùng đã xác nhận chạy được.
- Mỗi lượt hướng dẫn **3 hạng mục cải tiến**, không chia một thao tác nhỏ thành ba bước. Properties phải riêng cho từng loại đối tượng, theo thứ tự trên xuống trong Inspector của máy người dùng.
- Circle dùng Center X / Center Y / Radius, không dùng Left/Top/Width/Height. Đèn 14px có Radius=7. Các bảng tọa độ cũ trong pack ghi góc trên trái; phải cộng 7 để ra tâm.
- Người dùng yêu cầu bỏ các ô số BIT_High và BIT_...; không tự thêm lại. Giữ Circle và các nhãn có trong thiết kế. Đã giải thích màu trung tính là quy ước dự án theo hướng high-performance, không phải RGB bắt buộc của ISA-101.
- Đã thông báo lượt hướng dẫn tiếp theo sẽ triển khai Trang 2: khung nền/điều hướng, bảy DI và bảy DQ. Chưa xác nhận người dùng thực hiện các mục đó.

Nguồn: [Cuộc trò chuyện “Cải tiến dự án HMI”](https://chatgpt.com/share/6aea8619-96e4-83ec-9646-c81056eaadf5), đã đọc qua trình duyệt. Xem [bản lưu lịch sử](LICH_SU_CHAT_HMI_2026-11-04.md).

## Bổ sung mới nhất: đã nhận bộ ảnh và tài liệu cục bộ

Ngày 04/11/2026, người dùng thông báo đã thêm ảnh mới. Đã tìm và xem ảnh tổng hợp `HMI_ISA101_Redesign/Preview/Tong_hop_4_trang.png` cùng nền sạch Trang 1; đã đọc README, hướng dẫn và bảng Properties của bộ này.

- Bộ `HMI_ISA101_Redesign` hiện đã có trong workspace, gồm 4 nền sạch **800×480**, 4 preview, ảnh tổng hợp, bảng màu, Properties CSV/JSON/Markdown và Tag_Register.csv. Nhận định “chưa có bộ graphics cục bộ” ở mốc lưu trước đã được cập nhật; bản chép lịch sử chat vẫn không chứa file ZIP/ảnh gốc.
- Dùng ảnh trong `Graphics` để dựng nền; `Preview` có số liệu và trạng thái minh họa, không nhập làm nền vận hành.
- Nội dung bốn trang của **bộ mới nhất** là: **1 Tổng quan; 2 Công thức & I/O; 3 Điều khiển bằng tay; 4 Thống kê & cảnh báo**. Đây là nguồn bố cục hiện hành, thay cho việc suy ra nội dung trang từ bảng bốn cấp lịch sử bên dưới.
- Tên screen đề xuất trong bộ: `S01_Overview`, `S02_RecipeIO`, `S03_Manual`, `S04_StatsAlarm`. Chỉ là cấu hình đề xuất; chưa xác nhận đã tạo trong TIA.
- `Docs/PROPERTIES_TUNG_DOI_TUONG.md` đã có X/Y/W/H, tên đối tượng, tags và hành vi cho từng trang. Dùng làm cơ sở hướng dẫn sau khi xác nhận màn hình Unified thực tế có vùng thiết kế 800×480.
- `Docs/Tag_Register.csv` phân biệt nguồn PLC cũ với tag đề xuất cần tạo. Chưa xác định cao/thấp tương ứng nhánh trái/phải; phải đối chiếu PLC hoặc chạy thử trước khi map bộ đếm.
- Đây là bộ thiết kế, không phải minh chứng đã dựng/chạy Unified. Bốn trang chức năng không tự chứng minh bốn cấp ISA-101.

Việc tiếp tục cần xác định người dùng đã thêm thiết bị Unified và sao lưu Comfort tới đâu; chưa có ảnh chụp TIA hiện tại trong bộ vừa tìm thấy.

## Quyết định mới nhất của người dùng

- Chuyển từ WinCC Comfort sang **WinCC Unified** trong TIA Portal V20; muốn giữ dữ liệu Comfort để tái sử dụng.
- **Không dùng camera**. Người dùng đã nói “đã xóa xong camera”. Chưa kiểm chứng lại trong dự án native ở phiên lưu này.
- Chạy trực tiếp bằng **Compile → Start simulation** trong TIA Portal. Không tiếp tục yêu cầu dùng `ChayDuAn.exe`, bộ chạy ngoài hay AutoSync.
- Giảng viên yêu cầu làm lại **bốn màn hình L1–L4** theo mẫu đã gửi trong chat, định hướng ISA-101/high-performance HMI.
- Bộ graphics mới nhất chỉ thể hiện **hai loại thùng cao/thấp**, không camera. Không suy diễn thành mô hình ba xy lanh.
- Yêu cầu OPC UA communication đã được người dùng nhắc theo lời giảng viên; chưa có minh chứng triển khai hoặc nghiệm thu trong văn bản đọc được.
- Có yêu cầu quay hai video theo ảnh bài tập; nội dung chi tiết chưa đọc được vì ảnh gốc không xuất hiện trong phần văn bản.

## Cách hướng dẫn mà người dùng yêu cầu

- Hướng dẫn bằng tiếng Việt, từng bước trực tiếp trong TIA Portal, mỗi lượt có một nhóm bước đủ dài để thực hiện.
- **Mỗi khi tạo đối tượng mới, phải cung cấp tọa độ.**
- **Cung cấp đầy đủ thông số Properties**: tên đối tượng, X/Y, Width/Height, chữ, font, cỡ chữ, RGB, viền, căn lề, tag, animation/dynamization, events và quyền liên quan. Chỉ điền thông số khi đã biết kích thước màn hình/thiết bị thực tế; không bịa tọa độ.
- Theo sát ảnh giao diện hiện tại; không tự coi những mục đã hướng dẫn là đã hoàn thành.
- Người dùng muốn nút trang hiện tại được highlight; từng yêu cầu phản hồi màu khi hover/nhấn. Cần đối chiếu khả năng của đúng đối tượng/Runtime Unified đang dùng trước khi hướng dẫn.

## Mốc dừng của đoạn chat

Hai chủ đề cuối là:

1. Giữ dữ liệu Comfort khi chuyển Unified. Trợ lý cũ đã đề xuất Archive, Save as và thêm Unified bên cạnh thiết bị Comfort.
2. Làm lại graphics theo màu trung tính. Trợ lý cũ thông báo đã tạo ZIP chứa 4 nền sạch, Preview và bảng Properties/RGB.

**Chưa có xác nhận** người dùng đã Archive/Save as, thêm thiết bị Unified, chuyển tags, chạy Unified hoặc tải ZIP thành công. Bản lưu này không chứa ZIP hay các ảnh đính kèm của chat.

## Cấu trúc bốn cấp cần tiếp tục

| Cấp | Chức năng đã thống nhất trong chat |
|---|---|
| L1 – Tổng quan | Tên hệ thống, kết nối PLC, thời gian, người dùng, trạng thái dây chuyền, bộ đếm hai nhánh, cảnh báo ưu tiên, điều hướng |
| L2 – Vận hành | Sơ đồ đúng scene, trạng thái cơ cấu/cảm biến, Auto/Manual, Start/Stop/Reset, bộ đếm |
| L3 – Chi tiết thiết bị | Cơ cấu được chọn, lệnh đầu ra, cảm biến, điều kiện liên động, chạy tay theo quyền |
| L4 – Chẩn đoán và cảnh báo | Danh sách cảnh báo, thời điểm/trạng thái/xác nhận, I/O chỉ đọc, hướng dẫn xử lý |

Các mẫu cũ có camera đã bị thay thế bởi yêu cầu bỏ camera. Dữ liệu và lỗi trong ảnh thiết kế là minh họa, không phải kết quả thực nghiệm.

## Bảng màu cuối cùng trong chat

| Thành phần | RGB |
|---|---|
| Nền chung | 221, 224, 226 |
| Nền panel | 238, 240, 241 |
| Chữ chính | 38, 51, 60 |
| Nút thông thường | 231, 235, 238 |
| Nút DỪNG | 76, 89, 99; chữ trắng |
| Tab đang chọn | 36, 90, 119; chữ trắng |
| Lỗi ưu tiên cao | 183, 54, 54 |
| Cảnh báo | 220, 163, 35 |

Theo quyết định thiết kế cuối: đỏ/vàng dùng cho bất thường, có chữ hoặc biểu tượng đi kèm; RUN/STOP bình thường dùng chữ và sắc xám. Đây là quy ước của dự án, không phải bảng màu bắt buộc hoặc chứng nhận tuân thủ ISA-101. Quy ước đèn xanh trong README_TIEN_DO cũ không phải hướng màu mới nhất.

## Nội dung cần giữ khi chuyển Comfort → Unified

Đây là hướng dẫn đã có trong chat, **chưa phải biên bản đã thực hiện**:

- Giữ `HMI_1 [TP900 Comfort]` để tham chiếu; thêm Unified bên cạnh, không xóa thiết bị Comfort trước khi Unified hoạt động đúng.
- Archive cả dự án và tạo bản làm việc bằng Save as; giữ đầy đủ thư mục dự án, không chỉ file `.ap20`.
- Tên gợi ý trước đây: `HMI_Comfort_Backup_2026-10-30.zap20` và `HMI_Unified_V20`; đây không phải file đã được xác nhận tồn tại.
- Giữ PLC, DB_HMI và PLC tags; đối chiếu lại kết nối, HMI tags, text lists, alarms, graphics, screens và animation.
- VBScript cũ như `OpenL2`, `SubmitLogin` cần được đánh giá/viết lại cho Unified bằng JavaScript; không sao chép nguyên script Comfort rồi coi là chạy được.
- Cấu hình lại vai trò/quyền và kiểm thử. Export riêng recipe, lịch sử alarm/log và ghi lại giá trị online nếu cần bảo toàn.
- Chat cũ đề cập Siemens Data2Unified; trước khi hướng dẫn sử dụng phải xác minh khả năng hỗ trợ đúng phiên bản và báo cáo chuyển đổi.

## Tham chiếu kỹ thuật trong tài liệu cục bộ cũ

README_TIEN_DO ghi các tín hiệu sau. Cần đối chiếu trong dự án đang mở trước khi gán cho Unified:

| PLC tag | Địa chỉ ghi trong tài liệu |
|---|---|
| Q_ConveyorEntry | %Q0.0 |
| Q_Load | %Q0.1 |
| Q_Unload | %Q0.2 |
| Q_TransferLeft | %Q0.3 |
| Q_TransferRight | %Q0.4 |
| Q_ConveyorLeft | %Q0.5 |
| Q_ConveyorRight | %Q0.6 |
| S_High | %I0.0 |
| S_Low | %I0.1 |
| S_Pallet | %I0.2 |
| S_Loaded | %I0.3 |
| M_Run | %M10.0 |

Tên bộ đếm từng dùng: `Count_Left`, `Count_Right`. Tên kết nối Comfort từng ghi: `HMI_Connection_1`; không mặc định đây là kết nối Unified đã cấu hình.

Đầu ra Q chỉ thể hiện lệnh PLC; không tự chứng minh thiết bị chuyển động. Xác nhận cảnh báo không loại bỏ nguyên nhân hoặc tự khởi động lại. Logic liên động phải được đối chiếu trong PLC.

Lỗi WinCC cũ không nạp được `pdata.fwc` từng xuất hiện không ổn định; chưa có kết luận nguyên nhân hoặc xác nhận đã khắc phục. Không mặc định lỗi này còn xuất hiện ở Unified.

## Bước tiếp tục đề xuất

1. Xác định trạng thái TIA hiện tại: đã có archive/bản Save as và thiết bị Unified chưa; lấy đúng loại thiết bị, phiên bản, độ phân giải.
2. Đối chiếu PLC/scene, tags và yêu cầu OPC UA của bài tập. Không coi kết nối HMI–PLC thông thường là minh chứng OPC UA.
3. Giữ Comfort làm mẫu, dựng khung chung và L1 Unified trước, cung cấp từng Properties cùng tọa độ theo màn hình thực tế.
4. Gắn dữ liệu thật, compile và simulation; sau khi người dùng xác nhận mới chuyển lần lượt L2, L3, L4.
5. Bổ sung kiểm thử điều khiển, quyền, cảnh báo, mất kết nối và các video theo yêu cầu gốc.

## Lưu ý cho lần làm việc sau

Đọc file này trước README/README_TIEN_DO khi xác định **hướng làm mới nhất**. Hai README chứa nhiều lịch sử Comfort, camera, launcher và AutoSync. Không tự thay đổi/xóa file native để “chuyển Unified” dựa vào chỉnh sửa tài liệu.

Phiên 04/11/2026 chỉ lưu lịch sử và ngữ cảnh; không thực hiện chuyển đổi HMI, không compile hoặc chạy nghiệm thu. Có sẵn nhiều thay đổi chưa commit trong workspace; không ghi đè chúng. Tiếp tục cập nhật file này khi có quyết định hoặc kết quả kiểm thử mới.
