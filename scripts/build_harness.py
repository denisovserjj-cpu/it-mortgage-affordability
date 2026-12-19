from pathlib import Path
import json, html, re
from scripts.build_report import render

def main():
    cfg=json.loads(Path('opencode.json').read_text())
    agents=sorted(Path('.opencode/agents').glob('*.md'))
    skills=sorted(Path('.opencode/skills').glob('*/SKILL.md'))
    mcps=cfg['mcp']['servers']
    rows=[['AGENTS.md','Правила','AGENTS.md','Фиксирует методику, структуру и ограничения исследования','Не править raw, не коммитить секреты']]
    for p in agents:
        desc=next((l.split(':',1)[1].strip() for l in p.read_text().splitlines() if l.startswith('description:')), '')
        rights='Запись только PLAN_REVIEW.md; shell по подтверждению' if p.stem=='plan-reviewer' else 'Чтение PLAN.md, report.html и raw; остальное запрещено'
        rows.append([p.stem,'Субагент',str(p),desc,rights])
    for p in skills: rows.append([p.parent.name,'Skill',str(p),'Единый шаблон и воспроизводимое оформление отчётов','Отдельные права не заданы'])
    for name in mcps: rows.append([name,'MCP','opencode.json','Проектная память метрик knowledge/','Чтение и поиск разрешены; удаление и управление проектом запрещены'])
    rows.extend([['golden-check','Primary agent','opencode.json','Контрольный вопрос checks/golden-question.txt','Только mortgage-memory_bm_read'],['Сборка','Команда','README.md, scripts/','Пересчёт из снимков и сборка HTML','Shell по подтверждению; build_harness разрешён в конфигурации']])
    render('harness.html','Харнесс проекта','Как правила, агенты и инструменты превращают исходные данные в воспроизводимое исследование доступности ИТ-ипотеки.', [('Субагенты',str(len(agents))),('Skills',str(len(skills))),('MCP-серверы',str(len(mcps)))], [('Субагенты',len(agents)),('Skills',len(skills)),('MCP',len(mcps))], ['Элемент','Тип','Файл настройки','Назначение в проекте','Права'],rows,'AGENTS.md, opencode.json, .opencode/','План одобрен до выгрузки. Финальная сборка выполнена с помощью ChatGPT после остановки Codex.','Playwright, Context7 и GitHub MCP не подключены: достаточно локальных снимков и Git CLI. Независимый вызов result-reviewer и golden-check через MCP не выполнен; Подключение проектного MCP mortgage-memory подтверждено командой opencode mcp list. Вызовы агентов не завершены из-за лимитов модели.')
    p=Path('reports/harness.html'); t=p.read_text(); e=html.escape
    def tile(title,sub): return f'<div class="htile"><b>{e(title)}</b><small>{e(sub)}</small></div>'
    arrow='<div class="harrow" aria-hidden="true">↓</div>'
    diagram='<div class="hflow">'+tile('Пользователь','Задача, согласование плана и проверка')+arrow+tile('Codex / OpenCode','Агент и конфигурация проекта')+arrow+tile('AGENTS.md','Правила и методика')+arrow+'<div class="hbranches">'+tile('Субагенты',', '.join(x.stem for x in agents))+tile('Skills',', '.join(x.parent.name for x in skills))+tile('MCP',', '.join(mcps)+' · настроен')+'</div>'+arrow+tile('scripts/','Загрузка → расчёты → сборка')+arrow+tile('data/','Сырые снимки и обработанные результаты')+arrow+'<div class="hbranches two">'+tile('report.html','Аналитика и калькулятор')+tile('harness.html','Архитектура проекта')+'</div></div>'
    t=re.sub(r'<h2>Количество компонентов, шт\.</h2>\s*<div class="card">.*?(?=<h2>Результаты</h2>)','<h2>Схема взаимодействия</h2><div class="card">'+diagram+'</div>',t,flags=re.S)
    t=t.replace('<h2>Результаты</h2>','<h2>Компоненты и права доступа</h2>').replace('<h2>Как считали</h2>','<h2>Как работали</h2>').replace('<h2>Ограничения</h2>','<h2>Что не подключено и не проверено</h2>').replace('III квартал 2023 / 2026 · данные: снимки проекта','Конфигурация проекта · источник: файлы репозитория').replace('<code>scripts/build_report.py</code>','<code>scripts/build_harness.py</code>')
    t=t.replace('</style>',''' .hflow{max-width:740px;margin:auto;text-align:center}.htile{background:#f4f2fc;border:1px solid #e7e3f3;border-radius:12px;padding:15px;overflow-wrap:anywhere}.htile b,.htile small{display:block}.htile b{color:#5141b8;font-size:17px}.htile small{color:var(--muted);margin-top:5px}.harrow{color:#7060df;font-size:24px;line-height:1.4}.hbranches{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.hbranches.two{grid-template-columns:repeat(2,minmax(0,1fr))}.card:has(table){overflow-x:auto}td{vertical-align:top;overflow-wrap:anywhere}tbody tr:nth-child(even){background:#f7f6fc}th{background:#f4f2fc}table{min-width:650px}@media(max-width:600px){.hbranches,.hbranches.two{grid-template-columns:1fr}} </style>''')
    p.write_text(t)
if __name__=='__main__':main()
