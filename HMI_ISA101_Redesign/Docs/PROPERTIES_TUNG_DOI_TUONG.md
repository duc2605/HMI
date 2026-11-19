# PROPERTIES — HAI LOẠI THÙNG, WINCC UNIFIED

Tọa độ pixel 800×480. Type là loại đối tượng cần tạo tương ứng trong Unified; Events mô tả hành vi, không phải VBScript/API có thể dán chạy.

## Trang 1

| Name | Type | X | Y | W | H | Tag | Profile | Text / hành vi | Nền RGB | Chữ RGB |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| BTN_Login | Button | 610 | 9 | 178 | 32 | — | BUTTON | ĐĂNG NHẬP; Mở đăng nhập Unified đã cấu hình | 231,235,238 | 38,51,60 |
| IO_Comm | SymbolicIO | 54 | 57 | 128 | 24 | HMI_CommState | STATE | ;  | Theo profile | Theo profile |
| IO_Machine | SymbolicIO | 236 | 57 | 132 | 24 | HMI_StateCode | STATE | ;  | Theo profile | Theo profile |
| IO_Mode | SymbolicIO | 440 | 57 | 122 | 24 | HMI_Mode | STATE | ;  | Theo profile | Theo profile |
| IO_AlarmCount | IO | 646 | 57 | 142 | 24 | HMI_ActiveAlarmCount | VALUE | ;  | Theo profile | Theo profile |
| AV_Priority | AlarmView | 92 | 410 | 556 | 22 | — | ALARM | ;  | Theo profile | Theo profile |
| BTN_Alarms | Button | 660 | 405 | 128 | 32 | — | BUTTON | XEM CẢNH BÁO; Chuyển screen Unified Trang4 | 231,235,238 | 38,51,60 |
| NAV_1 | Button | 12 | 444 | 182 | 32 | — | NAV_ACTIVE | 01  TỔNG QUAN; Chuyển screen Unified Trang1 | 36,90,119 | 255,255,255 |
| NAV_2 | Button | 210 | 444 | 182 | 32 | — | NAV | 02  CÔNG THỨC & I/O; Chuyển screen Unified Trang2 | 231,235,238 | 38,51,60 |
| NAV_3 | Button | 408 | 444 | 182 | 32 | — | NAV | 03  BẰNG TAY; Chuyển screen Unified Trang3 | 231,235,238 | 38,51,60 |
| NAV_4 | Button | 606 | 444 | 182 | 32 | — | NAV | 04  THỐNG KÊ & LỖI; Chuyển screen Unified Trang4 | 231,235,238 | 38,51,60 |
| LED_High | Circle | 36 | 151 | 14 | 14 | HMI_DI_High | DI | ;  | Theo profile | Theo profile |
| LED_Low | Circle | 124 | 151 | 14 | 14 | HMI_DI_Low | DI | ;  | Theo profile | Theo profile |
| LED_Entry | Circle | 305 | 183 | 14 | 14 | HMI_Q_Entry | DI | ;  | Theo profile | Theo profile |
| LED_Left | Circle | 58 | 234 | 14 | 14 | HMI_Q_Left | DI | ;  | Theo profile | Theo profile |
| LED_Right | Circle | 472 | 234 | 14 | 14 | HMI_Q_Right | DI | ;  | Theo profile | Theo profile |
| BTN_Start | Button | 26 | 351 | 112 | 32 | HMI_Start | BUTTON | KHỞI ĐỘNG; Press: request1; Release: request0 | 237,243,247 | 36,90,119 |
| BTN_Stop | Button | 150 | 351 | 112 | 32 | HMI_Stop | STOP | DỪNG; Press: request1; Release: request0 | 76,89,99 | 255,255,255 |
| IO_Permissive | SymbolicIO | 276 | 353 | 242 | 28 | HMI_PermissiveCode | STATE | ;  | Theo profile | Theo profile |
| IO_CountHigh | IO | 620 | 159 | 68 | 28 | HMI_Count_High | VALUE | ;  | Theo profile | Theo profile |
| IO_TargetHigh | IO | 706 | 159 | 68 | 28 | HMI_Target_High | VALUE | ;  | Theo profile | Theo profile |
| IO_CountLow | IO | 620 | 204 | 68 | 28 | HMI_Count_Low | VALUE | ;  | Theo profile | Theo profile |
| IO_TargetLow | IO | 706 | 204 | 68 | 28 | HMI_Target_Low | VALUE | ;  | Theo profile | Theo profile |
| IO_CountTotal | IO | 620 | 249 | 68 | 28 | HMI_Count_Total | VALUE | ;  | Theo profile | Theo profile |
| IO_TargetTotal | IO | 706 | 249 | 68 | 28 | HMI_Target_Total | VALUE | ;  | Theo profile | Theo profile |
| BAR_Completion | Bar | 556 | 337 | 218 | 20 | HMI_CompletionPct | BAR | ;  | Theo profile | Theo profile |

### Ghi chú

- **BTN_Login**: Tái sử dụng popup đăng nhập; không ghi cứng ADMIN
- **IO_Comm**: Mới: 0 không hợp lệ, 1 có dữ liệu; cần logic chất lượng/heartbeat
- **IO_Machine**: Mới: 0 dừng,1 chạy,2 lỗi,3 không hợp lệ; không dựa vào nhấn nút
- **IO_Mode**: Có tag; đang gán cố định 1 và từng báo 190004, phải sửa trước nghiệm thu
- **IO_AlarmCount**: Mới: số alarm active, không phải giá trị AlarmWord
- **AV_Priority**: Active alarms; nền sạch không có dòng dữ liệu giả
- **BTN_Alarms**: Chỉ mở trang 4, không acknowledge mọi alarm
- **LED_Entry**: Đầu ra PLC, không phải phản hồi motor
- **LED_Left**: Đầu ra PLC, không phải phản hồi motor
- **LED_Right**: Đầu ra PLC, không phải phản hồi motor
- **IO_Permissive**: PLC tính điều kiện, không đặt chữ cố định
- **IO_TargetHigh**: Target active, chỉ đọc trên trang1
- **IO_TargetLow**: Target active, chỉ đọc trên trang1
- **IO_TargetTotal**: Target active, chỉ đọc trên trang1
- **BAR_Completion**: 215/350; xử lý TargetTotal0

## Trang 2

| Name | Type | X | Y | W | H | Tag | Profile | Text / hành vi | Nền RGB | Chữ RGB |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| BTN_Login | Button | 610 | 9 | 178 | 32 | — | BUTTON | ĐĂNG NHẬP; Mở đăng nhập Unified đã cấu hình | 231,235,238 | 38,51,60 |
| IO_Comm | SymbolicIO | 54 | 57 | 128 | 24 | HMI_CommState | STATE | ;  | Theo profile | Theo profile |
| IO_Machine | SymbolicIO | 236 | 57 | 132 | 24 | HMI_StateCode | STATE | ;  | Theo profile | Theo profile |
| IO_Mode | SymbolicIO | 440 | 57 | 122 | 24 | HMI_Mode | STATE | ;  | Theo profile | Theo profile |
| IO_AlarmCount | IO | 646 | 57 | 142 | 24 | HMI_ActiveAlarmCount | VALUE | ;  | Theo profile | Theo profile |
| AV_Priority | AlarmView | 92 | 410 | 556 | 22 | — | ALARM | ;  | Theo profile | Theo profile |
| BTN_Alarms | Button | 660 | 405 | 128 | 32 | — | BUTTON | XEM CẢNH BÁO; Chuyển screen Unified Trang4 | 231,235,238 | 38,51,60 |
| NAV_1 | Button | 12 | 444 | 182 | 32 | — | NAV | 01  TỔNG QUAN; Chuyển screen Unified Trang1 | 231,235,238 | 38,51,60 |
| NAV_2 | Button | 210 | 444 | 182 | 32 | — | NAV_ACTIVE | 02  CÔNG THỨC & I/O; Chuyển screen Unified Trang2 | 36,90,119 | 255,255,255 |
| NAV_3 | Button | 408 | 444 | 182 | 32 | — | NAV | 03  BẰNG TAY; Chuyển screen Unified Trang3 | 231,235,238 | 38,51,60 |
| NAV_4 | Button | 606 | 444 | 182 | 32 | — | NAV | 04  THỐNG KÊ & LỖI; Chuyển screen Unified Trang4 | 231,235,238 | 38,51,60 |
| BTN_RecipeSelect | Button | 124 | 128 | 204 | 32 | — | BUTTON | CHỌN CÔNG THỨC; Mở trình quản lý công thức Unified | 231,235,238 | 38,51,60 |
| IN_DelayLoad | IO | 228 | 180 | 68 | 28 | HMI_Edit_DelayLoad | INPUT | ;  | Theo profile | Theo profile |
| IN_DelayLeft | IO | 228 | 216 | 68 | 28 | HMI_Edit_DelayLeft | INPUT | ;  | Theo profile | Theo profile |
| IN_DelayRight | IO | 228 | 252 | 68 | 28 | HMI_Edit_DelayRight | INPUT | ;  | Theo profile | Theo profile |
| IN_CycleTimeout | IO | 228 | 288 | 68 | 28 | HMI_Edit_CycleTimeout | INPUT | ;  | Theo profile | Theo profile |
| BTN_RecipeSave | Button | 24 | 356 | 146 | 32 | — | BUTTON | LƯU CÔNG THỨC; Lưu bản ghi bằng cấu hình Unified | 231,235,238 | 38,51,60 |
| BTN_RecipeApply | Button | 184 | 356 | 146 | 32 | HMI_ReqRecipeApply | BUTTON | NẠP XUỐNG PLC; Press: request1; Release: request0 | 237,243,247 | 36,90,119 |
| LED_DIStart | Circle | 370 | 160 | 14 | 14 | HMI_DI_Start | DI | ;  | Theo profile | Theo profile |
| LED_DIStop | Circle | 370 | 189 | 14 | 14 | HMI_DI_Stop | DI | ;  | Theo profile | Theo profile |
| LED_DIHigh | Circle | 370 | 218 | 14 | 14 | HMI_DI_High | DI | ;  | Theo profile | Theo profile |
| LED_DILow | Circle | 370 | 247 | 14 | 14 | HMI_DI_Low | DI | ;  | Theo profile | Theo profile |
| LED_DIPallet | Circle | 370 | 276 | 14 | 14 | HMI_DI_Pallet | DI | ;  | Theo profile | Theo profile |
| LED_DILoaded | Circle | 370 | 305 | 14 | 14 | HMI_DI_Loaded | DI | ;  | Theo profile | Theo profile |
| LED_DIEStop | Circle | 370 | 334 | 14 | 14 | HMI_DI_EStop | DI | ;  | Theo profile | Theo profile |
| LED_QEntry | Circle | 582 | 160 | 14 | 14 | HMI_Q_Entry | DI | ;  | Theo profile | Theo profile |
| LED_QLoad | Circle | 582 | 189 | 14 | 14 | HMI_Q_Load | DI | ;  | Theo profile | Theo profile |
| LED_QUnload | Circle | 582 | 218 | 14 | 14 | HMI_Q_Unload | DI | ;  | Theo profile | Theo profile |
| LED_QTransferLeft | Circle | 582 | 247 | 14 | 14 | HMI_Q_TransferLeft | DI | ;  | Theo profile | Theo profile |
| LED_QTransferRight | Circle | 582 | 276 | 14 | 14 | HMI_Q_TransferRight | DI | ;  | Theo profile | Theo profile |
| LED_QLeft | Circle | 582 | 305 | 14 | 14 | HMI_Q_Left | DI | ;  | Theo profile | Theo profile |
| LED_QRight | Circle | 582 | 334 | 14 | 14 | HMI_Q_Right | DI | ;  | Theo profile | Theo profile |

### Ghi chú

- **BTN_Login**: Tái sử dụng popup đăng nhập; không ghi cứng ADMIN
- **IO_Comm**: Mới: 0 không hợp lệ, 1 có dữ liệu; cần logic chất lượng/heartbeat
- **IO_Machine**: Mới: 0 dừng,1 chạy,2 lỗi,3 không hợp lệ; không dựa vào nhấn nút
- **IO_Mode**: Có tag; đang gán cố định 1 và từng báo 190004, phải sửa trước nghiệm thu
- **IO_AlarmCount**: Mới: số alarm active, không phải giá trị AlarmWord
- **AV_Priority**: Active alarms; nền sạch không có dòng dữ liệu giả
- **BTN_Alarms**: Chỉ mở trang 4, không acknowledge mọi alarm
- **BTN_RecipeSelect**: Cấu hình bằng đối tượng/system function Unified, không dùng VBS Comfort
- **IN_DelayLoad**: Đề xuất draft PLC; chỉ dùng nếu có logic tham số tương ứng
- **IN_DelayLeft**: Đề xuất draft PLC; chỉ dùng nếu có logic tham số tương ứng
- **IN_DelayRight**: Đề xuất draft PLC; chỉ dùng nếu có logic tham số tương ứng
- **IN_CycleTimeout**: Đề xuất draft PLC; chỉ dùng nếu có logic tham số tương ứng
- **BTN_RecipeSave**: Chỉ lưu khi đã cấu hình recipe thật
- **BTN_RecipeApply**: Đề xuất mới; cần PLC kiểm tra và áp dụng

## Trang 3

| Name | Type | X | Y | W | H | Tag | Profile | Text / hành vi | Nền RGB | Chữ RGB |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| BTN_Login | Button | 610 | 9 | 178 | 32 | — | BUTTON | ĐĂNG NHẬP; Mở đăng nhập Unified đã cấu hình | 231,235,238 | 38,51,60 |
| IO_Comm | SymbolicIO | 54 | 57 | 128 | 24 | HMI_CommState | STATE | ;  | Theo profile | Theo profile |
| IO_Machine | SymbolicIO | 236 | 57 | 132 | 24 | HMI_StateCode | STATE | ;  | Theo profile | Theo profile |
| IO_Mode | SymbolicIO | 440 | 57 | 122 | 24 | HMI_Mode | STATE | ;  | Theo profile | Theo profile |
| IO_AlarmCount | IO | 646 | 57 | 142 | 24 | HMI_ActiveAlarmCount | VALUE | ;  | Theo profile | Theo profile |
| AV_Priority | AlarmView | 92 | 410 | 556 | 22 | — | ALARM | ;  | Theo profile | Theo profile |
| BTN_Alarms | Button | 660 | 405 | 128 | 32 | — | BUTTON | XEM CẢNH BÁO; Chuyển screen Unified Trang4 | 231,235,238 | 38,51,60 |
| NAV_1 | Button | 12 | 444 | 182 | 32 | — | NAV | 01  TỔNG QUAN; Chuyển screen Unified Trang1 | 231,235,238 | 38,51,60 |
| NAV_2 | Button | 210 | 444 | 182 | 32 | — | NAV | 02  CÔNG THỨC & I/O; Chuyển screen Unified Trang2 | 231,235,238 | 38,51,60 |
| NAV_3 | Button | 408 | 444 | 182 | 32 | — | NAV_ACTIVE | 03  BẰNG TAY; Chuyển screen Unified Trang3 | 36,90,119 | 255,255,255 |
| NAV_4 | Button | 606 | 444 | 182 | 32 | — | NAV | 04  THỐNG KÊ & LỖI; Chuyển screen Unified Trang4 | 231,235,238 | 38,51,60 |
| BTN_EntryRun | Button | 26 | 134 | 106 | 32 | HMI_CmdEntryRun | BUTTON | CHẠY; Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| BTN_EntryStop | Button | 150 | 134 | 106 | 32 | HMI_CmdEntryStop | STOP | DỪNG; Press: request1; Release: request0 | 76,89,99 | 255,255,255 |
| BTN_EntryJog | Button | 274 | 134 | 106 | 32 | HMI_CmdEntryJog | BUTTON | JOG (GIỮ); Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| LED_EntryOutput | Circle | 158 | 186 | 14 | 14 | HMI_Q_Entry | DI | ;  | Theo profile | Theo profile |
| IO_EntryState | SymbolicIO | 26 | 208 | 354 | 24 | HMI_EntryState | STATE | ;  | Theo profile | Theo profile |
| BTN_ManualLoad | Button | 420 | 134 | 172 | 32 | HMI_CmdLoad | BUTTON | NẠP; Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| BTN_ManualUnload | Button | 600 | 134 | 172 | 32 | HMI_CmdUnload | BUTTON | XẢ; Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| BTN_ManualTransferLeft | Button | 420 | 178 | 172 | 32 | HMI_CmdTransferLeft | BUTTON | CHUYỂN TRÁI; Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| BTN_ManualTransferRight | Button | 600 | 178 | 172 | 32 | HMI_CmdTransferRight | BUTTON | CHUYỂN PHẢI; Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| BTN_LeftRun | Button | 26 | 290 | 106 | 32 | HMI_CmdLeftRun | BUTTON | CHẠY; Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| BTN_LeftStop | Button | 150 | 290 | 106 | 32 | HMI_CmdLeftStop | STOP | DỪNG; Press: request1; Release: request0 | 76,89,99 | 255,255,255 |
| BTN_LeftJog | Button | 274 | 290 | 106 | 32 | HMI_CmdLeftJog | BUTTON | JOG (GIỮ); Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| LED_LeftOutput | Circle | 158 | 342 | 14 | 14 | HMI_Q_Left | DI | ;  | Theo profile | Theo profile |
| IO_LeftState | SymbolicIO | 26 | 364 | 354 | 24 | HMI_LeftState | STATE | ;  | Theo profile | Theo profile |
| BTN_RightRun | Button | 420 | 290 | 106 | 32 | HMI_CmdRightRun | BUTTON | CHẠY; Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| BTN_RightStop | Button | 544 | 290 | 106 | 32 | HMI_CmdRightStop | STOP | DỪNG; Press: request1; Release: request0 | 76,89,99 | 255,255,255 |
| BTN_RightJog | Button | 668 | 290 | 106 | 32 | HMI_CmdRightJog | BUTTON | JOG (GIỮ); Press: request1; Release: request0 | 231,235,238 | 38,51,60 |
| LED_RightOutput | Circle | 552 | 342 | 14 | 14 | HMI_Q_Right | DI | ;  | Theo profile | Theo profile |
| IO_RightState | SymbolicIO | 420 | 364 | 354 | 24 | HMI_RightState | STATE | ;  | Theo profile | Theo profile |

### Ghi chú

- **BTN_Login**: Tái sử dụng popup đăng nhập; không ghi cứng ADMIN
- **IO_Comm**: Mới: 0 không hợp lệ, 1 có dữ liệu; cần logic chất lượng/heartbeat
- **IO_Machine**: Mới: 0 dừng,1 chạy,2 lỗi,3 không hợp lệ; không dựa vào nhấn nút
- **IO_Mode**: Có tag; đang gán cố định 1 và từng báo 190004, phải sửa trước nghiệm thu
- **IO_AlarmCount**: Mới: số alarm active, không phải giá trị AlarmWord
- **AV_Priority**: Active alarms; nền sạch không có dòng dữ liệu giả
- **BTN_Alarms**: Chỉ mở trang 4, không acknowledge mọi alarm
- **BTN_EntryRun**: Mới: PLC xét Manual và liên động, không ghi Q trực tiếp
- **BTN_EntryStop**: Mới: PLC xét Manual và liên động, không ghi Q trực tiếp
- **BTN_EntryJog**: Mới: PLC xét Manual và liên động, không ghi Q trực tiếp
- **LED_EntryOutput**: Chỉ báo đầu ra, không gọi là phản hồi motor
- **IO_EntryState**: Mới: trạng thái do PLC tổng hợp
- **BTN_ManualLoad**: Đề xuất mới: PLC xử lý lệnh; không ghi trực tiếp Q
- **BTN_ManualUnload**: Đề xuất mới: PLC xử lý lệnh; không ghi trực tiếp Q
- **BTN_ManualTransferLeft**: Đề xuất mới: PLC xử lý lệnh; không ghi trực tiếp Q
- **BTN_ManualTransferRight**: Đề xuất mới: PLC xử lý lệnh; không ghi trực tiếp Q
- **BTN_LeftRun**: Mới: PLC xét Manual và liên động, không ghi Q trực tiếp
- **BTN_LeftStop**: Mới: PLC xét Manual và liên động, không ghi Q trực tiếp
- **BTN_LeftJog**: Mới: PLC xét Manual và liên động, không ghi Q trực tiếp
- **LED_LeftOutput**: Chỉ báo đầu ra, không gọi là phản hồi motor
- **IO_LeftState**: Mới: trạng thái do PLC tổng hợp
- **BTN_RightRun**: Mới: PLC xét Manual và liên động, không ghi Q trực tiếp
- **BTN_RightStop**: Mới: PLC xét Manual và liên động, không ghi Q trực tiếp
- **BTN_RightJog**: Mới: PLC xét Manual và liên động, không ghi Q trực tiếp
- **LED_RightOutput**: Chỉ báo đầu ra, không gọi là phản hồi motor
- **IO_RightState**: Mới: trạng thái do PLC tổng hợp

## Trang 4

| Name | Type | X | Y | W | H | Tag | Profile | Text / hành vi | Nền RGB | Chữ RGB |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| BTN_Login | Button | 610 | 9 | 178 | 32 | — | BUTTON | ĐĂNG NHẬP; Mở đăng nhập Unified đã cấu hình | 231,235,238 | 38,51,60 |
| IO_Comm | SymbolicIO | 54 | 57 | 128 | 24 | HMI_CommState | STATE | ;  | Theo profile | Theo profile |
| IO_Machine | SymbolicIO | 236 | 57 | 132 | 24 | HMI_StateCode | STATE | ;  | Theo profile | Theo profile |
| IO_Mode | SymbolicIO | 440 | 57 | 122 | 24 | HMI_Mode | STATE | ;  | Theo profile | Theo profile |
| IO_AlarmCount | IO | 646 | 57 | 142 | 24 | HMI_ActiveAlarmCount | VALUE | ;  | Theo profile | Theo profile |
| AV_Priority | AlarmView | 92 | 410 | 556 | 22 | — | ALARM | ;  | Theo profile | Theo profile |
| BTN_Alarms | Button | 660 | 405 | 128 | 32 | — | BUTTON | XEM CẢNH BÁO; Chuyển screen Unified Trang4 | 231,235,238 | 38,51,60 |
| NAV_1 | Button | 12 | 444 | 182 | 32 | — | NAV | 01  TỔNG QUAN; Chuyển screen Unified Trang1 | 231,235,238 | 38,51,60 |
| NAV_2 | Button | 210 | 444 | 182 | 32 | — | NAV | 02  CÔNG THỨC & I/O; Chuyển screen Unified Trang2 | 231,235,238 | 38,51,60 |
| NAV_3 | Button | 408 | 444 | 182 | 32 | — | NAV | 03  BẰNG TAY; Chuyển screen Unified Trang3 | 231,235,238 | 38,51,60 |
| NAV_4 | Button | 606 | 444 | 182 | 32 | — | NAV_ACTIVE | 04  THỐNG KÊ & LỖI; Chuyển screen Unified Trang4 | 36,90,119 | 255,255,255 |
| IO_CountHigh | IO | 124 | 155 | 66 | 28 | HMI_Count_High | VALUE | ;  | Theo profile | Theo profile |
| IN_TargetHigh | IO | 206 | 155 | 66 | 28 | HMI_TargetDraft_High | INPUT | ;  | Theo profile | Theo profile |
| IO_CountLow | IO | 124 | 198 | 66 | 28 | HMI_Count_Low | VALUE | ;  | Theo profile | Theo profile |
| IN_TargetLow | IO | 206 | 198 | 66 | 28 | HMI_TargetDraft_Low | INPUT | ;  | Theo profile | Theo profile |
| BAR_ActualHigh | Bar | 298 | 156 | 216 | 10 | HMI_Count_High | BAR_ACT | ;  | Theo profile | Theo profile |
| BAR_TargetHigh | Bar | 298 | 170 | 216 | 10 | HMI_Target_High | BAR_TGT | ;  | Theo profile | Theo profile |
| BAR_ActualLow | Bar | 298 | 199 | 216 | 10 | HMI_Count_Low | BAR_ACT | ;  | Theo profile | Theo profile |
| BAR_TargetLow | Bar | 298 | 213 | 216 | 10 | HMI_Target_Low | BAR_TGT | ;  | Theo profile | Theo profile |
| IO_Total | IO | 542 | 149 | 104 | 28 | HMI_Count_Total | VALUE | ;  | Theo profile | Theo profile |
| IO_TotalTarget | IO | 660 | 149 | 112 | 28 | HMI_Target_Total | VALUE | ;  | Theo profile | Theo profile |
| BTN_ApplyTargets | Button | 542 | 190 | 112 | 32 | HMI_ReqTargetApply | BUTTON | ÁP DỤNG; Press: request1; Release: request0 | 237,243,247 | 36,90,119 |
| BTN_ResetCount | Button | 666 | 190 | 108 | 32 | HMI_ResetCount | BUTTON | XÓA BỘ ĐẾM; Mở popup xác nhận Unified; Confirm gửi request | 231,235,238 | 38,51,60 |
| IO_TargetApplyResult | SymbolicIO | 542 | 228 | 232 | 18 | HMI_TargetApplyState | STATE | ;  | Theo profile | Theo profile |
| AV_Main | AlarmView | 24 | 298 | 604 | 88 | — | ALARM | ;  | Theo profile | Theo profile |
| BTN_Ack | Button | 642 | 298 | 132 | 32 | — | BUTTON | XÁC NHẬN (ACK); ACK alarm được chọn trong alarm control Unified | 231,235,238 | 38,51,60 |
| BTN_Filter | Button | 642 | 342 | 132 | 32 | — | BUTTON | BỘ LỌC / LỊCH SỬ; Mở bộ lọc/history Unified đã cấu hình | 231,235,238 | 38,51,60 |

### Ghi chú

- **BTN_Login**: Tái sử dụng popup đăng nhập; không ghi cứng ADMIN
- **IO_Comm**: Mới: 0 không hợp lệ, 1 có dữ liệu; cần logic chất lượng/heartbeat
- **IO_Machine**: Mới: 0 dừng,1 chạy,2 lỗi,3 không hợp lệ; không dựa vào nhấn nút
- **IO_Mode**: Có tag; đang gán cố định 1 và từng báo 190004, phải sửa trước nghiệm thu
- **IO_AlarmCount**: Mới: số alarm active, không phải giá trị AlarmWord
- **AV_Priority**: Active alarms; nền sạch không có dòng dữ liệu giả
- **BTN_Alarms**: Chỉ mở trang 4, không acknowledge mọi alarm
- **IN_TargetHigh**: Draft PLC, chỉ đổi active sau khi áp dụng
- **IN_TargetLow**: Draft PLC, chỉ đổi active sau khi áp dụng
- **BAR_ActualHigh**: Thang chung0..250, đổi cả cặp khi cần
- **BAR_ActualLow**: Thang chung0..250, đổi cả cặp khi cần
- **BTN_ApplyTargets**: Mới: PLC kiểm tra rồi áp dụng target
- **BTN_ResetCount**: Chỉ khi dừng và có quyền
- **AV_Main**: Alarm control Unified thật; lưu dài hạn cần cấu hình logging
- **BTN_Ack**: Không reset PLC hoặc xóa lịch sử
