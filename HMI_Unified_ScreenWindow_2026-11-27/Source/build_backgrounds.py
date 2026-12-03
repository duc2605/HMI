"""Generate new, clean WinCC backgrounds from project-native drawing primitives.

No existing PNG or native TIA project file is modified. Run on Windows with
Pillow, or set HMI_FONT_REGULAR and HMI_FONT_BOLD to Unicode TrueType fonts.
"""
from pathlib import Path
import csv
import json
import os
import sys
import zipfile
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
S = 3
C = dict(bg='#DDE0E2', panel='#EEF0F1', header='#C8CFD4', line='#9AA3AA',
         ink='#26333C', muted='#596670', normal='#52616B', off='#CBD0D4',
         blue='#245A77', white='#FFFFFF', guide='#175A9A')
FONT = os.environ.get('HMI_FONT_REGULAR', 'C:/Windows/Fonts/arial.ttf')
BOLD = os.environ.get('HMI_FONT_BOLD', 'C:/Windows/Fonts/arialbd.ttf')
ROWS = []
PAGES = []


class Canvas:
    def __init__(self, height):
        self.height = height
        self.im = Image.new('RGB', (800*S, height*S), C['bg'])
        self.d = ImageDraw.Draw(self.im)

    def rect(self, x, y, w, h, fill, outline=None, width=1):
        self.d.rectangle((round(x*S), round(y*S), round((x+w)*S), round((y+h)*S)),
                         fill=fill, outline=outline, width=round(width*S))

    def line(self, points, fill=None, width=1):
        self.d.line([(round(x*S), round(y*S)) for x, y in points],
                    fill=fill or C['line'], width=round(width*S))

    def circle(self, x, y, r, fill, outline=None):
        self.d.ellipse(((x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S),
                       fill=fill, outline=outline, width=S)

    def text(self, x, y, text, size=11, bold=False, color=None, anchor='lt'):
        font = ImageFont.truetype(BOLD if bold else FONT, round(size*S))
        self.d.text((round(x*S), round(y*S)), text, font=font,
                    fill=color or C['ink'], anchor=anchor)

    def small_image(self):
        return self.im.resize((800, self.height), Image.Resampling.LANCZOS)


def panel(c, x, y, w, h, title):
    c.rect(x, y, w, h, C['panel'], C['line'])
    c.rect(x, y, w, 26, C['header'])
    c.rect(x, y, 3, 26, C['normal'])
    c.line([(x, y+26), (x+w, y+26)])
    c.text(x+10, y+6, title, 11, True)


def obj(page, name, typ, x, y, w, h, tag='', status='Giữ lại', note=''):
    row = dict(ID='', Screen=page, Object=name, Type=typ, Left=x, Top=y,
               Width=w, Height=h, CenterX='', CenterY='', Radius='',
               HMI_Tag=tag, Action=status, Note=note)
    ROWS.append(row)


def led(page, name, cx, cy, tag, note=''):
    ROWS.append(dict(ID='', Screen=page, Object=name, Type='Circle', Left='',
                     Top='', Width='', Height='', CenterX=cx, CenterY=cy,
                     Radius=7, HMI_Tag=tag, Action='Giữ lại', Note=note))


def conveyor(c, x, y, w, left=False):
    # Functional representation: no decorative rollers or extra status-like dots.
    c.rect(x, y, w, 22, C['header'], C['normal'])
    for xx in [x+w*.3, x+w*.7]:
        if left:
            c.line([(xx+9, y+11), (xx-9, y+11)], C['ink'], 2)
            c.line([(xx-3, y+5), (xx-9, y+11), (xx-3, y+17)], C['ink'], 2)
        else:
            c.line([(xx-9, y+11), (xx+9, y+11)], C['ink'], 2)
            c.line([(xx+3, y+5), (xx+9, y+11), (xx+3, y+17)], C['ink'], 2)


def save_page(page, title, canvas):
    subset = [r for r in ROWS if r['Screen'] == page]
    for i, row in enumerate(subset, 1):
        row['ID'] = f'{i:02d}'
    file = f'{page}_800x{canvas.height}.png'
    canvas.small_image().save(ROOT/'Backgrounds'/file)
    guide = Canvas(canvas.height)
    guide.im = canvas.im.copy()
    guide.d = ImageDraw.Draw(guide.im)
    for row in subset:
        if row['Type'] == 'Circle':
            x, y = row['CenterX'], row['CenterY']
            guide.circle(x, y, row['Radius']+1, C['white'], C['guide'])
            guide.text(x, y+1, row['ID'], 7, True, C['guide'], anchor='mm')
        else:
            x, y, w, h = (row[k] for k in ('Left', 'Top', 'Width', 'Height'))
            guide.rect(x, y, w, h, None, C['guide'])
            # A number-only marker avoids drawing fictitious production values.
            marker_w = 22
            guide.rect(x+1, y+1, min(w-2, marker_w), min(h-2, 15), C['guide'])
            guide.text(x+min(w-2, marker_w)/2+1, y+8.5, row['ID'],
                       9, True, C['white'], anchor='mm')
    guide.small_image().save(ROOT/'Guides'/file.replace('.png', '_GUIDE.png'))
    PAGES.append(dict(Screen=page, Title=title, Width=800, Height=canvas.height,
                      Background='Backgrounds/'+file, Objects=len(subset)))


def main_shell():
    p = 'S00_Main'
    c = Canvas(480)
    c.rect(0, 0, 800, 49, C['header'])
    c.text(12, 8, 'NHÓM 2 / HMI', 10, True, C['muted'])
    c.text(12, 26, 'TRẠM PHÂN LOẠI THÙNG CAO / THẤP', 15, True)
    c.rect(0, 49, 800, 39, '#E8EBED')
    c.line([(0, 88), (800, 88)])
    for label, x in [('PLC', 12), ('Máy', 198), ('Chế độ', 384), ('Cảnh báo', 580)]:
        c.text(x, 63, label, 11, True)
    c.rect(12, 404, 776, 32, '#E8EBED', C['line'])
    c.text(22, 415, 'ƯU TIÊN', 10, True)
    c.rect(0, 440, 800, 40, C['header'])
    obj(p, 'TXT_CurrentUser', 'Giữ loại đang dùng', 400, 9, 198, 32,
        '@UserName', note='Chép từ trang hiện có; giữ script đọc người dùng.')
    obj(p, 'BTN_Login', 'Button', 610, 9, 86, 32, note='ShowLoginDialog hiện có.')
    obj(p, 'BTN_Logout', 'Button', 702, 9, 86, 32, note='LogOff hiện có.')
    for name, x, w, tag in [('IO_Comm', 54, 128, 'giữ script chất lượng tag'),
                             ('IO_Machine', 236, 132, 'giữ script trạng thái máy'),
                             ('IO_Mode', 440, 122, 'HMI_Mode'),
                             ('TXT_AlarmSummary', 646, 142, 'HMI_AlarmWord')]:
        obj(p, name, 'Giữ loại đang dùng', x, 57, w, 24, tag)
    obj(p, 'Main_Container', 'Screen window', 0, 88, 800, 312,
        status='Thêm mới', note='Screen = S06_About. Screen window path = ~/Main_Container.')
    obj(p, 'PriorityStatus', 'Giữ loại đang dùng', 92, 409, 556, 22,
        'HMI_AlarmWord', note='Chép dòng ưu tiên và script/text list hiện có.')
    obj(p, 'BTN_Alarms', 'Button', 660, 405, 128, 32,
        note='SetTagValue HMI_Page=4; cuối cùng ChangeScreen S04_Alarms, ~/Main_Container.')
    for i, (name, label) in enumerate([
            ('S01_Overview', 'TỔNG QUAN'), ('S02_Control', 'ĐIỀU KHIỂN'),
            ('S03_Trends', 'ĐỒ THỊ'), ('S04_Alarms', 'CẢNH BÁO'),
            ('S05_Settings', 'CÀI ĐẶT'), ('S06_About', 'GIỚI THIỆU')], 1):
        obj(p, f'NAV_{i}', 'Button', 12+(i-1)*130, 444, 122, 32,
            'HMI_Page', 'Chép/sửa nút cũ' if i <= 4 else 'Thêm mới',
            f'Chữ: {label}. SetTagValue HMI_Page={i}; ChangeScreen {name}, ~/Main_Container đứng cuối.')
    save_page(p, 'Khung cố định', c)


def overview():
    p = 'S01_Overview'
    c = Canvas(312)
    panel(c, 12, 8, 520, 210, 'DÒNG PHÂN LOẠI / THÙNG CAO - THÙNG THẤP')
    # Match the operator's Factory I/O view: inlet below, feeding upwards.
    # Outgoing conveyors retain their physical left/right and low/high mapping.
    for name, x, branch in [('Left', 36, 'trái'), ('Right', 330, 'phải')]:
        obj(p, 'TXT_Branch'+name+'Product', 'Text box', x, 40, 174, 18,
            'HMI_LowRoute_Active; HMI_HighRoute_Active', 'Thêm mới',
            f'Nhãn loại thùng nhận ở nhánh {branch}, đọc cấu hình ĐANG DÙNG. Không dùng bản nháp. Có thể nhận thấp, cao, cả hai hoặc không nhận.')
    conveyor(c, 36, 62, 174, left=True)
    conveyor(c, 330, 62, 174)
    c.line([(210, 73), (224, 73)], C['normal'], 2)
    c.line([(316, 73), (330, 73)], C['normal'], 2)
    c.rect(224, 54, 92, 38, '#CBD2D7', C['normal'])
    c.text(270, 67, 'NẠP / CHUYỂN', 10, True, anchor='mt')
    c.rect(244, 92, 52, 68, '#C3C9CD', C['normal'])
    c.text(122, 91, 'TRÁI', 9, color=C['muted'], anchor='mt')
    c.text(418, 91, 'PHẢI', 9, color=C['muted'], anchor='mt')
    c.line([(270, 146), (270, 108)], C['ink'], 2)
    c.line([(263, 116), (270, 108), (277, 116)], C['ink'], 2)
    c.text(270, 166, 'ĐẦU VÀO', 10, True, anchor='mt')
    c.line([(24, 181), (520, 181)])
    for name, x, tag, label, note in [
            ('LED_High', 38, 'HMI_DI_High', 'CB cao', 'Giữ quy ước màu của cảm biến.'),
            ('LED_Low', 135, 'HMI_DI_Low', 'CB thấp', 'Giữ quy ước màu của cảm biến.'),
            ('LED_Entry', 235, 'HMI_Q_Entry', 'Đầu vào', 'Lệnh băng tải đầu vào, không phải cảm biến nạp.'),
            ('LED_Left', 340, 'HMI_DI_LeftEntry', '', 'Giữ tín hiệu cảm biến nhánh TRÁI; loại thùng hiển thị theo công thức đang dùng.'),
            ('LED_Right', 443, 'HMI_DI_RightEntry', '', 'Giữ tín hiệu cảm biến nhánh PHẢI; loại thùng hiển thị theo công thức đang dùng.')]:
        if label:
            c.text(x+14, 189, label, 10)
        led(p, name, x, 195, tag, note)
    for name, x, w in [('Left', 354, 76), ('Right', 457, 63)]:
        obj(p, 'TXT_LED'+name+'Product', 'Text box', x, 187, w, 18,
            'HMI_LowRoute_Active; HMI_HighRoute_Active', 'Thêm mới',
            'Tên loại thùng theo hướng ra đang dùng; cùng quy tắc với nhãn nhánh trên sơ đồ.')
    panel(c, 12, 226, 520, 84, 'VẬN HÀNH / ĐIỀU KIỆN CHO PHÉP')
    obj(p, 'BTN_Start', 'Button', 26, 263, 90, 32, 'HMI_Start', note='Giữ Press=1 / Release=0 và điều kiện cho phép đang có.')
    obj(p, 'BTN_Stop', 'Button', 124, 263, 90, 32, 'HMI_Stop', note='Giữ sự kiện dừng hiện có.')
    obj(p, 'BTN_ResetSystem', 'Button', 222, 263, 90, 32,
        status='Thêm mới', note='Chữ RESET. Chưa có xác nhận logic reset toàn hệ thống; không gán nhầm chỉ Cmd_ResetCount.')
    obj(p, 'IO_Permissive', 'Giữ loại đang dùng', 320, 265, 198, 28,
        note='Giữ script/text list. Cho phép xuống dòng nếu nội dung dài.')
    panel(c, 544, 8, 244, 302, 'SẢN LƯỢNG / MỤC TIÊU')
    c.text(650, 46, 'THỰC TẾ', 10, True, anchor='mt')
    c.text(743, 46, 'MỤC TIÊU', 10, True, anchor='mt')
    for i, (label, key) in enumerate([('Thùng cao', 'High'), ('Thùng thấp', 'Low'), ('Tổng', 'Total')]):
        y = 71+i*45
        c.text(553, y+9, label, 10, i == 2)
        obj(p, 'IO_Count'+key, 'Giữ loại đang dùng', 620, y, 68, 28,
            'giữ script tính tổng hiện có' if key == 'Total' else 'HMI_Count_'+key,
            note='Khi đảo hướng phải đếm theo LOẠI THÙNG. Không tiếp tục mặc định Count_Right luôn là thùng cao / Count_Left luôn là thùng thấp.')
        obj(p, 'IO_Target'+key, 'Giữ loại đang dùng', 706, y, 68, 28,
            'giữ script tính tổng mục tiêu hiện có' if key == 'Total' else 'HMI_Target_'+key)
    c.text(556, 228, 'Hoàn thành kế hoạch', 11)
    obj(p, 'Completion', 'Giữ loại đang dùng', 556, 249, 218, 20,
        note='Giữ script tính tỷ lệ; mục tiêu 0 phải có thông báo phù hợp.')
    obj(p, 'BAR_Completion', 'Bar', 556, 272, 218, 8,
        status='Bổ sung', note='Thanh tỷ lệ so với mục tiêu: 0..100%. Dùng lại phép tính tỷ lệ, mục tiêu 0 xử lý riêng; màu bình thường trung tính.')
    c.text(556, 282, 'Số lượng: thùng', 10, color=C['muted'])
    save_page(p, 'Tổng quan', c)


def control():
    p = 'S02_Control'
    c = Canvas(312)
    # Consistent touch areas and physical direction labels for manual operation.
    c.rect(12, 8, 776, 44, C['panel'], C['line'])
    c.text(24, 24, 'CHẾ ĐỘ ĐIỀU KHIỂN', 11, True)
    obj(p, 'BTN_ModeAuto', 'Button', 210, 10, 120, 40, 'HMI_ReqManualMode',
        'Giữ nếu đã tạo / bổ sung nếu thiếu', 'Chữ TỰ ĐỘNG; Click SetTagValue=0; chỉ đổi khi đủ điều kiện PLC.')
    obj(p, 'BTN_ModeManual', 'Button', 342, 10, 120, 40, 'HMI_ReqManualMode',
        'Giữ nếu đã tạo / bổ sung nếu thiếu', 'Chữ BẰNG TAY; Click SetTagValue=1; chỉ đổi khi đủ điều kiện PLC.')
    obj(p, 'TXT_ManualPermit', 'Text box', 480, 18, 292, 24,
        status='Bổ sung', note='Thông báo ngắn đủ điều kiện / đang tự động / bị khóa. Không dùng màu làm thông tin duy nhất.')
    for key, x, y, title, tag in [
            ('Entry', 12, 56, 'BĂNG TẢI ĐẦU VÀO', 'HMI_Q_Entry'),
            ('Left', 12, 188, 'BĂNG TẢI NHÁNH TRÁI', 'HMI_Q_Left'),
            ('Right', 406, 188, 'BĂNG TẢI NHÁNH PHẢI', 'HMI_Q_Right')]:
        c.rect(x, y, 382, 122, C['panel'], C['line'])
        c.rect(x, y, 382, 22, C['header'])
        c.text(x+10, y+5, title, 11, True)
        for action, dx, label in [('Run', 14, 'CHẠY'), ('Stop', 138, 'DỪNG'), ('Jog', 262, 'JOG (GIỮ)')]:
            obj(p, f'BTN_{key}{action}', 'Button', x+dx, y+28, 106, 40,
                f'HMI_Cmd{key}{action}', 'Giữ nếu đã tạo / bổ sung nếu thiếu',
                f'Chữ {label}; giữ logic PLC và sự kiện đã kiểm thử, không ghi Q trực tiếp.')
        c.text(x+14, y+91, 'Lệnh đầu ra PLC', 11)
        led(p, 'LED_'+key+'Output', x+168, y+96, tag, 'Chỉ báo lệnh đầu ra, không phải phản hồi motor.')
        obj(p, 'IO_'+key+'State', 'Giữ loại đang dùng', x+196, y+84, 172, 24,
            note='Giữ đối tượng trạng thái nếu đã có; không đặt chữ chạy/dừng cố định.')
    c.rect(406, 56, 382, 122, C['panel'], C['line'])
    c.rect(406, 56, 382, 22, C['header'])
    c.text(416, 61, 'CỤM NẠP / XẢ / CHUYỂN HƯỚNG', 11, True)
    for key, label, x, y in [('Load', 'NẠP (GIỮ)', 420, 82), ('Unload', 'XẢ (GIỮ)', 600, 82),
                              ('TransferLeft', 'CHUYỂN TRÁI (GIỮ)', 420, 130),
                              ('TransferRight', 'CHUYỂN PHẢI (GIỮ)', 600, 130)]:
        obj(p, 'BTN_Manual'+key, 'Button', x, y, 172, 40, 'HMI_Cmd'+key,
            'Giữ nếu đã tạo / bổ sung nếu thiếu', f'Chữ {label}; chỉ cho phép khi Manual và đủ liên động.')
    save_page(p, 'Điều khiển tay', c)


def trends():
    p = 'S03_Trends'
    c = Canvas(312)
    panel(c, 12, 8, 776, 238, 'ĐỒ THỊ SẢN LƯỢNG THEO THỜI GIAN')
    obj(p, 'Trend_Production', 'Trend control', 24, 44, 752, 194,
        'HMI_Count_High; HMI_Count_Low', 'Thêm mới',
        'Dùng Trend control thật. Thu thập/logging là phần cần cấu hình thêm; nền không có đường dữ liệu giả.')
    for name, label, x, tag in [('High', 'Thùng cao', 24, 'HMI_Count_High'),
                                 ('Low', 'Thùng thấp', 280, 'HMI_Count_Low'),
                                 ('Total', 'Tổng', 536, 'giữ script cộng bộ đếm')]:
        c.text(x, 263, label, 11, True)
        obj(p, 'IO_Trends'+name, 'Giữ loại đang dùng', x, 282, 240, 24,
            tag, 'Chép đối tượng thống kê đang có')
    save_page(p, 'Đồ thị', c)


def alarms():
    p = 'S04_Alarms'
    c = Canvas(312)
    panel(c, 12, 8, 776, 248, 'DANH SÁCH CẢNH BÁO')
    obj(p, 'AV_Main', 'Alarm control', 24, 44, 752, 200,
        'HMI_AlarmWord: bit 0, bit 1', 'Giữ nếu đã có / cấu hình nếu thiếu',
        'Chữ dễ đọc, cột Thời gian/Nội dung/Trạng thái; chọn nguyên dòng. Không chỉ dựa vào màu. Dùng bộ lọc/chế độ xem của control.')
    obj(p, 'BTN_ActiveAlarms', 'Button', 24, 266, 160, 40,
        status='Bổ sung nếu chưa có', note='Chữ ĐANG TÁC ĐỘNG; liên kết bộ lọc hiện có của Alarm control.')
    obj(p, 'BTN_AlarmHistory', 'Button', 200, 266, 160, 40,
        status='Bổ sung nếu chưa có', note='Chữ LỊCH SỬ; chỉ hoạt động khi đã cấu hình nguồn lịch sử.')
    c.text(380, 278, 'Chọn dòng trước khi xác nhận.', 10, color=C['muted'])
    obj(p, 'BTN_Ack', 'Button', 584, 266, 192, 40, status='Giữ nếu đã có',
        note='ACK cảnh báo được chọn nếu loại cảnh báo yêu cầu; không xóa điều kiện PLC.')
    save_page(p, 'Cảnh báo', c)


def settings():
    p = 'S05_Settings'
    c = Canvas(312)
    panel(c, 12, 8, 330, 302, 'CÔNG THỨC / THỜI GIAN VÀ HƯỚNG RA')
    obj(p, 'BTN_RecipeSelect', 'Button', 20, 40, 100, 32,
        note='Giữ OpenScreenInPopup, POP_RecipeTiming và tên popup hiện có.')
    obj(p, 'TXT_RecipeActive', 'Text box', 124, 40, 204, 32,
        note='Bổ sung đọc HƯỚNG RA đang dùng cùng bốn thời gian. Không hiển thị bản nháp như giá trị đã áp dụng.')
    for i, (key, label) in enumerate([
            ('DelayLoad', 'Trễ nạp thùng'), ('DelayLeft', 'Giữ chuyển nhánh thấp'),
            ('DelayRight', 'Giữ chuyển nhánh cao'), ('CycleTimeout', 'Timeout chu trình')]):
        y = 80+i*30
        label = {'DelayLeft':'Giữ chuyển nhánh trái','DelayRight':'Giữ chuyển nhánh phải'}.get(key,label)
        c.text(24, y+6, label, 11)
        c.text(304, y+6, 's', 10, color=C['muted'])
        obj(p, 'IN_'+key, 'IO field', 228, y, 68, 24, 'HMI_Edit_'+key,
            note='Giữ Input/output, {F1}, giới hạn và liên kết tag hiện tại.')
    c.text(24, 197, 'INPUT / LOẠI THÙNG', 9, True, C['muted'])
    c.text(204, 197, 'OUTPUT / NHÁNH RA', 9, True, C['muted'])
    for key, label, y in [('Low','Thùng thấp',210),('High','Thùng cao',238)]:
        c.text(24, y+6, label, 11)
        obj(p, 'IN_'+key+'Route', 'Symbolic IO field', 204, y, 124, 24,
            'HMI_Edit_'+key+'Route', 'Đề xuất mới - cần bổ sung PLC',
            'Miscellaneous Mode Input/output; TL_Route: 1=NHÁNH TRÁI, 2=NHÁNH PHẢI. Chọn độc lập cho từng loại thùng. Thêm vào Parameter set đang dùng.')
    obj(p, 'BTN_Targets', 'Button', 620, 280, 154, 24, status='Thêm sau nếu cần',
        note='Mở nhóm/popup mục tiêu, tái sử dụng các ô mục tiêu của S04 cũ; không thêm vào nền.')
    obj(p, 'TXT_RecipeApplyState', 'Text box', 24, 268, 146, 32,
        note='Mở rộng so sánh bốn thời gian VÀ hai hướng ra với giá trị đang dùng.')
    obj(p, 'BTN_RecipeApply', 'Button', 184, 268, 146, 32, 'HMI_ReqRecipeApply',
        note='Giữ Click SetTagValue=1; PLC cần kiểm tra, áp dụng đồng thời 4 thời gian+2 hướng ra khi đã dừng và không còn xử lý kiện.')
    panel(c, 354, 8, 434, 302, 'GIÁM SÁT TÍN HIỆU PLC / I/O')
    c.text(370, 45, 'ĐẦU VÀO (DI)', 11, True)
    c.text(582, 45, 'ĐẦU RA (DQ)', 11, True)
    di = [('Start', 'Nút khởi động'), ('Stop', 'Nút dừng'), ('High', 'Cảm biến cao'),
          ('Low', 'Cảm biến thấp'), ('Pallet', 'Có pallet'), ('Loaded', 'Đã nạp'),
          ('EStop', 'Mạch dừng khẩn')]
    dq = [('Entry', 'Băng tải đầu vào'), ('Load', 'Nạp'), ('Unload', 'Xả'),
          ('TransferLeft', 'Chuyển nhánh trái'), ('TransferRight', 'Chuyển nhánh phải'),
          ('Left', 'Băng tải nhánh trái'), ('Right', 'Băng tải nhánh phải')]
    for x, group, prefix in [(370, di, 'DI'), (582, dq, 'Q')]:
        for i, (key, label) in enumerate(group):
            yy = 72+i*29
            c.text(x+22, yy+1, label, 10)
            led(p, 'LED_'+prefix+key, x+7, yy+7, 'HMI_'+prefix+'_'+key)
    c.text(370, 291, '0 / 1: giá trị bit PLC.', 9, color=C['muted'])
    save_page(p, 'Cài đặt và I/O', c)


def about():
    p = 'S06_About'
    c = Canvas(312)
    panel(c, 12, 8, 250, 160, 'GIỚI THIỆU ĐỀ TÀI')
    c.text(26, 48, 'NHÓM 2', 23, True)
    for yy, text in [(88, 'HỆ THỐNG BĂNG TẢI'), (110, 'PHÂN LOẠI THÙNG'), (132, 'CAO / THẤP')]:
        c.text(26, yy, text, 13, True)
    panel(c, 12, 176, 250, 134, 'THIẾT BỊ / PHẦN MỀM')
    devices = [
        'PLC: S7-1200 CPU 1211C DC/DC/DC',
        'HMI: MTP700 Unified Comfort',
        'TIA Portal V20 / WinCC Unified',
        'PLCSIM V20 / Factory I/O 2.5.10',
        'WinCC Unified PC Runtime V20',
    ]
    for i, text in enumerate(devices):
        font = ImageFont.truetype(FONT, 10*S)
        assert c.d.textlength(text, font=font) <= 222*S, text
        c.text(26, 210+i*20, text, 10)
    panel(c, 274, 8, 514, 302, 'THÀNH VIÊN NHÓM')
    for x, title in [(294, 'Họ và tên'), (460, 'MSSV'), (570, 'Phần phụ trách')]:
        c.text(x, 54, title, 11, True)
    for y in [72, 112, 152, 192, 232]:
        c.line([(286, y), (776, y)])
    for i in range(4):
        for key, x, w in [('Name', 294, 154), ('StudentID', 460, 96), ('Role', 570, 194)]:
            obj(p, f'TXT_Member{i+1}_{key}', 'Text box', x, 80+i*40, w, 24,
                status='Điền sau', note='Để trống; người dùng tự nhập. Có thể thêm/bớt hàng theo số thành viên.')
    obj(p, 'BTN_EnterOverview', 'Button', 612, 266, 160, 32,
        status='Thêm mới', note='Chữ VÀO TỔNG QUAN. SetTagValue HMI_Page=1; ChangeScreen S01_Overview, ~/Main_Container đứng cuối.')
    save_page(p, 'Thành viên và thiết bị - mở đầu tiên', c)


def contact_sheet():
    margin, col_w, caption = 20, 800, 36
    heights = [480, 312, 312, 312]
    out = Image.new('RGB', (2*col_w+3*margin, sum(heights)+4*caption+5*margin), '#F6F7F8')
    d = ImageDraw.Draw(out)
    font = ImageFont.truetype(BOLD, 17)
    yy = margin
    for row in range(4):
        for col in range(2):
            index = row*2+col
            if index >= len(PAGES):
                continue
            page = PAGES[index]
            xx = margin+col*(col_w+margin)
            d.text((xx, yy+4), page['Screen']+' - '+page['Title'], font=font, fill=C['ink'])
            out.paste(Image.open(ROOT/page['Background']), (xx, yy+caption))
        yy += heights[row]+caption+margin
    out.save(ROOT/'Tong_hop_7_nen.png')


def main():
    for directory in ['Backgrounds', 'Guides', 'Docs']:
        (ROOT/directory).mkdir(parents=True, exist_ok=True)
    for fn in [main_shell, overview, control, trends, alarms, settings, about]:
        fn()
    columns = ['ID', 'Screen', 'Object', 'Type', 'Left', 'Top', 'Width', 'Height',
               'CenterX', 'CenterY', 'Radius', 'HMI_Tag', 'Action', 'Note']
    with (ROOT/'Docs/Vi_tri_doi_tuong.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(ROWS)
    (ROOT/'Docs/Layout.json').write_text(json.dumps(dict(
        Panel=[800, 480], Content=[800, 312], WindowName='Main_Container',
        WindowPath='~/Main_Container', StartScreen='S00_Main', InitialContent='S06_About',
        Revision='v4', InputMeaning='Loại thùng hàng',
        RouteCodes={'1':'Nhánh trái','2':'Nhánh phải'},
        ProposedRouteTags=[
            {'Name':'HMI_Edit_LowRoute','Type':'Int','Default':1},
            {'Name':'HMI_Edit_HighRoute','Type':'Int','Default':2},
            {'Name':'HMI_LowRoute_Active','Type':'Int','Default':1},
            {'Name':'HMI_HighRoute_Active','Type':'Int','Default':2}],
        NativeImplementationStatus='Route control, recipe validation and product counting still require PLC implementation.',
        DesignProfiles={'S01_Overview':'High-performance HMI principles',
                        'S02_Control':'Ergonomic manual controls, 40 px button height',
                        'S04_Alarms':'Ergonomic alarm actions, 40 px button height'},
        Pages=PAGES, Objects=ROWS), ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    contact_sheet()
    for page in PAGES:
        with Image.open(ROOT/page['Background']) as im:
            assert im.size == (page['Width'], page['Height'])
            assert im.mode == 'RGB'
    print(f"Generated {len(PAGES)} clean backgrounds and guides; {len(ROWS)} object positions.")


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    main()
