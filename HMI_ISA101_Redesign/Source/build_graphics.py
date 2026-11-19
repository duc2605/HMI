from pathlib import Path
import csv, json
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
S=3
C={'bg':'#DDE0E2','panel':'#EEF0F1','line':'#9AA3AA','ink':'#26333C','muted':'#596670','white':'#FFFFFF','header':'#C8CFD4','blue':'#245A77','input':'#F5F9FC','normal':'#52616B','off':'#CBD0D4','amber':'#DCA323','red':'#B73636'}
THEMES={p:{'accent':'#394650','tint':'#CCD2D6','bg':'#DDE0E2'} for p in range(1,5)}

def darker(color):
 return '#'+''.join(f'{round(int(color[i:i+2],16)*.78):02X}' for i in (1,3,5))

def button_colors(r):
 name=r['Name'];profile=r['Profile']
 if name.startswith('NAV_'):
  return ('#245A77','#FFFFFF','#245A77') if profile=='NAV_ACTIVE' else ('#E7EBEE','#26333C','#9AA3AA')
 if profile=='STOP':return ('#4C5963','#FFFFFF','#394650')
 if name in ('BTN_Start','BTN_RecipeApply','BTN_ApplyTargets'):
  return ('#EDF3F7','#245A77','#69889C')
 return ('#E7EBEE','#26333C','#8A969F')
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ROWS=[]
class Canvas:
 def __init__(self): self.theme=THEMES[1];self.im=Image.new('RGB',(800*S,480*S),C['bg']);self.d=ImageDraw.Draw(self.im)
 def rect(self,x,y,w,h,fill=None,outline=None,width=1): self.d.rectangle((x*S,y*S,(x+w)*S,(y+h)*S),fill=fill,outline=outline,width=width*S)
 def line(self,pts,fill=None,width=1): self.d.line([(int(x*S),int(y*S)) for x,y in pts],fill=fill or C['line'],width=width*S)
 def circle(self,x,y,r,fill=None,outline=None): self.d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=fill,outline=outline,width=S)
 def text(self,x,y,t,size=12,bold=False,fill=None,anchor='lt'):
  f=ImageFont.truetype(BOLD if bold else FONT,int(size*S))
  self.d.text((int(x*S),int(y*S)),t,font=f,fill=fill or C['ink'],anchor=anchor)
 def save(self,path): self.im.resize((800,480),Image.Resampling.LANCZOS).save(path)

def panel(c,x,y,w,h,title):
 c.rect(x,y,w,h,C['panel'],C['line']);c.rect(x,y,w,26,c.theme['tint']);c.line([(x,y+26),(x+w,y+26)])
 c.rect(x,y,3,26,c.theme['accent']);c.text(x+10,y+6,title,12,True,c.theme['accent'])

def slot(c,p,name,typ,x,y,w,h,tag='',profile='',text='',sample='',event='',note=''):
 c.rect(x,y,w,h,C['input'] if profile=='INPUT' else C['white'],C['line'])
 ROWS.append(dict(Page=p,Name=name,Type=typ,X=x,Y=y,Width=w,Height=h,Tag=tag,Profile=profile,Text=text,Preview=sample,Events=event,Note=note))

def led(c,p,name,x,y,tag,note=''):
 c.circle(x+7,y+7,7,C['off'],C['line'])
 ROWS.append(dict(Page=p,Name=name,Type='Circle',X=x,Y=y,Width=14,Height=14,Tag=tag,Profile='DI',Text='',Preview='0',Events='',Note=note))

def button(c,p,name,x,y,w,text,tag='',event='',profile='BUTTON',note=''):
 slot(c,p,name,'Button',x,y,w,32,tag,profile,text,'',event,note)
 bg,fg,border=button_colors(ROWS[-1]);c.rect(x,y,w,32,bg,border)

TITLES=['TỔNG QUAN DÂY CHUYỀN','CÔNG THỨC & GIÁM SÁT I/O','ĐIỀU KHIỂN BẰNG TAY','THỐNG KÊ & CẢNH BÁO']
NAV=['01  TỔNG QUAN','02  CÔNG THỨC & I/O','03  BẰNG TAY','04  THỐNG KÊ & LỖI']

def common(c,p):
 c.theme=THEMES[p];c.rect(0,0,800,480,c.theme['bg'])
 c.rect(0,0,800,49,C['header']);c.text(12,8,'NHÓM 2  /  HMI',11,True,C['muted']);c.text(12,25,TITLES[p-1],15,True,C['ink'])
 button(c,p,'BTN_Login',610,9,178,'ĐĂNG NHẬP','', 'Mở đăng nhập Unified đã cấu hình',note='Tái sử dụng popup đăng nhập; không ghi cứng ADMIN')
 c.rect(0,49,800,39,'#E8EBED');c.line([(0,88),(800,88)])
 for label,x in [('PLC',12),('Máy',198),('Chế độ',384),('Cảnh báo',580)]:c.text(x,63,label,11,True)
 slot(c,p,'IO_Comm','SymbolicIO',54,57,128,24,'HMI_CommState','STATE',sample='ĐÃ KẾT NỐI',note='Mới: 0 không hợp lệ, 1 có dữ liệu; cần logic chất lượng/heartbeat')
 slot(c,p,'IO_Machine','SymbolicIO',236,57,132,24,'HMI_StateCode','STATE',sample='ĐANG DỪNG' if p==3 else 'ĐANG CHẠY',note='Mới: 0 dừng,1 chạy,2 lỗi,3 không hợp lệ; không dựa vào nhấn nút')
 slot(c,p,'IO_Mode','SymbolicIO',440,57,122,24,'HMI_Mode','STATE',sample='BẰNG TAY' if p==3 else 'TỰ ĐỘNG',note='Có tag; đang gán cố định 1 và từng báo 190004, phải sửa trước nghiệm thu')
 slot(c,p,'IO_AlarmCount','IO',646,57,142,24,'HMI_ActiveAlarmCount','VALUE',sample='0 đang tác động',note='Mới: số alarm active, không phải giá trị AlarmWord')
 c.rect(12,406,776,30,'#E8EBED',C['line']);c.text(22,415,'ƯU TIÊN',10,True)
 slot(c,p,'AV_Priority','AlarmView',92,410,556,22,'','ALARM',sample='Không có cảnh báo đang tác động',note='Active alarms; nền sạch không có dòng dữ liệu giả')
 button(c,p,'BTN_Alarms',660,405,128,'XEM CẢNH BÁO','','Chuyển screen Unified Trang4',note='Chỉ mở trang 4, không acknowledge mọi alarm')
 c.rect(0,440,800,40,c.theme['tint'])
 for i,x in enumerate([12,210,408,606],1):
  button(c,p,f'NAV_{i}',x,444,182,NAV[i-1],'',f'Chuyển screen Unified Trang{i}',profile='NAV_ACTIVE' if i==p else 'NAV')

def conveyor(c,x,y,w,reverse=False):
 c.rect(x,y,w,22,'#C3C9CD',C['normal']);c.circle(x+11,y+11,8,C['panel'],C['normal']);c.circle(x+w-11,y+11,8,C['panel'],C['normal'])
 for a in range(x+30,x+w-20,24):c.line([(a,y+3),(a,y+19)],'#8E999F')
 for a in [x+w*.30,x+w*.70]:
  c.line([(a-9,y+11),(a+9,y+11)],C['ink'],2)
  sign=-1 if reverse else 1
  c.line([(a+3*sign,y+6),(a+9*sign,y+11),(a+3*sign,y+16)],C['ink'],2)

def page1(c):
 p=1;panel(c,12,96,520,210,'DÒNG PHÂN LOẠI / HAI NHÁNH TRÁI – PHẢI')
 c.text(26,130,'NHẬN DIỆN THÙNG',10,True,C['muted'])
 for name,x,tag,label in [('High',36,'HMI_DI_High','CB cao'),('Low',124,'HMI_DI_Low','CB thấp')]:
  led(c,p,'LED_'+name,x,151,tag);c.text(x+22,152,label,11)
 c.rect(242,138,54,52,'#C3C9CD',C['normal']);c.text(269,148,'ĐẦU',10,True,anchor='mt');c.text(269,166,'VÀO',10,True,anchor='mt')
 c.line([(269,190),(269,202)],C['normal'],2)
 conveyor(c,36,207,174,reverse=True);conveyor(c,330,207,174)
 c.rect(224,199,92,38,'#CBD2D7',C['normal']);c.text(270,210,'NẠP / CHUYỂN',10,True,anchor='mt')
 c.line([(224,218),(210,218)],C['normal'],2);c.line([(330,218),(316,218)],C['normal'],2)
 c.text(122,245,'NHÁNH TRÁI',11,True,anchor='mt');c.text(418,245,'NHÁNH PHẢI',11,True,anchor='mt')
 c.text(26,278,'Phân loại: THÙNG CAO / THÙNG THẤP',12,True)
 c.text(26,292,'Chiều ra từng loại được xác định theo logic PLC.',9,False,C['muted'])
 for key,x,tag in [('Entry',305,'HMI_Q_Entry'),('Left',58,'HMI_Q_Left'),('Right',472,'HMI_Q_Right')]:
  led(c,p,'LED_'+key,x,183 if key=='Entry' else 234,tag,note='Đầu ra PLC, không phải phản hồi motor')
 panel(c,12,314,520,84,'VẬN HÀNH / ĐIỀU KIỆN CHO PHÉP')
 button(c,p,'BTN_Start',26,351,112,'KHỞI ĐỘNG','HMI_Start','Press: request1; Release: request0')
 button(c,p,'BTN_Stop',150,351,112,'DỪNG','HMI_Stop','Press: request1; Release: request0',profile='STOP')
 slot(c,p,'IO_Permissive','SymbolicIO',276,353,242,28,'HMI_PermissiveCode','STATE',sample='SẴN SÀNG VẬN HÀNH',note='PLC tính điều kiện, không đặt chữ cố định')
 panel(c,544,96,244,302,'SẢN LƯỢNG / MỤC TIÊU')
 c.text(650,134,'THỰC TẾ',10,True,anchor='mt');c.text(743,134,'MỤC TIÊU',10,True,anchor='mt')
 for k,(label,suffix,act,tgt) in enumerate([('Thùng cao','High','120','200'),('Thùng thấp','Low','95','150'),('Tổng','Total','215','350')]):
  y=159+45*k;c.text(553,y+9,label,10,k==2)
  slot(c,p,'IO_Count'+suffix,'IO',620,y,68,28,'HMI_Count_'+suffix,'VALUE',sample=act)
  slot(c,p,'IO_Target'+suffix,'IO',706,y,68,28,'HMI_Target_'+suffix,'VALUE',sample=tgt,note='Target active, chỉ đọc trên trang1')
 c.text(556,316,'Hoàn thành kế hoạch',11)
 slot(c,p,'BAR_Completion','Bar',556,337,218,20,'HMI_CompletionPct','BAR',sample='61.4',note='215/350; xử lý TargetTotal0')
 c.text(556,370,'Số lượng: thùng (thùng)',10,False,C['muted'])

def page2(c):
 p=2;panel(c,12,96,330,302,'CÔNG THỨC / THAM SỐ HAI LOẠI THÙNG')
 c.text(24,138,'Công thức',11)
 button(c,p,'BTN_RecipeSelect',124,128,204,'CHỌN CÔNG THỨC','','Mở trình quản lý công thức Unified',note='Cấu hình bằng đối tượng/system function Unified, không dùng VBS Comfort')
 params=[('Trễ nạp thùng','DelayLoad','s','1.0'),('Trễ chuyển nhánh trái','DelayLeft','s','1.5'),('Trễ chuyển nhánh phải','DelayRight','s','1.5'),('Timeout chu trình','CycleTimeout','s','10.0')]
 for i,(lab,key,unit,sample) in enumerate(params):
  y=180+i*36;c.text(24,y+8,lab,11)
  slot(c,p,'IN_'+key,'IO',228,y,68,28,'HMI_Edit_'+key,'INPUT',sample=sample,note='Đề xuất draft PLC; chỉ dùng nếu có logic tham số tương ứng')
  c.text(304,y+8,unit,10,False,C['muted'])
 c.text(24,330,'Hai cảm biến Bool: không nhập ngưỡng mm.',10,False,C['muted'])
 button(c,p,'BTN_RecipeSave',24,356,146,'LƯU CÔNG THỨC','','Lưu bản ghi bằng cấu hình Unified',note='Chỉ lưu khi đã cấu hình recipe thật')
 button(c,p,'BTN_RecipeApply',184,356,146,'NẠP XUỐNG PLC','HMI_ReqRecipeApply','Press: request1; Release: request0',note='Đề xuất mới; cần PLC kiểm tra và áp dụng')
 panel(c,354,96,434,302,'GIÁM SÁT TÍN HIỆU PLC / I/O')
 c.text(370,133,'ĐẦU VÀO (DI)',11,True);c.text(582,133,'ĐẦU RA (DQ)',11,True)
 dis=[('Start','Nút khởi động'),('Stop','Nút dừng'),('High','Cảm biến cao'),('Low','Cảm biến thấp'),('Pallet','Có pallet'),('Loaded','Đã nạp'),('EStop','Mạch dừng khẩn')]
 dqs=[('Entry','Băng tải đầu vào'),('Load','Nạp'),('Unload','Xả'),('TransferLeft','Chuyển trái'),('TransferRight','Chuyển phải'),('Left','Băng tải trái'),('Right','Băng tải phải')]
 for col,items,prefix in [(370,dis,'DI'),(582,dqs,'Q')]:
  for i,(key,lab) in enumerate(items):
   y=160+i*29;led(c,p,'LED_'+prefix+key,col,y,'HMI_'+prefix+'_'+key);c.text(col+22,y+1,lab,11)
 c.text(370,379,'0 / 1: giá trị bit; nhãn theo ngữ nghĩa PLC.',9,False,C['muted'])

def drivecard(c,p,key,x,y,title,outtag):
 panel(c,x,y,382,146,title)
 for name,dx,txt,tag,prof in [('Run',14,'CHẠY','HMI_Cmd'+key+'Run','BUTTON'),('Stop',138,'DỪNG','HMI_Cmd'+key+'Stop','STOP'),('Jog',262,'JOG (GIỮ)','HMI_Cmd'+key+'Jog','BUTTON')]:
  button(c,p,'BTN_'+key+name,x+dx,y+38,106,txt,tag,'Press: request1; Release: request0',profile=prof,note='Mới: PLC xét Manual và liên động, không ghi Q trực tiếp')
 c.text(x+14,y+91,'Lệnh đầu ra PLC',11)
 led(c,p,'LED_'+key+'Output',x+146,y+90,outtag,note='Chỉ báo đầu ra, không gọi là phản hồi motor')
 slot(c,p,'IO_'+key+'State','SymbolicIO',x+14,y+112,354,24,'HMI_'+key+'State','STATE',sample='ĐANG DỪNG',note='Mới: trạng thái do PLC tổng hợp')

def page3(c):
 p=3;drivecard(c,p,'Entry',12,96,'BĂNG TẢI ĐẦU VÀO','HMI_Q_Entry')
 panel(c,406,96,382,146,'CỤM NẠP / XẢ / CHUYỂN HƯỚNG')
 for key,lab,x,y in [('Load','NẠP',420,134),('Unload','XẢ',600,134),('TransferLeft','CHUYỂN TRÁI',420,178),('TransferRight','CHUYỂN PHẢI',600,178)]:
  button(c,p,'BTN_Manual'+key,x,y,172,lab,'HMI_Cmd'+key,'Press: request1; Release: request0',note='Đề xuất mới: PLC xử lý lệnh; không ghi trực tiếp Q')
 c.text(420,226,'Chỉ cho phép khi MANUAL và đủ liên động.',9,False,C['muted'])
 drivecard(c,p,'Left',12,252,'BĂNG TẢI NHÁNH TRÁI','HMI_Q_Left')
 drivecard(c,p,'Right',406,252,'BĂNG TẢI NHÁNH PHẢI','HMI_Q_Right')

def page4(c):
 p=4;panel(c,12,96,776,156,'THỐNG KÊ THÙNG CAO / THẤP VÀ MỤC TIÊU')
 c.text(125,130,'THỰC TẾ',9,True);c.text(207,130,'MỤC TIÊU',9,True)
 for i,(lab,key,a,t) in enumerate([('Thùng cao','High','120','200'),('Thùng thấp','Low','95','150')]):
  y=155+i*43;c.text(24,y+8,lab,11)
  slot(c,p,'IO_Count'+key,'IO',124,y,66,28,'HMI_Count_'+key,'VALUE',sample=a)
  slot(c,p,'IN_Target'+key,'IO',206,y,66,28,'HMI_TargetDraft_'+key,'INPUT',sample=t,note='Draft PLC, chỉ đổi active sau khi áp dụng')
 c.text(297,131,'THỰC TẾ',9,True,C['normal']);c.text(392,131,'MỤC TIÊU',9,True,C['muted'])
 for i,key in enumerate(['High','Low']):
  y=156+i*43
  slot(c,p,'BAR_Actual'+key,'Bar',298,y,216,10,'HMI_Count_'+key,'BAR_ACT',sample=['120','95'][i],note='Thang chung0..250, đổi cả cặp khi cần')
  slot(c,p,'BAR_Target'+key,'Bar',298,y+14,216,10,'HMI_Target_'+key,'BAR_TGT',sample=['200','150'][i])
 c.text(542,131,'TỔNG THỰC TẾ / MỤC TIÊU',10,True)
 for x,t in [(298,'0'),(406,'125'),(514,'250 thùng')]:c.text(x,240,t,8,False,C['muted'],anchor='mt')
 slot(c,p,'IO_Total','IO',542,149,104,28,'HMI_Count_Total','VALUE',sample='215')
 slot(c,p,'IO_TotalTarget','IO',660,149,112,28,'HMI_Target_Total','VALUE',sample='350')
 button(c,p,'BTN_ApplyTargets',542,190,112,'ÁP DỤNG','HMI_ReqTargetApply','Press: request1; Release: request0',note='Mới: PLC kiểm tra rồi áp dụng target')
 button(c,p,'BTN_ResetCount',666,190,108,'XÓA BỘ ĐẾM','HMI_ResetCount','Mở popup xác nhận Unified; Confirm gửi request',note='Chỉ khi dừng và có quyền')
 slot(c,p,'IO_TargetApplyResult','SymbolicIO',542,228,232,18,'HMI_TargetApplyState','STATE',sample='MỤC TIÊU ĐÃ ÁP DỤNG')
 panel(c,12,262,776,136,'CẢNH BÁO ĐANG TÁC ĐỘNG / LỊCH SỬ')
 slot(c,p,'AV_Main','AlarmView',24,298,604,88,'','ALARM',sample='ALARM_TABLE',note='Alarm control Unified thật; lưu dài hạn cần cấu hình logging')
 button(c,p,'BTN_Ack',642,298,132,'XÁC NHẬN (ACK)','','ACK alarm được chọn trong alarm control Unified',note='Không reset PLC hoặc xóa lịch sử')
 button(c,p,'BTN_Filter',642,342,132,'BỘ LỌC / LỊCH SỬ','','Mở bộ lọc/history Unified đã cấu hình')

def render_preview(base,p):
 c=Canvas();c.im=base.im.copy();c.d=ImageDraw.Draw(c.im)
 for r in [q for q in ROWS if q['Page']==p]:
  x,y,w,h=[r[k] for k in ['X','Y','Width','Height']];pr=r['Profile'];val=r['Preview'];txt=r['Text']
  if r['Type']=='Button':
   bg,fg,border=button_colors(r)
   c.rect(x,y,w,h,bg,border);c.text(x+w/2,y+h/2,txt,10 if w<145 else 11,True,fg,anchor='mm')
  elif r['Type']=='Circle':
   on=('High' in r['Tag'] or 'Conveyor' in r['Tag'] or 'Retracted' in r['Tag'])
   c.circle(x+7,y+7,7,C['normal'] if on else C['off'],C['line']);c.text(x+7,y+7,'1' if on else '0',8,True,C['white'] if on else C['ink'],anchor='mm')
  elif pr.startswith('BAR'):
   maximum=100 if pr=='BAR' else 250;percent=min(float(val)/maximum,1)
   c.rect(x,y,int(w*percent),h,C['normal'] if pr!='BAR_TGT' else '#B2BBC1')
   if h>12:c.text(x+w/2,y+h/2,val+' %',10,True,C['white'],anchor='mm')
  elif pr=='SLIDER':
   c.line([(x+8,y+h/2),(x+w-8,y+h/2)],C['line'],3);c.rect(x+int(w*.9)-4,y+1,8,h-2,C['normal'])
  elif val=='ALARM_TABLE':
   c.rect(x,y,w,20,C['header']);c.text(x+5,y+5,'ID     THỜI GIAN       TRẠNG THÁI     NỘI DUNG',10,True)
   c.text(x+8,y+37,'Không có cảnh báo đang tác động',11,False,C['muted'])
  elif val:
   c.text(x+w/2,y+h/2,val,10 if pr in ['ALARM','STATE'] else 13,pr!='ALARM',C['ink'],anchor='mm')
 c.text(400,436,'BẢN XEM THỬ • GIÁ TRỊ MINH HỌA • KHÔNG NHẬP ẢNH NÀY LÀM NỀN',7,True,C['muted'],anchor='mb')
 return c

def main():
 for p,fn in enumerate([page1,page2,page3,page4],1):
  c=Canvas();common(c,p);fn(c)
  c.save(ROOT/'Graphics'/f'Trang{p}_Background_800x480.png')
  render_preview(c,p).save(ROOT/'Preview'/f'Trang{p}_Preview.png')
 for r in ROWS:
  if r['Type']=='Button':
   bg,fg,border=button_colors(r)
   r.update(BackgroundHEX=bg,TextHEX=fg,BorderHEX=border,PressedHEX=darker(bg),DisabledHEX='#D6DBDF')
  else:r.update(BackgroundHEX='',TextHEX='',BorderHEX='',PressedHEX='',DisabledHEX='')
  for field in ['Background','Text','Border','Pressed','Disabled']:
   hx=r[field+'HEX'];r[field+'RGB']=','.join(str(int(hx[i:i+2],16)) for i in (1,3,5)) if hx else ''
 with (ROOT/'Docs'/'Object_Properties.csv').open('w',encoding='utf-8-sig',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(ROWS[0]));wr.writeheader();wr.writerows(ROWS)
 (ROOT/'Docs'/'Object_Properties.json').write_text(json.dumps(ROWS,ensure_ascii=False,indent=2),encoding='utf-8')
 montage=Image.new('RGB',(1624,1008),'#26333C')
 d=ImageDraw.Draw(montage)
 for p in range(1,5):
  im=Image.open(ROOT/'Preview'/f'Trang{p}_Preview.png');x=8+((p-1)%2)*808;y=24+((p-1)//2)*496
  montage.paste(im,(x,y));d.text((x,y-18),f'TRANG {p}',font=ImageFont.truetype(BOLD,12),fill='white')
 montage.save(ROOT/'Preview'/'Tong_hop_4_trang.png')
 print(f'Generated 4 clean backgrounds, 4 previews; {len(ROWS)} object placements.')

if __name__=='__main__':main()
