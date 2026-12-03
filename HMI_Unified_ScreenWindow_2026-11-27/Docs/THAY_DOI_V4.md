# Bản v4 - loại thùng, hướng ra và cách trình bày

Ngày 27/11/2026. Các nội dung dưới đây được ưu tiên khi khác với tọa độ/mô tả v1-v3.
Đây là bộ nền, bố cục đối tượng và bản xem trước. Chưa sửa chương trình native TIA hoặc kiểm thử PLC.

## 1. Input là thùng hàng

Input ở đây là **loại thùng cần phân loại**: thùng thấp, thùng cao. Hai cảm biến đang dùng vẫn giữ nguyên địa chỉ và ý nghĩa; không thêm ô nhập ngưỡng chiều cao mm.

Trang S05_Settings có hai dòng:

| Input / loại thùng | Output / nhánh ra |
|---|---|
| Thùng thấp | Chọn NHÁNH TRÁI hoặc NHÁNH PHẢI |
| Thùng cao | Chọn NHÁNH TRÁI hoặc NHÁNH PHẢI |

Mỗi lựa chọn có thể đổi độc lập. Hai loại cùng một nhánh được biểu diễn rõ, không tự cấm khi chưa có yêu cầu công nghệ.

Hai ô hướng ra là Symbolic IO field thật, không nằm trong ảnh nền. HMI tag mới được ĐỀ XUẤT, chưa có xác nhận tạo trên PLC:

| HMI tag | Kiểu | Mục đích | Giá trị ban đầu |
|---|---|---|---|
| HMI_Edit_LowRoute | Int | Hướng ra nháp của thùng thấp | 1 |
| HMI_Edit_HighRoute | Int | Hướng ra nháp của thùng cao | 2 |
| HMI_LowRoute_Active | Int | Hướng ra thấp PLC đang dùng | 1 |
| HMI_HighRoute_Active | Int | Hướng ra cao PLC đang dùng | 2 |

Text list TL_Route: 1=NHÁNH TRÁI, 2=NHÁNH PHẢI. Chọn Mode Input/output trong Miscellaneous của Symbolic IO field.

Giữ bốn tham số thời gian. Hai tham số DelayLeft/DelayRight vẫn thuộc cơ cấu chuyển TRÁI/PHẢI vật lý. Không đổi ý nghĩa của timer theo việc đổi tên loại thùng.

## 2. Công thức phải chứa cả hướng ra

- Bổ sung hai item LowRoute và HighRoute vào Parameter set type đang dùng. Giữ tên PS_TransferTiming để hạn chế thay đổi tham chiếu.
- Hai item dùng các HMI_Edit...Route kiểu Int, giá trị 1 hoặc 2, không có đơn vị.
- Write to PLC của control chỉ nạp bản nháp. ÁP DỤNG trên S05 mới yêu cầu PLC cập nhật giá trị đang dùng.
- PLC cần mở rộng FC_ApplyRecipe để kiểm tra và chấp nhận **đồng thời bốn thời gian và hai hướng ra**. Không áp dụng một phần nếu một giá trị sai.
- Cần khóa áp dụng khi đang tự động, đang chạy tay hoặc còn kiện/chu trình đang xử lý. Điều kiện chỉ NOT M_Run hiện tại chưa đủ cho toàn bộ tình huống mới.
- Các bản ghi công thức cũ phải điền hai hướng ra và lưu lại. Không giả định chúng đã chứa hai item mới.
- Dòng ĐANG DÙNG/CHỜ ÁP DỤNG và phần giá trị đang dùng trên HMI phải so sánh/hiển thị cả sáu tham số.

Chỉ sửa PNG hoặc thêm hai dropdown không làm PLC tự đảo hướng.

## 3. S01_Overview - định hướng hiệu năng cao

- Sơ đồ chức năng chữ T, đầu vào ở dưới hướng lên; bỏ các nét con lăn trang trí. Màu bình thường trung tính, màu nổi phục vụ bất thường.
- Giữ một hàng đèn riêng bên dưới để không nhầm ký hiệu cơ khí với đèn trạng thái.
- Giá trị thực, mục tiêu, tổng và phần trăm nằm cùng một vùng để đối chiếu; bổ sung một thanh tỷ lệ nhỏ.
- Vị trí nhánh vật lý trái/phải giữ cố định. Nhãn **loại thùng** được đặt bằng Text box động, không in cố định vào PNG.
- Tên ở hàng đèn nhánh cũng phải theo cấu hình đang dùng. Giữ nguyên tín hiệu cảm biến vật lý và quy ước màu đã kiểm thử.
- Chỉ cập nhật nhãn theo HMI_...Route_Active, không theo ô nhập nháp chưa được PLC chấp nhận.

| Thấp đang dùng | Cao đang dùng | Nhãn bên trái | Nhãn bên phải |
|---|---|---|---|
| Trái | Phải | NHÁNH THẤP | NHÁNH CAO |
| Phải | Trái | NHÁNH CAO | NHÁNH THẤP |
| Trái | Trái | NHÁNH CAO + THẤP | KHÔNG NHẬN |
| Phải | Phải | KHÔNG NHẬN | NHÁNH CAO + THẤP |

**Bộ đếm:** HMI_Count_High/Low có thể giữ tên, nhưng dữ liệu phải đếm theo LOẠI THÙNG. Nguồn Count_Right/Count_Left hiện tại chỉ đếm nhánh vật lý, không còn luôn tương ứng cao/thấp sau khi đổi hướng. Không chỉ đổi nhãn hoặc đổi alias mỗi lần chọn công thức, vì sẽ làm sai số tích lũy. Cần lưu loại của kiện tới sự kiện đếm và sửa logic đếm phù hợp trước khi nghiệm thu đảo hướng.

## 4. S02_Control - ưu tiên công thái học

- Chuyển chọn chế độ lên một hàng riêng trên cùng; hai nút cao 40 px.
- Các nút chạy/dừng/jog cùng kích thước 106 x 40, thứ tự lặp lại giữa ba băng tải.
- Dừng luôn ở cùng vị trí trong mỗi nhóm, có chữ rõ và nền đậm trung tính.
- Các nút giữ nạp/xả/chuyển có kích thước 172 x 40, tách khoảng trống giữa các hàng.
- Nhãn điều khiển tay ghi đúng cơ cấu vật lý TRÁI/PHẢI. Không đổi tác dụng của nút chạy tay khi đổi công thức.
- Đèn lệnh và chữ trạng thái đi cùng nhau; không chỉ phân biệt bằng màu.
- Dùng lại sự kiện và liên động đã chạy được. Các lệnh giữ cần xử lý nhả/mất liên lạc/đổi màn hình tại PLC, không coi bố cục mới là đã hoàn thành phần đó.

Các tọa độ S02 đã thay đổi so với v3 để tăng vùng bấm. Tra lại ảnh GUIDE và CSV v4, không áp dụng nguyên Top-88 cho các nhóm này.

## 5. S04_Alarms - ưu tiên công thái học

- Bảng cảnh báo dành phần lớn vùng nội dung, chữ dễ đọc và chọn nguyên dòng.
- Các cột quan trọng: thời gian, nội dung, trạng thái. Chỉ hiển thị dữ liệu thật từ Alarm control.
- Hàng thao tác phía dưới có nút cao 40 px: ĐANG TÁC ĐỘNG, LỊCH SỬ và XÁC NHẬN (ACK).
- ACK chỉ tác động lên cảnh báo được chọn theo cấu hình, không tự reset PLC, xóa bộ đếm hoặc xóa lịch sử.
- Lịch sử chỉ sử dụng khi đã cấu hình nguồn lưu trữ; không biến các dòng minh họa thành dữ liệu chạy thật.

## 6. Những phần giữ lại

Khung S00, trang Đồ thị S03 và Giới thiệu S06 giữ bố cục v3. Giữ tag và đối tượng đang dùng khi phù hợp; các phần phải bổ sung là hai hướng ra trong công thức, nhãn loại thùng động, điều kiện áp dụng, phân luồng PLC và đếm theo loại hàng.

Ảnh trong Backgrounds là nền sạch; ảnh trong Guides có số vị trí; ảnh trong Previews chứa số liệu/nút minh họa để xem bố cục, KHÔNG nhập Previews làm nền Runtime.

## 7. Cơ sở thiết kế

Áp dụng các nguyên tắc hiển thị rõ trạng thái và bất thường, nhóm thao tác nhất quán và vùng bấm thuận tiện. Đây là lựa chọn thiết kế của dự án, chưa phải chứng nhận tuân thủ tiêu chuẩn.

- ISA, How to Maximize Operator Effectiveness with a High-Performance HMI: https://www-prod.isa.org/web/acom/article/the-high-performance-hmi
- Siemens, Unified Design Practice: https://www.siemens.com/en-us/products/simatic-hmi/unified-design-practice/
- Siemens HMI Template Suite, ví dụ kích thước nút tối thiểu 40 x 40 px của bộ mẫu: https://cache.industry.siemens.com/dl/files/767/91174767/att_1150708/v2/91174767_HMITemplateSuite_DOC_V5_en.pdf
