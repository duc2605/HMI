# Hệ thống HMI – PLC Băng Tải Phân Loại Thùng 3 Nhánh Linh Hoạt (Nhóm 2 – ME4508)

Đồ án bài tập lớn học phần **Giao diện người máy (ME4508 – Mã lớp 173131)**, Khoa Cơ điện tử – Trường Cơ khí, Đại học Bách khoa Hà Nội (GVHD: **PGS. TS. Lê Giang Nam**).

Hệ thống mô phỏng vòng kín một dây chuyền băng tải phân loại thùng theo **3 mức chiều cao (Thấp / Trung bình / Cao)** với **3 nhánh đầu ra linh hoạt (Trái / Phải / Hàng lỗi đi thẳng)**, tích hợp điều khiển định tâm pallet vòng kín 3 giai đoạn trên PLC **SIMATIC S7-1200**, giao diện giám sát **WinCC Unified (MTP700 Unified Comfort 800 × 480 px)** và mô hình 3D **Factory I/O 2.5.10**.

---

## 1. Thành viên Nhóm 2

| STT | Họ và tên | MSSV | Vai trò |
| :-: | :--- | :-: | :-: |
| 1 | Đinh Duy Đức | 20236111 | Nhóm trưởng |
| 2 | Mạc Minh Tuấn | 20236356 | Thành viên |
| 3 | Phạm Quốc Việt | 202417611 | Thành viên |
| 4 | Trần Văn Thái | 20236316 | Thành viên |
| 5 | Thân Quỳnh Anh | 202417286 | Thành viên |

---

## 2. Cấu trúc thư mục dự án

```text
HMI/
├── Nhom2_FactoryIO_Template_S7-1200_V20_Version1/   # Dự án TIA Portal V20 chính (PLC_1 + HMI_2)
│   └── Nhom2_FactoryIO_Template_S7-1200_V20_Version1.ap20
├── Nhom2_FactoryIO_My Scenes_Version1/              # Scene mô phỏng 3D Factory I/O 2.5.10
│   └── Nhom2_IOFactory_Version1.factoryio
├── Nhom2_PLCSIMV20_Version1/                        # Dự án máy ảo S7-PLCSIM V20
├── PLC_Sources_V5_Reject/                           # Mã nguồn SCL tham khảo cho các khối phân loại 3 nhánh
├── HMI_Unified_ScreenWindow_2026-11-27/             # Ảnh nền gốc và tài liệu dựng màn hình WinCC Unified
├── Engineering_Docs/                                # Tài liệu kỹ thuật PLC Tags, HMI Tags, hàm PLC, phân tích lỗi
├── scripts/Repair-UnifiedWebRH.ps1                  # Script sửa nhanh lỗi dịch vụ WebRH trên Windows
└── README.md                                        # Hướng dẫn cài đặt và vận hành hệ thống
```

---

## 3. Yêu cầu phần mềm & Thông số kết nối

### Phần mềm cần cài đặt
- **Siemens TIA Portal V20** (STEP 7 Professional + WinCC Unified Engineering)
- **Siemens S7-PLCSIM V20**
- **WinCC Unified PC Runtime V20** (truy cập qua trình duyệt WebRH)
- **Factory I/O 2.5.10**

### Thông số truyền thông & Tài khoản đăng nhập (UMAC)

| Hạng mục | Cấu hình |
| :--- | :--- |
| Bộ điều khiển (`PLC_1`) | SIMATIC S7-1200 CPU 1211C DC/DC/DC · IP `192.168.0.1` / `255.255.255.0` |
| Màn hình HMI (`HMI_2`) | SIMATIC MTP700 Unified Comfort (800 × 480) · IP `192.168.0.3` / `255.255.255.0` |
| Kết nối truyền thông | `HMI_Connection_2` trên mạng `PN/IE_1` · Access point: `S7ONLINE` |
| Driver Factory I/O | **Siemens S7-PLCSIM** (Model S7-1200) · 17 DI (`%I0.0..%I2.0`), 12 DQ (`%Q0.0..%Q1.3`) |
| Tài khoản `admin` / `admin` | **HMI Administrator** — Toàn quyền trên cả 6 màn hình, công thức và phân tuyến 3 nhánh |
| Tài khoản `maint` / `maint` | **HMI Operator + Maintenance** — Vận hành + mở khóa chế độ Bằng tay (`S02_Control`) |
| Tài khoản `user` / `user` | **HMI Operator** — Vận hành Tổng quan (`S01`), cài mục tiêu, xem Đồ thị (`S03`) & Cảnh báo (`S04`) |

---

## 4. Hướng dẫn khởi chạy hệ thống (4 bước)

Thực hiện đúng thứ tự 4 bước sau để hệ thống đồng bộ ổn định và không báo lỗi `E-Stop` giả:

1. **Bước 1 – Tải chương trình PLC vào S7-PLCSIM V20:**
   - Mở `Nhom2_FactoryIO_Template_S7-1200_V20_Version1/Nhom2_FactoryIO_Template_S7-1200_V20_Version1.ap20` bằng **TIA Portal V20**.
   - Chọn `PLC_1` → **Compile** (0 lỗi) → bấm **Start Simulation** → tải chương trình xuống S7-PLCSIM V20 và chuyển CPU sang trạng thái **RUN**.
2. **Bước 2 – Kết nối và chạy Factory I/O 2.5.10:**
   - Mở file `Nhom2_FactoryIO_My Scenes_Version1/Nhom2_IOFactory_Version1.factoryio`.
   - Vào **File → Drivers**, chọn **Siemens S7-PLCSIM** (Model `S7-1200`), bấm **CONNECT** cho tới khi hiện tích xanh.
   - Bấm nút **Run (▶)** trên thanh công cụ Factory I/O để cấp tín hiệu `I_FIO_Running (%I1.5 = 1)` và các tiếp điểm thường đóng `I_Stop / I_EStop (= 1)`.
3. **Bước 3 – Khởi chạy WinCC Unified Runtime (WebRH):**
   - Trong TIA Portal V20, chọn `HMI_2` → **Compile** (0 lỗi) → **Start Simulation** (hoặc mở trình duyệt vào WinCC Unified WebRH).
   - Bấm nút **ĐĂNG NHẬP** ở góc trên bên phải và đăng nhập bằng `admin / admin` (hoặc `maint / maint`, `user / user`).
4. **Bước 4 – Kiểm tra kết nối và vận hành:**
   - Kiểm tra dải trạng thái trên cùng báo `PLC: KẾT NỐI` và 2 ô nhịp sống `PLC HB / HMI HB` ở trang **05 Cài đặt** tăng đều.
   - Chọn công thức mong muốn (`CT 1..CT 4` hoặc tùy chỉnh) rồi bấm **ÁP DỤNG** khi máy đang dừng.
   - Quay về trang **01 TỔNG QUAN**, bấm **MỤC TIÊU** nếu cần đặt kế hoạch sản lượng, sau đó bấm **KHỞI ĐỘNG** để chạy dây chuyền.

---

## 5. Tính năng chính của hệ thống

- **6 màn hình chức năng + 2 Popup trên khung chung `S00_Main`:**
  - `S01_Overview` + `POP_Targets`: Sơ đồ phân loại 3 nhánh trực quan, khởi động/dừng/đặt lại, bảng sản lượng/mục tiêu và lý do hàng lỗi gần nhất.
  - `S02_Control`: Chọn chế độ Tự động / Bằng tay, chạy duy trì / chạy nhấp (Jog) 4 băng tải và giữ nút 4 cơ cấu bàn chuyển hướng có khóa loại trừ lẫn nhau.
  - `S03_Trends`: Đồ thị xu hướng sản lượng thời gian thực (Thùng TB/Cao, Thùng thấp, Tổng đạt, Hàng lỗi).
  - `S04_Alarms`: Quản lý 7 cảnh báo rời rạc (`HMI_AlarmWord` bit `0..6`), bộ lọc Đang tác động / Lịch sử và nút Xác nhận.
  - `S05_Settings` + `POP_RecipeTiming`: Quản lý **4 công thức mẫu** và công thức tùy chỉnh, ma trận phân tuyến 3 × 3 linh hoạt, tự động khóa chỉnh sửa khi mất kết nối PLC và bảng giám sát 10 DI / 8 DQ / Heartbeat.
  - `S06_About`: Thông tin đề tài, 4 phần mềm sử dụng và danh sách thành viên Nhóm 2.
- **Thuật toán PLC S7-1200 ổn định:** Định tâm pallet vòng kín 3 giai đoạn bằng `Q_Unload`, khóa chống va chạm đầu vào `o_ChainBusy`, băng tải nhánh lỗi trễ ngắt `TOF 12 s`, giám sát kẹt kiện `> 6 s` và watchdog nhịp sống `> 4 s` tự nhả lệnh chạy tay.
- **Cơ sở dữ liệu biến chuẩn hóa:** Đầy đủ **43 PLC Tags**, **76 biến `DB_HMI`** và **80 HMI Tags** đã được sắp xếp theo nhóm địa chỉ/chức năng và chú thích tiếng Việt đầy đủ trong TIA Portal V20.
