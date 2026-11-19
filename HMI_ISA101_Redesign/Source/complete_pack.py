from pathlib import Path
import csv,json,zipfile
ROOT=Path(__file__).resolve().parents[1]
rows=json.loads((ROOT/'Docs/Object_Properties.json').read_text())
known={'HMI_Start':('Bool','DB_HMI.Cmd_Start'),'HMI_Stop':('Bool','DB_HMI.Cmd_Stop'),'HMI_ResetCount':('Bool','DB_HMI.Cmd_ResetCount'),'HMI_Mode':('Int','DB_HMI.Sts_Mode'),'HMI_Run':('Bool','M_Run'),'HMI_AlarmWord':('Word','DB_HMI.AlarmWord'),'HMI_Q_Entry':('Bool','Q_ConveyorEntry / %Q0.0'),'HMI_Q_Load':('Bool','Q_Load / %Q0.1'),'HMI_Q_Unload':('Bool','Q_Unload / %Q0.2'),'HMI_Q_TransferLeft':('Bool','Q_TransferLeft / %Q0.3'),'HMI_Q_TransferRight':('Bool','Q_TransferRight / %Q0.4'),'HMI_Q_Left':('Bool','Q_ConveyorLeft / %Q0.5'),'HMI_Q_Right':('Bool','Q_ConveyorRight / %Q0.6'),'HMI_DI_High':('Bool','S_High / %I0.0'),'HMI_DI_Low':('Bool','S_Low / %I0.1'),'HMI_DI_Pallet':('Bool','S_Pallet / %I0.2'),'HMI_DI_Loaded':('Bool','S_Loaded / %I0.3'),'HMI_DI_Start':('Bool','I_Start / %I1.0'),'HMI_DI_Stop':('Bool','I_Stop / %I1.2'),'HMI_DI_EStop':('Bool','I_EStop / %I1.3')}
registry=[]
for tag in sorted({r['Tag'] for r in rows if r['Tag']}|set(known)):
 if tag in known:
  dtype,src=known[tag];status='PLC source đã đối chiếu trước; HMI alias phải tạo/liên kết lại trong Unified'
 else:
  dtype='Bool' if tag.startswith(('HMI_Cmd','HMI_Req')) else 'Real' if tag.startswith('HMI_Edit_') or tag=='HMI_CompletionPct' else 'DInt' if tag.startswith(('HMI_Count_','HMI_Target_','HMI_TargetDraft_')) or tag=='HMI_ActiveAlarmCount' else 'Int'
  src='CẦN THIẾT KẾ / TẠO MỚI';status='Đề xuất, chưa có xác nhận PLC triển khai'
 registry.append({'HMI_Tag':tag,'Type':dtype,'PLC_Source':src,'Status':status})
with (ROOT/'Docs/Tag_Register.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=registry[0]);w.writeheader();w.writerows(registry)
lines=['# PROPERTIES — HAI LOẠI THÙNG, WINCC UNIFIED','', 'Tọa độ pixel 800×480. Type là loại đối tượng cần tạo tương ứng trong Unified; Events mô tả hành vi, không phải VBScript/API có thể dán chạy.','']
colors=['# BẢNG MÀU RGB — HAI LOẠI THÙNG','', 'Cùng một bảng màu trên cả bốn trang. Xám là bình thường; xanh lam cho chọn/nhập; đỏ/vàng chỉ cho alarm có chữ/priority. RGB là quy ước dự án, không phải mã màu bắt buộc ISA-101. Đặt màu Button native đúng bảng để không che màu nền.','', '| Trang | Nút | Nền RGB | Chữ RGB | Viền RGB | Khi nhấn RGB |','|---|---|---|---|---|---|']
for p in range(1,5):
 lines += [f'## Trang {p}','', '| Name | Type | X | Y | W | H | Tag | Profile | Text / hành vi | Nền RGB | Chữ RGB |','|---|---|---:|---:|---:|---:|---|---|---|---|---|']
 for r in rows:
  if r['Page']!=p:continue
  vals=[r['Name'],r['Type'],r['X'],r['Y'],r['Width'],r['Height'],r['Tag'] or '—',r['Profile'],r['Text']+'; '+r['Events'],r['BackgroundRGB'] or 'Theo profile',r['TextRGB'] or 'Theo profile']
  lines.append('| '+' | '.join(str(v).replace('|','/') for v in vals)+' |')
  if r['Type']=='Button':colors.append('| '+' | '.join([str(p),r['Name']+' / '+r['Text'],r['BackgroundRGB'],r['TextRGB'],r['BorderRGB'],r['PressedRGB']])+' |')
 lines+=['','### Ghi chú','']+[f"- **{r['Name']}**: {r['Note']}" for r in rows if r['Page']==p and r['Note']]+['']
(ROOT/'Docs/PROPERTIES_TUNG_DOI_TUONG.md').write_text('\n'.join(lines),encoding='utf-8')
(ROOT/'Docs/BANG_MAU_RGB.md').write_text('\n'.join(colors),encoding='utf-8')
(ROOT/'README.md').write_text('''# HMI: THÙNG CAO / THÙNG THẤP — WINCC UNIFIED

Bản màu trung tính theo hướng ISA-101, ngày30/10/2026. Bốn Graphics 800×480, không camera. Đã bỏ nhóm sản phẩm thứ ba và cơ cấu xy lanh giả định của mẫu cũ.

- Nhập ảnh sạch trong Graphics, KHÔNG dùng Preview làm nền.
- Preview chứa giá trị minh họa, tổng215/350=61.4%.
- Docs/Object_Properties.csv và PROPERTIES_TUNG_DOI_TUONG.md: tọa độ, tag đề xuất, màu, hành vi đối tượng.
- Docs/Tag_Register.csv: nguồn PLC cũ và tag cần bổ sung.
- Docs/HUONG_DAN_TIA_ISA101.md: cách triển khai trong Unified và giới hạn.
- Chưa xác định nhánh trái/phải ứng với loại cao/thấp: phải đối chiếu logic PLC trước khi map Count_Left/Right.

Các Graphics dùng lại được ở Unified; chúng không phải file project TIA và không tự tạo nút/tag/recipe/PLC. API Comfort như ShowPopupScreen, ActivateScreen và VBScript cũ không đi kèm bản này.
''',encoding='utf-8')
with zipfile.ZipFile(ROOT.parent/'HMI_ISA101_Redesign.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(ROOT.rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts:z.write(f,Path(ROOT.name)/f.relative_to(ROOT))
print(f'Packed {len(rows)} objects, {len(registry)} tags.')
