# Tiến độ HMI băng tải phân loại

*Nhóm 2 · Ghi nhận ngày 03/12/2026 (UTC+7)*

Nhóm đã chạy thử dây chuyền phân loại trên mô phỏng. Thùng thấp đi sang trái, thùng cao đi sang phải. Việc cần kiểm tra trước là độ trễ đèn và ô trạng thái ở trang **Điều khiển**.

## Tổng quan và đặt lại dây chuyền

<a href="HMI_Unified_ScreenWindow_2026-11-27/Previews/S01_Overview_v4_MINH_HOA.png"><img src="HMI_Unified_ScreenWindow_2026-11-27/Previews/S01_Overview_v4_MINH_HOA.png" width="100%" alt="Trang Tổng quan với sơ đồ hai nhánh băng tải, các nút vận hành và bảng sản lượng."></a>

*Bản xem trước S01 v4. Các con số trong ảnh dùng để minh họa bố cục.*

Trên **Tổng quan (S01)**, nhóm đã thử **Khởi động**, **Dừng** và **Đặt lại**. Khi thùng qua cảm biến cuối nhánh, PLC tăng `Count_Left` ở nhánh trái hoặc `Count_Right` ở nhánh phải. Khi thùng cao đi qua cụm đo, cả hai đèn cảm biến cao/thấp có thể cùng sáng vì HMI hiển thị tín hiệu trực tiếp từ cảm biến.

<img src="assets/readme/luong-dat-lai.svg" width="100%" alt="Bấm Đặt lại trên HMI. PLC dừng dây chuyền, đưa hai bộ đếm về 0 rồi phát xung 500 ms để trả scene Factory I/O về trạng thái ban đầu.">

Khi bấm **Đặt lại**, PLC dừng dây chuyền, đưa hai bộ đếm về 0 và phát xung 500 ms ở `Q_FIO_Reset (%Q1.2)` để trả scene về trạng thái ban đầu. Sau đó HMI về **Tự động** và chờ lệnh khởi động. Tham số thời gian và mục tiêu sản lượng vẫn được giữ.

## Điều khiển bằng tay

<a href="HMI_Unified_ScreenWindow_2026-11-27/Previews/S02_Control_v4_MINH_HOA.png"><img src="HMI_Unified_ScreenWindow_2026-11-27/Previews/S02_Control_v4_MINH_HOA.png" width="100%" alt="Trang Điều khiển với nút chuyển chế độ, ba cụm điều khiển băng tải và các nút giữ để nạp, xả, chuyển trái hoặc phải."></a>

*Bản xem trước S02 v4.*

Nhóm đã thử chuyển chế độ và điều khiển ba băng tải. Mỗi băng tải có nút **Chạy**, **Dừng** và **Chạy nhấp**. Các cơ cấu nạp, xả và chuyển trái/phải chạy khi giữ nút. Khi rời S02, HMI gửi lệnh dừng băng tải và xóa lệnh giữ. Lệnh giữ hiện chưa có cơ chế giám sát riêng khi HMI mất kết nối.

Đèn và ô chữ theo dõi **lệnh đầu ra PLC**. Trong lượt thử, chúng đổi chậm khoảng 1 giây. Lần thử tiếp theo sẽ đối chiếu thời điểm PLC tắt đầu ra, băng tải trong Factory I/O dừng và HMI đổi trạng thái.

## Các màn hình còn lại

| Màn hình | Tình hình hiện tại |
| --- | --- |
| **S00 · Khung chung** | Có ảnh chạy thử thanh trạng thái, đăng nhập, cảnh báo ưu tiên và điều hướng. Khi mở Runtime, khung nạp S06 trước. |
| **S03 · Đồ thị** | Có bố cục và hướng dẫn gắn hai bộ đếm. Cần thử đồ thị trên Runtime. Nếu cần xem lại dữ liệu cũ, phải cấu hình nhật ký. |
| **S04 · Cảnh báo** | Cảnh báo ưu tiên xem được trên S00. Cần hoàn thiện danh sách S04 rồi thử phát, xác nhận và kiểm tra trạng thái khi hết lỗi. |
| **S05 · Cài đặt** | Có giám sát 7 đầu vào, 7 đầu ra và bốn ô thời gian. Công thức đã được thử ở bố cục trước, cần kiểm tra lại trên S05. Đổi nhánh ra và đếm theo loại thùng vẫn thuộc kế hoạch v4. |
| **S06 · Giới thiệu** | Đã có phần giới thiệu đề tài và thiết bị. Còn chờ danh sách thành viên. |

Trên S05, **Write to PLC** nạp công thức vào các ô nháp. Sau khi dừng dây chuyền và các cơ cấu chạy tay, bấm **Áp dụng** để PLC kiểm tra cả bốn giá trị rồi cập nhật cùng lúc. Timeout chỉ theo dõi công đoạn nạp/chuyển. Khi hết giờ, PLC báo cảnh báo và dây chuyền tiếp tục theo logic đang chạy. Bản ghi công thức trong Runtime cần Export/Import riêng khi chuyển máy.

## Máy chạy thử

Nhóm dùng **TIA Portal V20**, **S7-PLCSIM V20** với CPU 1211C DC/DC/DC, **Factory I/O 2.5.10** và **WinCC Unified PC Runtime V20 Second Edition** qua WebRH trên Edge. Dự án cấu hình HMI MTP700 Unified Comfort (800 × 480). Cần bấm ▶ trong Factory I/O trước khi bấm **Khởi động** trên HMI.

Driver từng báo đã kết nối nhưng PLC đọc đầu vào toàn FALSE. Sau khi cài Factory I/O 2.5.10, nhóm đã chạy được mô hình. WebRH cũng đã mở được sau lỗi IIS 500.19, nhưng nhóm chưa xác định thao tác nào xử lý dứt điểm.

Các lượt thử đến nay đều trên máy phát triển. Nhóm còn phải thử trên máy thứ hai, trên PLC/HMI thật, kiểm tra phân quyền và chạy dài hạn.

## Việc làm tiếp

1. Đo lại độ trễ S02 trên cả ba băng tải. Kiểm tra chu kỳ đọc tag đầu ra và sự kiện cập nhật ô chữ.
2. Chạy đồ thị S03 với hai bộ đếm và thử vòng đời cảnh báo trên S04.
3. Thử lại bốn tham số trên S05. Khi bổ sung đổi nhánh, cần khóa việc đổi lúc cơ cấu còn chạy hoặc thùng còn trên dây chuyền, rồi kiểm tra bộ đếm theo loại thùng.
4. Điền danh sách nhóm, rà nhãn tiếng Việt và lưu ảnh chạy thử. Clone dự án sang máy khác, dựng lại Runtime và thử chuyển công thức đã lưu.

## Tài liệu tra cứu

- [Mở dự án và chạy mô phỏng](README.md)
- [Bảng địa chỉ PLC và I/O](Engineering_Docs/01_PLC_Tags/README.md) · [Logic điều khiển, reset và timer](Engineering_Docs/03_PLC_Functions/README.md)
- [Vận hành và áp dụng công thức](Engineering_Docs/05_Operation_Guide/README.md) · [Các lỗi thường gặp](Engineering_Docs/04_Fault_Analysis/README.md)
- [Ghi chú thiết kế v4](HMI_Unified_ScreenWindow_2026-11-27/Docs/THAY_DOI_V4.md) · [Vị trí đối tượng trên HMI](HMI_Unified_ScreenWindow_2026-11-27/Docs/Vi_tri_doi_tuong.csv)

<details>
<summary>Nhật ký GitHub</summary>

<!-- AUTO-PROGRESS:START -->
Các commit tại lần cập nhật tự động gần nhất.

- **Thời điểm commit nguồn mới nhất:** 19/11/2026 20:27 (UTC+7).
- **Phiên bản nguồn:** [`6635d50`](https://github.com/duc2605/HMI/commit/6635d506a96e820952d0df08b113e4e892f6be86).
- **Nội dung cập nhật:** Update WinCC Unified project and S01/S02 documentation.

| Ngày (UTC+7) | Commit | Nội dung | Mô tả commit |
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
<!-- AUTO-PROGRESS:END -->

</details>
