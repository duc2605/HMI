"""Render code-native mock controls over the generated layouts for review only."""
from pathlib import Path
import importlib.util
from PIL import Image, ImageDraw, ImageFont

spec = importlib.util.spec_from_file_location('backgrounds', Path(__file__).with_name('build_backgrounds.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
ROOT = m.ROOT
C = m.C
(ROOT/'Previews').mkdir(exist_ok=True)


def review(page):
    c = m.Canvas(312)
    with Image.open(ROOT/'Backgrounds'/f'{page}_800x312.png') as im:
        c.im = im.resize((800*m.S,312*m.S),Image.Resampling.NEAREST)
    c.d = ImageDraw.Draw(c.im)
    return c


def field(c,x,y,w,h,text,bold=False):
    c.rect(x,y,w,h,C['white'],C['line'])
    c.text(x+w/2,y+h/2,text,10,bold,anchor='mm')


def button(c,x,y,w,h,text,dark=False,selected=False):
    c.rect(x,y,w,h,C['blue'] if selected else C['normal'] if dark else '#E7EBEE',C['line'])
    c.text(x+w/2,y+h/2,text,10,True,C['white'] if dark or selected else C['ink'],anchor='mm')


def overview():
    c=review('S01_Overview')
    c.text(123,49,'NHÁNH THẤP',11,True,anchor='mm')
    c.text(417,49,'NHÁNH CAO',11,True,anchor='mm')
    c.text(354,189,'Thùng thấp',10)
    c.text(457,189,'Thùng cao',10)
    for x in [38,135,235,340,443]:
        c.circle(x,195,7,C['off'],C['line'])
    for i,(actual,target) in enumerate([(8,40),(4,20),(12,60)]):
        field(c,620,71+i*45,68,28,str(actual),True)
        field(c,706,71+i*45,68,28,str(target),True)
    field(c,556,249,218,20,'20 %',True)
    c.rect(556,272,218,8,'#D3D8DC')
    c.rect(556,272,round(218*.2),8,C['normal'])
    button(c,26,263,90,32,'KHỞI ĐỘNG')
    button(c,124,263,90,32,'DỪNG',dark=True)
    button(c,222,263,90,32,'RESET')
    field(c,320,265,198,28,'SẴN SÀNG VẬN HÀNH')
    c.small_image().save(ROOT/'Previews/S01_Overview_v4_MINH_HOA.png')


def control():
    c=review('S02_Control')
    button(c,210,10,120,40,'TỰ ĐỘNG')
    button(c,342,10,120,40,'BẰNG TAY',selected=True)
    field(c,480,18,292,24,'SẴN SÀNG ĐIỀU KHIỂN TAY')
    for x,y in [(12,56),(12,188),(406,188)]:
        for dx,text in [(14,'CHẠY'),(138,'DỪNG'),(262,'JOG (GIỮ)')]:
            button(c,x+dx,y+28,106,40,text,dark=text=='DỪNG')
        c.circle(x+168,y+96,7,C['off'],C['line'])
        field(c,x+196,y+84,172,24,'ĐANG DỪNG')
    for x,y,text in [(420,82,'NẠP (GIỮ)'),(600,82,'XẢ (GIỮ)'),(420,130,'CHUYỂN TRÁI (GIỮ)'),(600,130,'CHUYỂN PHẢI (GIỮ)')]:
        button(c,x,y,172,40,text)
    c.small_image().save(ROOT/'Previews/S02_Control_v4_MINH_HOA.png')


def alarms():
    c=review('S04_Alarms')
    c.rect(24,44,752,200,C['white'],C['line'])
    c.rect(24,44,752,26,C['header'])
    for x,text in [(34,'Thời gian'),(140,'Nội dung'),(610,'Trạng thái')]:
        c.text(x,52,text,11,True)
    c.rect(25,72,750,38,'#E4E8EB')
    for yy,time,text,status in [(84,'09:02:15','Dừng khẩn đang tác động','Đã hết'),(122,'09:01:40','Quá thời gian nạp/chuyển','Đã hết')]:
        c.text(34,yy,time,11)
        c.text(140,yy,text,11)
        c.text(610,yy,status,11)
        c.line([(24,yy+25),(776,yy+25)])
    c.text(34,218,'Dữ liệu minh họa - không phải lịch sử vận hành thật',10,color=C['muted'])
    button(c,24,266,160,40,'ĐANG TÁC ĐỘNG')
    button(c,200,266,160,40,'LỊCH SỬ')
    button(c,584,266,192,40,'XÁC NHẬN (ACK)')
    c.small_image().save(ROOT/'Previews/S04_Alarms_v4_MINH_HOA.png')


def settings():
    c=review('S05_Settings')
    button(c,20,40,100,32,'CÔNG THỨC')
    c.rect(124,40,204,32,C['white'],C['line'])
    c.text(226,49,'Đang dùng: Nạp 1,0 / Timeout 15,0 s',9,anchor='mm')
    c.text(226,63,'Thấp -> trái / Cao -> phải',9,anchor='mm')
    for i,value in enumerate(['1,0','2,0','2,0','15,0']):
        field(c,228,80+i*30,68,24,value,True)
    for y,text in [(210,'NHÁNH PHẢI'),(238,'NHÁNH TRÁI')]:
        field(c,204,y,124,24,text)
        c.text(317,y+12,'v',9,anchor='mm')
    field(c,24,268,146,32,'CHỜ ÁP DỤNG')
    button(c,184,268,146,32,'ÁP DỤNG')
    for x in [377,589]:
        for i in range(7):
            c.circle(x,79+i*29,7,C['normal'] if x==377 and i in [1,6] else C['off'],C['line'])
    button(c,620,280,154,24,'MỤC TIÊU')
    c.small_image().save(ROOT/'Previews/S05_Settings_v4_MINH_HOA.png')


if __name__=='__main__':
    for fn in [overview,control,alarms,settings]:
        fn()
    print('Rendered four review-only previews; no native TIA changes.')
