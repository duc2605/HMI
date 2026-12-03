# Bảy nền cho WinCC Unified - giữ lại tối đa đối tượng đang có

Cập nhật: 27/11/2026. Thiết kế cho panel 800 x 480 hiện tại của dự án.
Đây là ảnh nền và hướng dẫn bố trí, không phải dự án TIA đã cấu hình sẵn.
Chưa thay đổi file native, chưa compile/nạp PLC hoặc HMI trong lần xuất nền này.

**Bản v4:** đọc `Docs/THAY_DOI_V4.md` trước. S01 đổi nhãn loại thùng sang chữ động và biểu diễn chức năng; S02/S04 tăng kích thước nút và thay bố cục thao tác; S05 thêm hai hướng ra theo loại thùng. Các ảnh GUIDE/CSV là tọa độ v4 và được ưu tiên hơn các mô tả v1-v3 bên dưới. Phần đảo hướng và đếm theo loại hàng cần bổ sung PLC, chưa triển khai chỉ bằng ảnh nền.

## 1. Dùng đúng loại file

- `Backgrounds/`: bảy PNG sạch để nhập vào Graphics của TIA.
- `Guides/`: ảnh có ô đánh số xanh, chỉ dùng đối chiếu khi đặt đối tượng. KHÔNG nhập các ảnh này làm nền vận hành.
- `Docs/Vi_tri_doi_tuong.csv`: tra số xanh trên GUIDE để tìm tên đối tượng, tag, tọa độ và phần cần giữ/thêm. File UTF-8 BOM có thể mở bằng Excel.
- `Docs/Layout.json`: bố cục có cấu trúc để tái tạo hoặc đối chiếu.
- `Tong_hop_7_nen.png`: xem tổng thể, KHÔNG dùng làm nền một screen.
- `Source/build_backgrounds.py`: mã dựng mới các nền từ hình học và chữ. Không đọc/sửa PNG cũ hay dữ liệu native TIA.

Nền không có số liệu minh họa, đèn tròn tín hiệu, nút bấm hoặc đường đồ thị giả. Những phần đó phải là đối tượng WinCC thật, đặt lên trên nền.
Các hình tròn ở hai đầu băng tải là con lăn thuộc sơ đồ tĩnh, không phải đèn trạng thái.

## 2. Cấu trúc cuối cùng

| Màn hình | Kích thước | Tận dụng từ đâu |
|---|---|---|
| S00_Main | 800 x 480 | Tạo mới; chép một bộ đối tượng chung từ S01 đang chạy tốt |
| S01_Overview | 800 x 312 | Giữ trang Tổng quan hiện có; thay nền và dịch phần nội dung |
| S02_Control | 800 x 312 | Tận dụng S03_Manual hiện có |
| S03_Trends | 800 x 312 | Tạo trang đồ thị; chép các ô thống kê đang có nếu cần |
| S04_Alarms | 800 x 312 | Tận dụng phần cảnh báo của S04_StatsAlarm |
| S05_Settings | 800 x 312 | Tận dụng S02_RecipeIO; giữ cả công thức và I/O |
| S06_About | 800 x 312 | Tạo mới; thông tin thành viên điền sau |

`POP_RecipeTiming` và các popup khác là màn hình phụ, không nằm trong số bảy màn hình chính này. Giữ popup công thức và cấu hình Parameter set hiện có.

Vị trí trên S00_Main:

| Vùng | Left | Top | Width | Height |
|---|---:|---:|---:|---:|
| Header/trạng thái | 0 | 0 | 800 | 88 |
| Main_Container | 0 | 88 | 800 | 312 |
| Alarm/ưu tiên | 0 | 400 | 800 | 40 |
| Điều hướng | 0 | 440 | 800 | 40 |

Giữ điều hướng dưới để hạn chế đổi bố cục: nội dung vẫn rộng 800 px. Đây là phương án thích nghi với dự án hiện tại, không phải chép nguyên kích thước/vị trí thanh bên trái trong ví dụ của giáo trình. Nếu bài nghiệm thu bắt buộc thanh bên trái, cần điều chỉnh lại kích thước vùng nội dung trước khi triển khai.

## 3. Bước đầu - làm khung và trang Giới thiệu trước

### 3.1. Lưu bản có thể quay lại

1. Save trong TIA.
2. Tạo Archive `.zap20` trước khi sửa cấu trúc.
3. Không cần sửa PLC, địa chỉ I/O hoặc các FC chỉ vì thay nền/chuyển screen.

### 3.2. Nhập ảnh nền

1. Đặt Editing language là Vietnamese đang dùng trong dự án.
2. Nhập các PNG trong `Backgrounds/` vào Graphics của dự án bằng chức năng chọn/import ảnh đang dùng.
3. Không dùng đường dẫn ảnh bên ngoài để phụ thuộc vào thư mục trên máy tác giả; lưu ảnh vào tài nguyên Graphics của TIA.

### 3.3. Tạo S00_Main

1. Thêm screen `S00_Main`, Width=800, Height=480.
2. Đặt `S00_Main_800x480.png` làm nền. Nếu dùng Graphic view làm nền, đặt Left=0, Top=0, Width=800, Height=480 rồi đưa xuống dưới cùng. Nếu trước đây dùng Background graphic của screen thì thay tại thuộc tính nền đó.
3. Từ S01 hiện có, COPY các đối tượng chung: tên người dùng, Login/Logout, PLC, Máy, Chế độ, Cảnh báo, dòng ưu tiên và nút XEM CẢNH BÁO. Chưa xóa bản gốc cho tới khi khung đã thử được.
4. Đặt chúng theo `Guides/S00_Main_800x480_GUIDE.png` và CSV. Giữ nguyên liên kết tag, script chất lượng dữ liệu, text list và sự kiện đã chạy được. Tên trong CSV là tên tham chiếu; không bắt buộc đổi tên đối tượng đang có.
5. Các nhãn tĩnh PLC/Máy/Chế độ/Cảnh báo đã có trong nền mới. Nếu chép cả một nhãn Text riêng thì bỏ nhãn trùng đó, không bỏ ô trạng thái động.

### 3.4. Tạo S06_About

1. Thêm screen `S06_About`, Width=800, Height=312.
2. Đặt `S06_About_800x312.png` làm nền, ảnh ở (0,0), 800 x 312.
3. Thêm các Text/Text box tĩnh cho họ tên, MSSV, phần phụ trách theo CSV. Có bốn vị trí hàng mẫu; có thể thêm/bớt hàng theo danh sách thật. Không cần tạo PLC tag cho tên thành viên.
4. Thêm Button `BTN_EnterOverview`, Left=612, Top=266, Width=160, Height=32, chữ `VÀO TỔNG QUAN`. Nối sự kiện sau khi các trang và HMI_Page đã sẵn sàng ở mục 5.

Bản cập nhật v2 bổ sung khung THIẾT BỊ / PHẦN MỀM ở góc dưới bên trái: PLC S7-1200 CPU 1211C DC/DC/DC; HMI MTP700 Unified Comfort; TIA Portal V20 / WinCC Unified; PLCSIM V20; Factory I/O 2.5.10; WinCC Unified PC Runtime V20. Đây là thiết bị cấu hình và phần mềm mô phỏng của dự án, không phải xác nhận đã có PLC/HMI vật lý.

Vị trí bảng thành viên và nút VÀO TỔNG QUAN giữ nguyên. Tên thành viên không in cố định vào ảnh: nhập vào các đối tượng Text đã chừa theo CSV để có thể thay đổi sau. Nếu đã dùng nền bản đầu, chỉ cần thay ảnh S06_About; không phải chuyển các ô tên/MSSV/phần phụ trách.

### 3.5. Chèn Screen window và thử mở đầu tiên

1. Trong S00_Main, kéo `Screen window` từ Toolbox -> Controls vào.
2. Đặt Name=`Main_Container`, Left=0, Top=88, Width=800, Height=312.
3. Đặt thuộc tính Screen=`S06_About`.
4. Nội dung và cửa sổ cùng kích thước: dùng tỉ lệ 1:1, không cần Fit/co giãn. Kiểm tra không có viền/tiêu đề hoặc thanh cuộn chiếm thêm vùng nội dung.
5. Đặt `S00_Main` làm Start screen. KHÔNG đặt S06_About làm màn hình gốc khởi động.
6. Compile và chạy mô phỏng. Kết quả: nhìn thấy Giới thiệu ở giữa, header/alarm và vùng điều hướng ngoài vẫn còn.

## 4. Chuyển nội dung cũ - làm từng trang một

Sau khi đã chép phần chung sang S00_Main:

1. Đổi tên S03_Manual thành S02_Control; S02_RecipeIO thành S05_Settings; S04_StatsAlarm thành S04_Alarms. Giữ S01_Overview.
2. Thêm S03_Trends. Giữ nguyên các popup hiện có.
3. Trên từng trang cũ, chọn CHỈ các đối tượng động thuộc nội dung, không chọn ảnh nền/header/alarm/nav.
4. Phần lớn tọa độ mới: **Left mới = Left cũ; Top mới = Top cũ - 88**. Với Circle: **Center X giữ nguyên; Center Y mới = Center Y cũ - 88; Radius giữ nguyên**. Nhóm và dịch cả cụm nếu thuận tiện, sau đó kiểm tra lại tọa độ thực của các phần tử.
5. Xóa các bản header/alarm/nav trùng trên trang con sau khi đã xác nhận bản chung hoạt động. Đừng xóa tag hoặc script dùng chung chỉ vì bỏ một đối tượng hiển thị.
6. Đặt trang con Width=800, Height=312; thay bằng PNG đúng tên. Nếu dùng Graphic view, đổi cả kích thước đối tượng nền thành 800 x 312, Left/Top=0.
7. Dùng GUIDE và CSV chỉnh các ngoại lệ dưới đây.

### S01_Overview

- Sơ đồ công nghệ giữ nguyên hướng vật lý: thùng thấp ra trái, thùng cao ra phải. Chỉ đổi nhãn hiển thị; không đổi tag hoặc địa chỉ PLC.
- Bản v3 sửa hướng sơ đồ theo ảnh Factory I/O: băng tải đầu vào ở phía dưới, mũi tên đi lên cụm nạp/chuyển; nhánh thấp ở bên trái, nhánh cao ở bên phải. Đây chỉ là thay đổi hình tĩnh, không đảo I/O, không đổi vị trí hàng đèn, nút hoặc ô số.
- Dời năm đèn xuống hàng dưới sơ đồ theo CSV. Hai đèn nhánh giữ nguyên nguồn cảm biến và quy ước màu đã kiểm thử, không tự chuyển thành đèn motor.
- Ba nút Start/Stop/RESET và ô điều kiện cho phép có vị trí/kích thước mới trong CSV; không áp dụng máy móc Top-88 cho nhóm này.
- Giữ sáu ô sản lượng/mục tiêu và script tính tổng, phần trăm. Không tạo một tag tổng mới nếu đối tượng cũ đang tính tổng bằng script.
- Thêm Button RESET tại vị trí đã chừa. Chức năng RESET toàn hệ thống CHƯA được xác nhận trên PLC: không gán nó chỉ vào Cmd_ResetCount rồi coi như đã reset toàn bộ. Lệnh reset máy, trạng thái chu trình, timer và bộ đếm phải được hoàn thiện/kiểm thử riêng. Không ghi trực tiếp đầu vào Stop/dừng khẩn hoặc Q bằng nút HMI.

### S02_Control

- Tái sử dụng các nút/đèn chạy tay đã tạo; đổi chữ nhánh trái thành nhánh thấp, nhánh phải thành nhánh cao.
- Tag chứa Left/Right vẫn giữ nguyên. Chỉ phần chữ người vận hành đọc mới đổi.
- Nút chuyển chế độ nằm dưới cụm nạp/xả, theo CSV. Giữ FC_ModeSelect/FC_ManualEntry và các liên động đã làm.
- Ô Máy chung hiện có thể chỉ đọc M_Run của tự động. Trạng thái chạy tay tổng hợp và các cơ cấu còn thiếu phải được hoàn thiện riêng, không coi thay nền là hoàn thành chức năng.

### S03_Trends

- Tạo Trend control thật ở ô hướng dẫn; không vẽ đường minh họa vào nền.
- Dùng lại các tag bộ đếm cao/thấp, các ô thống kê/tổng đã có. Nếu muốn lịch sử, cần cấu hình thu thập và logging phù hợp.
- Nền không có giá trị hay đường dữ liệu giả để nhầm với dữ liệu đo.

### S04_Alarms

- Tận dụng Alarm control nếu đã cấu hình; nếu chưa thì thêm Alarm control, không chép một bảng minh họa.
- Vị trí tham chiếu trong CSV. Thời gian, cột và dòng cảnh báo do control hiển thị.
- Các bit đã có: AlarmWord bit 0 dừng khẩn; bit 1 quá thời gian nạp/chuyển. ACK không tự làm điều kiện PLC hết lỗi và không phải lệnh RESET.
- Các đối tượng thống kê/mục tiêu ở S04 cũ có thể chép sang Đồ thị hoặc nhóm cài đặt mục tiêu, không cần xóa để làm lại từ đầu.

### S05_Settings

- Đây là phần nội dung S02_RecipeIO cũ. Bốn ô nhập, dòng đang dùng, trạng thái áp dụng, nút ÁP DỤNG và 14 đèn I/O chủ yếu chỉ dịch Top-88.
- Giữ nguyên Mode Input/output, định dạng số, giới hạn, tag, script và nút gọi POP_RecipeTiming.
- Hai nhãn Text bổ sung trước đây như TXT_DelayLeftLabel/TXT_DelayRightLabel và các Rectangle che chữ cũ có thể bị trùng với chữ đã có trong PNG mới: chỉ xóa nhãn/miếng che trùng, KHÔNG xóa IO field hoặc script.
- Popup công thức và PS_TransferTiming vẫn là bộ đang dùng, không tạo lại dữ liệu công thức chỉ vì đổi tên trang.
- Vị trí BTN_Targets trong CSV là tùy chọn để dùng lại các ô mục tiêu cũ; có thể làm sau khi khung và công thức đã chạy.

## 5. Điều hướng đúng vào Screen window

Tạo HMI tag nội bộ `HMI_Page`, kiểu Int, giá trị khởi tạo 6. Không liên kết PLC.
Ở sự kiện Loaded của S00_Main, có thể SetTagValue HMI_Page=6 để đồng bộ nút sáng khi mở lại khung.

Chép/sửa các nút điều hướng hiện có thành sáu nút, vị trí theo GUIDE/CSV. Sự kiện Click left mouse button gồm hai hàm theo thứ tự:

| Chữ nút | Hàm thứ nhất | Hàm CUỐI: ChangeScreen / Screen name |
|---|---|---|
| 01 TỔNG QUAN | SetTagValue HMI_Page=1 | S01_Overview |
| 02 ĐIỀU KHIỂN | SetTagValue HMI_Page=2 | S02_Control |
| 03 ĐỒ THỊ | SetTagValue HMI_Page=3 | S03_Trends |
| 04 CẢNH BÁO | SetTagValue HMI_Page=4 | S04_Alarms |
| 05 CÀI ĐẶT | SetTagValue HMI_Page=5 | S05_Settings |
| 06 GIỚI THIỆU | SetTagValue HMI_Page=6 | S06_About |

**Screen window path của tất cả các ChangeScreen trên phải là `~/Main_Container`.** Chọn đối tượng bằng danh sách chọn nếu có để tránh nhập sai tên.

- Nút VÀO TỔNG QUAN trên Giới thiệu: HMI_Page=1 rồi ChangeScreen S01_Overview vào cùng đường dẫn.
- Nút XEM CẢNH BÁO trên khung: HMI_Page=4 rồi ChangeScreen S04_Alarms vào cùng đường dẫn.
- ChangeScreen luôn đứng cuối danh sách hàm. Không để đường dẫn trống hoặc trỏ về màn hình gốc.
- Bốn nút cũ từng được tô sáng cố định theo từng trang. Nay chỉ có một bộ nút, nên dùng HMI_Page để tô nút tương ứng. Chọn: nền RGB 36,90,119 / chữ trắng; không chọn: nền 231,235,238 / chữ 38,51,60. Điều kiện màu của nút i là HMI_Page=i.

## 6. Các thứ cần giữ để giảm công làm lại

- Toàn bộ PLC tag, địa chỉ, DB_HMI, FC_ApplyRecipe và logic timer hiện có.
- Script dùng Tags(...), text list và điều kiện cho phép của đối tượng đã kiểm thử.
- Login/Logout, tên người dùng, script chất lượng dữ liệu và cảnh báo ưu tiên.
- Bốn tham số thời gian, giá trị đang dùng, PS_TransferTiming, popup công thức và công thức Runtime đã lưu.
- Các đối tượng nhập/hiển thị, không thay chúng bằng ảnh chứa con số.

Script có truy cập đối tượng qua Screen.Items hoặc đường dẫn screen cụ thể phải rà lại sau khi chuyển sang màn hình khung. Không tự đổi các tên tag Left/Right sang Low/High.

## 7. Kiểm thử trước khi bỏ cấu trúc cũ

1. Start simulation mở khung và Giới thiệu trước tiên.
2. VÀO TỔNG QUAN mở đúng trang trong Main_Container.
3. Bấm lần lượt sáu nút; header/alarm/nav không biến mất, không xuất hiện thêm một bộ header/nav bên trong.
4. Không có thanh cuộn ở tỉ lệ 1:1; không bị cắt ô phía dưới.
5. S01 đọc đúng bộ đếm, phần trăm, điều kiện cho phép; Start/Stop vẫn gửi đúng yêu cầu.
6. S05 đọc/nhập đủ bốn tham số; gọi popup; nạp vào bản nháp; ÁP DỤNG khi máy dừng.
7. Kiểm tra chế độ và điều khiển tay đã triển khai; các nút chưa có logic không coi là đã hoàn thành chỉ vì xuất hiện trên nền.
8. Tên thành viên còn trống là chủ ý; điền sau bằng đối tượng Text trong TIA.

Tham khảo kỹ thuật: Siemens ChangeScreen (RT Unified), hai tham số Screen name và Screen window path; hàm phải đứng cuối danh sách sự kiện:
https://docs.tia.siemens.cloud/r/en-us/v20/using-system-functions-rt-unified/system-functions-rt-unified/changescreen-rt-unified

## 8. Dựng lại nền khi cần sửa

Yêu cầu Python, Pillow và font Arial hỗ trợ tiếng Việt trên Windows:

```powershell
python .\Source\build_backgrounds.py
```

Mã chỉ xuất tài nguyên trong thư mục bộ nền này. Nó không cấu hình đối tượng WinCC hoặc can thiệp dự án native.
