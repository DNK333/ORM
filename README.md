# Aggregate, Annotate и Lazy QuerySet

## Запуск

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py migrate
py manage.py loaddata people
py manage.py runserver
```

Фикстура `people` содержит демонстрационные записи: общая сумма балансов
составляет `435000`, а `total_money` Магомеда — `400000`.

## Endpoints

- `GET /api/people/aggregate/` — общая сумма балансов.
- `GET /api/people/annotate/` — список людей с вычисляемым полем `total_money`.
- `GET /api/people/lazy/` — люди из Алматы; этапы вычисления QuerySet и SQL
  выводятся в консоль сервера.

Фильтр Django ORM строит QuerySet лениво: `filter()` формирует описание запроса,
но не выполняет его. База данных запрашивается при вычислении QuerySet — здесь
это происходит при вызове `list(people)`.

Тесты запускаются командой `py manage.py test`.
