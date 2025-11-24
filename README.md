# Prozorro CPV Statistics

Инструмент для получения статистики по закупкам Prozorro через OpenProcurement API.

## Функции

- Фильтр по CPV (DK021:2015)
- Период — последние X месяцев
- Только успешно завершённые тендеры (есть победитель)
- Только тендеры с одним лотом и одним товаром
- Вывод:
  - описание предмета закупки
  - количество
  - сумма победителя
  - цена за единицу

## Запуск

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python src/main.py


- Программа запросит:
  - код CPV
  - количество месяцев
