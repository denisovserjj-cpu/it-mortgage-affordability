import csv, json, re
from pathlib import Path
from bs4 import BeautifulSoup
from pypdf import PdfReader
from scripts.fetch import RAW
CITIES=['Москва','Санкт-Петербург','Екатеринбург']
def financing(price, rate, cap=None, years=20):
    deposit=max(price*.2,price-cap if cap is not None else 0)
    loan=price-deposit
    r=rate/1200; n=years*12
    payment=loan*r/(1-(1+r)**-n) if r else loan/n
    return dict(deposit=deposit,loan=loan,payment=payment,income=payment/.3)
def soup(name): return BeautifulSoup((RAW/name).read_bytes(),'html.parser')
def prices(year):
    result={}
    for tr in soup(f'prices_{year}.html').find_all('tr'):
        cells=[x.get_text(' ',strip=True) for x in tr.find_all('td')]
        for i,c in enumerate(cells[:-1]):
            if c in CITIES: result[c]=int(re.sub(r'\s','',cells[i+1]))
    assert set(result)==set(CITIES),result
    return result
def rates():
    page=PdfReader(RAW/'rates_2023.pdf').pages[2].extract_text()
    m=re.search(r'Новостройки\s+\d+,\d+\s+(\d+,\d+)',page)
    assert m, page
    row=next(tr for tr in soup('rates_2026.html').find_all('tr') if 'Средневзвешенная ставка' in tr.get_text())
    return {2023:float(m[1].replace(',','.')),2026:float(re.search(r'(\d+,\d+)%',row.get_text())[1].replace(',','.'))}
def main():
    rows=[]; market=rates()
    for year in (2023,2026):
        for city,ppm in prices(year).items():
            for scenario,rate,cap in [('Рынок',market[year],None)]+([('ИТ',5,18000000)] if year==2023 else [('ИТ',6,9000000)] if city==CITIES[2] else []):
                price=ppm*50
                rows.append(dict(year=year,city=city,scenario=scenario,ppm=ppm,price=price,rate=rate,cap=cap,**financing(price,rate,cap)))
    out=Path('data/processed'); out.mkdir(exist_ok=True,parents=True)
    (out/'results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
    with (out/'results.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
    print('Расчёт:',len(rows),'сценариев')
if __name__=='__main__': main()
