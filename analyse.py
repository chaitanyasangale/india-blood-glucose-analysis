"""Run with Python 3.10 or later. No external packages needed."""
import csv
from pathlib import Path
from statistics import mean, median, linear_regression
from html import escape

root = Path(__file__).resolve().parent
with (root/'indicators.csv').open() as source:
    data = list(csv.DictReader(source))
assert len(data) == len({(r['region'],r['sex']) for r in data}) == 72
for r in data:
    for key in ('prior','urban','rural','total'):
        r[key] = float(r[key])
        assert 0 <= r[key] <= 100
    assert r['urban'] >= r['total'] >= r['rural'] or r['urban'] <= r['total'] <= r['rural']
    r['change'] = round(r['total'] - r['prior'],1)
    r['gap'] = round(r['urban'] - r['rural'],1)

# Each model sees only the 34 other regions for this sex. India is excluded.
chart = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="1150" font-family="sans-serif" fill="#15344a"><rect width="100%" height="100%" fill="white"/>']
def label(x,y,t,size=14):
    chart.append(f'<text x="{x}" y="{y}" font-size="{size}">{escape(t)}</text>')
label(20,35,'High blood sugar or medication • India, 2023–24',24)
label(20,62,'NFHS-6, ages 15+    |    Women (teal) and men (orange)    |    Percent')
for sex in ('Women','Men'):
    rows = [r for r in data if r['sex']==sex and r['region']!='India']
    assert len(rows)==35
    for r in rows:
        train = [t for t in rows if t['region']!=r['region']]
        slope, intercept = linear_regression([t['prior'] for t in train],[t['total'] for t in train])
        r['linear'] = slope*r['prior'] + intercept
        r['shift'] = r['prior'] + median(t['change'] for t in train)
    print(sex, 'MAE in points')
    for model in ['prior','shift','linear']:
        print(model,round(mean(abs(r['total']-r[model]) for r in rows),3))
    print('Higher urban',sum(r['gap']>0 for r in rows),'Increased',sum(r['change']>0 for r in rows))
    print(max(rows,key=lambda r:r['total']),min(rows,key=lambda r:r['total']))
    print(next(r for r in rows if r['region']=='Maharashtra'))
for tick in range(0,36,5):
    x = 300+tick*13
    label(x-5,96,str(tick))
    chart.append(f'<path d="M{x} 104 v990" stroke="#dde5ea"/>')
for i,r in enumerate(sorted([t for t in data if t['sex']=='Women'],key=lambda t:-t['total'])):
    y = 120+i*27
    label(18,y+5,r['region'],13)
    for t in data:
        if t['region']==r['region']:
            color,offset = ('#00796e',-4) if t['sex']=='Women' else ('#c15416',4)
            chart.append(f'<circle cx="{300+13*t["total"]}" cy="{y+offset}" r="4" fill="{color}"/>')
label(18,1124,'Source: IIPS (2026), NFHS-6, indicators 80 and 83. India is the published national estimate.')
(root/'comparison.svg').write_text(''.join(chart)+'</svg>',encoding='utf8')
with (root/'results.csv').open('w',newline='') as dest:
    writer = csv.DictWriter(dest,fieldnames=list(data[0])+['linear','shift'])
    writer.writeheader()
    for r in data:
        writer.writerow({k: round(v,4) if isinstance(v,float) else v for k,v in r.items()})
