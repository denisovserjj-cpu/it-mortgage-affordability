# Квартира для айтишника

Москва, Санкт-Петербург и Екатеринбург: сколько собственных денег и ежемесячного дохода требует покупка квартиры в новостройке площадью 50 м²? Сравнение новой сделки в III квартале 2023 и 2026 годов. Входные допущения и источники — в [плане](PLAN.md).

## Как воспроизвести

Из корня репозитория, Python 3.10+:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m scripts.build
python -m unittest discover -s tests
```

Команда `python -m scripts.build` пересчитывает CSV/JSON и оба HTML из снимков от 19.12.2026 без сети. Для загрузки отсутствующих снимков: `python -m scripts.fetch` (обновление явно через `--refresh`).

- [Отчёт по теме](reports/report.html)
- [Харнесс](reports/harness.html)
- [Ревью плана](PLAN_REVIEW.md)

Снимки в `data/raw/`, результаты в `data/processed/`. Условия льготной программы зафиксированы в PLAN_REVIEW.md. Подключение MCP mortgage-memory подтверждено. Независимый запуск result-reviewer и golden-check не выполнен из-за лимитов модели.
