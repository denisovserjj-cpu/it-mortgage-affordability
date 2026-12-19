from pathlib import Path
import subprocess
import sys
RAW = Path('data/raw')
SOURCES = {'prices_2023.html':'https://www.mirkvartir.ru/journal/analytics/2023/09/26/ceny-na-novostrojki/','prices_2026.html':'https://www.mirkvartir.ru/journal/analytics/2026/10/06/itogi-iii-kvartala-na-rynke-novostroek/','rates_2023.pdf':'https://frankrg.com/wp-content/uploads/2023/10/45e60f1f9b72.pdf','rates_2026.html':'https://www.sravni.ru/text/stavki-po-ipoteke-na-29-sentyabrya-2026-goda'}
if __name__ == '__main__':
    RAW.mkdir(parents=True, exist_ok=True)
    for name,url in SOURCES.items():
        path=RAW/name
        if not path.exists() or '--refresh' in sys.argv:
            tmp=path.with_suffix('.tmp')
            subprocess.run(['curl','-Lf',url,'-o',str(tmp)],check=True)
            tmp.replace(path)
