# Đổi file Excel "IT日本語 単語リスト" thành content/tieng-nhat/tu-vung.json.
# Chạy: python scripts/nhap-tu-vung.py <tệp .xlsx>
import json, re, sys
from pathlib import Path
import openpyxl

out = []
s = lambda v: str(v).strip() if v is not None else ''
for ws in openpyxl.load_workbook(sys.argv[1], data_only=True):
    t = ws.title
    m = re.match(r'7\.(\d)', t)
    if not m and not t.startswith('参考'):
        continue
    for row in ws.iter_rows(values_only=True):
        r = [s(x) for x in row] + [''] * 8
        if r[0].isdigit() or isinstance(row[0], (int, float)):
            n = int(float(r[0]))
        else:
            continue
        w, reading = r[1], r[2]
        if not w or not reading:
            continue
        sec, mean, ex, ex_vi, star = '0', '', '', '', ''
        if m:
            sec, mean, ex, ex_vi, star = m[1], r[3], r[4], r[5], r[7]
            if '7.2_' in t and n >= 27:  # tờ gộp 7.1 và 7.2: từ dòng プロトコル trở đi là mục 7.2
                sec = '2'
        elif '授業' in t:
            mean = r[3]
        elif 'IT機器' in t:
            mean, ex, ex_vi = r[3], r[4], r[5]
        out.append({'sec': sec, 'w': w, 'r': reading, 'm': mean, 'ex': ex, 'exVi': ex_vi, 'star': star})
dst = Path(__file__).resolve().parent.parent / 'content' / 'tieng-nhat' / 'tu-vung.json'
dst.write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding='utf-8')
from collections import Counter
print(len(out), sorted(Counter(x['sec'] for x in out).items()))
