# opendata-api

REST API к реестру лицензий на частную детективную деятельность с портала открытых данных РФ: список, поиск и фильтры.

**Стек:** Python 3.14, Django, Django REST Framework, PostgreSQL, Docker

## Быстрый старт

Нужен Docker. Порты 8000 и 5432 должны быть свободны.

```
git clone https://github.com/Vexiun/opendata-api.git
cd opendata-api
cp .env.example .env
docker compose up --build
```

При запуске сами создаются таблицы и загружаются данные.

- API: http://127.0.0.1:8000/api/licenses/
- Документация (Swagger): http://127.0.0.1:8000/api/docs/

## API

| Адрес | Что отдаёт |
|---|---|
| `GET /api/licenses/` | список лицензий, по 10 на странице |
| `GET /api/licenses/{id}/` | одна лицензия |

### Поиск и фильтры

| Параметр | Что делает | Пример |
|---|---|---|
| `search` | ищет по ФИО, ИНН, ОГРНИП, номерам лицензии и приказа | `?search=иванов` |
| `licstatus` | статус: Действует, Прекращена, Аннулирована, Приостановлена | `?licstatus=Действует` |
| `inn` | точный ИНН | `?inn=636400251809` |
| `divisionname` | часть названия подразделения | `?divisionname=самарской` |
| `licgrantdate_from` | выданы не раньше даты | `?licgrantdate_from=2020-01-01` |
| `licgrantdate_to` | выданы не позже даты | `?licgrantdate_to=2020-12-31` |
| `page` | номер страницы | `?page=2` |

Параметры можно сочетать: `/api/licenses/?licstatus=Действует&divisionname=самарской`

Ответ (часть полей пропущена):

```
{
  "count": 19,
  "next": "http://127.0.0.1:8000/api/licenses/?...&page=2",
  "previous": null,
  "results": [
    {
      "id": 508,
      "licnumber": "19",
      "licstatus": "Действует",
      "licgrantdate": "2013-09-13",
      "divisionname": "ЦЛРР Управления Росгвардии по Самарской области"
    }
  ]
}
```

## Как устроено

Существует команда `load_data`, она запускает парсер: он читает csv-файл, преобразует строки в модель `License` и сохраняет всё в бд. При старте в Docker команда выполняется сама.
По умолчанию данные берутся из файла в репозитории. С ключом `--url` команда сама скачает csv с data.gov.ru, а если указать ссылку, то по ней:

```
python manage.py load_data --url
python manage.py load_data --url <ссылка на csv>
```
Перед загрузкой таблица очищается, поэтому при повторном запуске дубликатов не будет. Запись атомарная: если что-то упадёт посередине, в бд останутся старые данные.

API берёт данные из бд и работает только на чтение, редактирование со стороны пользователя не подразумевается.

4 колонки из csv не взяты: `licsusperiod` и `regulationsinfo` пустые во всех записях, а в `adressofactivity` и `licactivities` везде одно и то же значение.
## Разработка

```
docker compose up -d db
python -m venv .venv
.venv\Scripts\activate         # Windows
# source .venv/bin/activate    # Linux/macOS
pip install -r requirements-dev.txt
python manage.py migrate
python manage.py load_data
python manage.py runserver
```

Проверка кода: `ruff check .` и `ruff format .` 

Тесты: `python -m pytest` (перед тестами бд должна быть запущена)

## Источник данных

[Организации, имеющие лицензию на осуществление частной детективной (сыскной) деятельности](https://data.gov.ru/datasets/0e2dd689-ab85-4a6d-a3cd-b1cf04df0946)

Файл: `data/detective_licenses.csv`, версия данных от 17.12.2026.