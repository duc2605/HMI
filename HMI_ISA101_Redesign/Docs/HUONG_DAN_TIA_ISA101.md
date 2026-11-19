# HƯỚNG DẪN GRAPHICS HAI LOẠI THÙNG — WINCC UNIFIED

Cập nhật 30/10/2026. Chỉ phân loại THÙNG CAO và THÙNG THẤP; giữ hai nhánh trái/phải của mô hình hiện có. Không camera. Bộ đồ họa thay thế bản ba nhóm trước đây.

## 1. Bảng màu theo hướng ISA-101/high-performance HMI

Bản trước dùng màu riêng cho từng trang và nhiều nhóm nút. Bản này thống nhất màu trung tính để màu bất thường nổi bật hơn. Các RGB dưới đây là quy ước của dự án, không phải mã bắt buộc trong tiêu chuẩn. Bốn PNG không đủ chứng nhận tuân thủ toàn bộ ISA-101.

| Thành phần | RGB | Ý nghĩa |
|---|---|---|
| Nền chung | (221,224,226) | Trung tính, giống nhau trên bốn trang |
| Panel | (238,240,241) | Nhóm chức năng |
| Header/panel title | (200,207,212) / (204,210,214) | Phân cấp bằng độ sáng và font |
| Chữ chính | (38,51,60) | Nhãn và số liệu |
| Viền | (154,163,170) | Biên đối tượng |
| Nút thường | (231,235,238) | Chức năng bình thường; phân biệt bằng nhãn và vị trí |
| Nút DỪNG | (76,89,99), chữ trắng | Lệnh dừng bình thường, không phải trạng thái alarm |
| Nút chính | Nền(237,243,247), chữ(36,90,119) | Tương tác Start/Apply; không báo thiết bị đang chạy |
| Tab đang chọn | (36,90,119), chữ trắng | Trang hiện tại; nhãn số01–04 vẫn giúp nhận biết |
| Ô nhập | (245,249,252) | Dữ liệu được sửa, khác trường Output |
| OFF/ON bình thường | (203,208,212) / (82,97,107) | Bit tín hiệu; phải có nhãn/giá trị/trạng thái chữ |
| Alarm ưu tiên cao đề xuất | (183,54,54), chữ trắng | Chỉ khi có lỗi cần hành động; thêm P1/LỖI và biểu tượng |
| Cảnh báo ưu tiên thấp hơn đề xuất | (220,163,35), chữ(38,51,60) | Thêm P2/CẢNH BÁO; không dùng làm nền nút Reset |
| Mất dữ liệu | Xám + dấu ? / KHÔNG HỢP LỆ | Không thay dữ liệu cũ bằng0 hoặc báo DỪNG giả |

Không dùng xanh lá/đỏ cho RUN/STOP bình thường; không tô màu theo cao/thấp; không tô tím riêng trang Manual. Không animation trang trí. Nhấp nháy chỉ cân nhắc cho alarm chưa xác nhận theo alarm philosophy. ACK không biến lỗi còn tác động thành bình thường.

Mọi trạng thái quan trọng phải nhận biết được bằng chữ, biểu tượng hoặc giá trị ngoài màu; kiểm tra cả khi in thang xám. Không chỉ dùng một đèn đỏ để mô tả mọi lỗi. Định nghĩa priority theo hậu quả/thời gian đáp ứng và thao tác cần thực hiện, không theo màu người thiết kế thích.

| Trang | Nội dung |
|---|---|
| 1 | Tổng quan hai nhánh, count cao/thấp, không camera |
| 2 | Công thức và I/O thật |
| 3 | Manual các cơ cấu đã có |
| 4 | Actual/Target và alarm/history |

## 2. Dựng màn hình Unified

1. Dùng thiết bị Unified PC Runtime V20 trong bản dự án riêng. Giữ PLC/scene hiện có.
2. Tạo bốn screen S01_Overview, S02_RecipeIO, S03_Manual, S04_StatsAlarm. Đặt kích thước vùng thiết kế800×480 để dùng đúng tọa độ. Nếu chọn kích thước khác phải điều chỉnh toàn bộ layout.
3. Import bốn ảnh trong Graphics vào tài nguyên đồ họa. Đặt đối tượng hiển thị ảnh tĩnh nền tại X0/Y0/W800/H480, đưa xuống dưới các đối tượng khác. Không dùng Preview làm nền.
4. Tạo native Button, I/O field, trường trạng thái gắn text list, Circle, Bar và Alarm control của Unified theo Object_Properties.csv/JSON. Type trong bảng là chức năng đối tượng, không phải định dạng import hoặc API.
5. Chuyển trang bằng chức năng/event của Unified tới screen đích thật. Đăng nhập dùng user/role của Unified. Không chép các lệnh VBScript ShowPopupScreen/ActivateScreen/SmartTags từ Comfort vào JavaScript.
6. Liên kết các HMI tag mới vào PLC bằng kết nối thật, compile/download đúng phiên bản và kiểm thử trước khi xóa HMI Comfort cũ.

## 3. Properties chung

Name, X, Y, Width, Height, Tag, Text/hành vi, RGB từng Button được ghi ở Docs/PROPERTIES_TUNG_DOI_TUONG.md và CSV. Mặc định Arial11 Bold cho Button/trạng thái, Arial13 Bold cho số; Center/Center. Font hiển thị cần thử trong Unified/browser ở tỷ lệ100% và điều chỉnh nếu khác đơn vị editor.

- Border Solid1px RGB(154,163,170); chữ chính RGB(38,51,60).
- Giá trị Output nền trắng, không cho nhập. Count dạng số nguyên.
- Input draft nền RGB(245,249,252), chỉ cho sửa khi đủ quyền.
- Đèn0 RGB(203,208,212), đèn1 RGB(82,97,107), không nhấp nháy bình thường.
- Button theo BANG_MAU_RGB.md: nút thường xám nhạt, Stop xám đậm, Start/Apply viền/chữ xanh lam; không dùng màu alarm cho nút bình thường.
- Trường dữ liệu mất chất lượng phải hiện KHÔNG HỢP LỆ hoặc dấu ?, không âm thầm thành0.
- Bar Actual/Target cùng thang0..250 thùng. Nếu đổi scale phải đổi cả hai thanh và nhãn trục.
- Màu đỏ RGB(183,54,54) và vàng RGB(220,163,35) dành alarm thật theo priority đã thống nhất.

Các profile STATE/VALUE/INPUT/DI/BUTTON/STOP/NAV/BAR/ALARM trong CSV mô tả phong cách và mode, không tự tạo style hoặc script Unified.

## 4. Ánh xạ đúng PLC

Tag_Register.csv ghi rõ nguồn PLC cũ đã đối chiếu. Tên alias HMI có thể cần tạo lại trong Unified. Không tự suy ra count cao=Count_Left, thấp=Count_Right. Trước hết kiểm tra network phân loại trong PLC hoặc chạy một thùng biết trước loại để xác nhận nhánh nào.

Tổng=count cao+count thấp; targetTotal=target cao+target thấp; %=100*tổng/targetTotal khi targetTotal>0. Preview dùng120+95=215 và200+150=350, tương đương61.4%, không phải số liệu thử nghiệm. TargetTotal0 phải báo N/A.

HMI_Mode cũ liên kết Sts_Mode nhưng từng bị gán cố định1 và báo lỗi190004; cần kiểm chứng lại. HMI_CommState, MachineState, Permissive, TargetApplyState là nguồn trạng thái cần triển khai, không đặt thành công cố định.

## 5. Recipe và manual là phần cần nối PLC

Bốn tham số trễ nạp, trễ trái/phải và timeout là đề xuất. Chỉ giữ khi PLC có logic dùng thật; không dùng chúng để làm đẹp một chức năng không hoạt động. Các HMI_Edit_… liên kết nhóm draft PLC; Apply kiểm tra rồi cập nhật active. Dải thử0..10s cho delay,0.1..60s cho timeout phải điều chỉnh theo chu trình thực, không phải giới hạn chuẩn.

Recipe quản lý bằng cơ chế bản ghi/tham số của Unified đã cấu hình; các event Lưu/Nạp trong bảng là yêu cầu chức năng, chưa có mã JavaScript triển khai. Chưa cấu hình thì disable nút và ghi trong danh sách công việc.

Các nút manual gửi yêu cầu Bool1 khi nhấn,0 khi nhả theo phạm vi kiểm thử hiện tại. PLC phải xét Manual, quyền và liên động; không ghi thẳng Q. Run/Stop/JOG từng nhánh cần thêm command PLC tương ứng nếu chưa có. Dừng từng nhánh và dừng toàn hệ thống là hai tác vụ khác nhau; không tự gán tất cả vào Cmd_Stop nếu nhãn không phản ánh đúng chức năng.

Đèn Q là lệnh đầu ra, không chứng minh motor có phản hồi. Nhãn trạng thái Entry/Left/Right phải do PLC tính, không chỉ theo nút đang nhấn. Phần mất mạng/trễ/chống lặp vẫn là giai đoạn bổ sung; bản Graphics không triển khai chức năng đó.

## 6. Alarm và reset

Alarm control thật trên trang4 dùng current/history/log theo cấu hình Unified. ACK chỉ xác nhận alarm được chọn; không reset bộ đếm hoặc đặt AlarmWord=0. Lịch sử bền vững cần logging, không phải các dòng chữ trong ảnh.

Xóa bộ đếm cần popup xác nhận, đủ quyền và PLC báo dừng. Apply target dùng draft, phản hồi PLC rồi cập nhật active; trạng thái phải về chưa áp dụng khi draft thay đổi. Không giữ thông báo thành công cũ.

## 7. Kiểm tra trước khi nghiệm thu

- Bốn trang chỉ có hai loại thùng, không camera và không cơ cấu không tồn tại.
- Một thùng cao/thấp tăng đúng một count; nhánh ra được xác minh từ PLC.
- Nhấn Start/Stop có tín hiệu yêu cầu và trạng thái thực phản hồi.
- Manual có liên động; không xuất lệnh đối nghịch.
- Recipe có tác dụng thật; sai giới hạn bị từ chối.
- Mất kết nối hiện invalid; lỗi mode/địa chỉ được xử lý.
- ACK không xóa điều kiện lỗi; resetcount không xóa lịch sử.

Thiết kế theo hướng ISA-101/high-performance HMI; bảng RGB là quy ước dự án. Bốn trang chức năng không tự đồng nghĩa bốn cấp ISA. Việc tuân thủ còn cần philosophy, alarm rationalization, phân quyền và kiểm thử vận hành. Tham khảo ISA-101: https://www.isa.org/standards-and-publications/isa-standards/isa-101-standards

Bộ này là ảnh nền, bảng vị trí và yêu cầu tương tác; không phải dự án TIA/Unified đã được dựng và chạy thử.

Nguồn định hướng đồ họa: tài liệu High Performance HMI do ISA lưu trữ (không phải toàn văn ISA-101): https://www.isa.org/getmedia/06130a38-f7af-4b35-8c9c-2c34f25c1977/The-High-Performance-HMI-Overview-v2-01.pdf
