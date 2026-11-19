# HMI: THÙNG CAO / THÙNG THẤP — WINCC UNIFIED

Bản màu trung tính theo hướng ISA-101, ngày30/10/2026. Bốn Graphics 800×480, không camera. Đã bỏ nhóm sản phẩm thứ ba và cơ cấu xy lanh giả định của mẫu cũ.

- Nhập ảnh sạch trong Graphics, KHÔNG dùng Preview làm nền.
- Preview chứa giá trị minh họa, tổng215/350=61.4%.
- Docs/Object_Properties.csv và PROPERTIES_TUNG_DOI_TUONG.md: tọa độ, tag đề xuất, màu, hành vi đối tượng.
- Docs/Tag_Register.csv: nguồn PLC cũ và tag cần bổ sung.
- Docs/HUONG_DAN_TIA_ISA101.md: cách triển khai trong Unified và giới hạn.
- Chưa xác định nhánh trái/phải ứng với loại cao/thấp: phải đối chiếu logic PLC trước khi map Count_Left/Right.

Các Graphics dùng lại được ở Unified; chúng không phải file project TIA và không tự tạo nút/tag/recipe/PLC. API Comfort như ShowPopupScreen, ActivateScreen và VBScript cũ không đi kèm bản này.
