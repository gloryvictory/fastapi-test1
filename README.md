# FastAPI Test Project

API для работы с таблицами `r_area` и `r_org` в схеме `gsx2test` базы данных PostgreSQL.

## Описание проекта

Проект представляет собой REST API на базе FastAPI для управления справочниками территорий (районов) и организаций. Использует асинхронный SQLAlchemy для работы с базой данных и Alembic для управления миграциями.

## Технологии

- **FastAPI** — современный веб-фреймворк для создания API
- **SQLAlchemy 2.0** — ORM для работы с базой данных (асинхронный режим)
- **PostgreSQL** — система управления базами данных
- **Alembic** — инструмент для миграций базы данных
- **Pydantic** — валидация данных
- **Uvicorn** — ASGI-сервер

## Установка

### Клонирование репозитория

```bash
git clone <repository-url>
cd fastapi-test1
```

### Создание виртуального окружения

```bash
python -m venv venv
```

### Активация виртуального окружения

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### Установка зависимостей

```bash
pip install -r requirements.txt
```

### Настройка переменных окружения

Скопируйте файл `.env.example` в `.env` и заполните необходимые параметры:

```bash
copy .env.example .env
```

Отредактируйте `.env` файл:

```env
DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/database_name
```

**Важно:** Для асинхронного режима используйте драйвер `postgresql+asyncpg://` вместо `postgresql://`.

### Запуск миграций

```bash
alembic upgrade head
```

## Запуск проекта

### Режим разработки

```bash
uvicorn src.main:app --reload
```

Сервер будет доступен по адресу: `http://localhost:8000`

### Режим продакшена

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Документация API

После запуска сервера доступны следующие страницы документации:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## Эндпоинты API

### Общие эндпоинты

| Метод | Путь | Описание |
|-------|------|----------|
| GET | `/` | Корневой эндпоинт, возвращает приветственное сообщение |
| GET | `/health` | Проверка здоровья сервиса |

### Areas (Районы/Территории)

Префикс: `/areas`

| Метод | Путь | Описание | Параметры запроса |
|-------|------|----------|------------------|
| POST | `/areas/` | Создать новый район | Body: `{"name_ru": "string"}` |
| GET | `/areas/` | Получить список районов | Query: `skip`, `limit`, `name` (опционально) |
| GET | `/areas/{area_id}` | Получить район по ID | Path: `area_id` (UUID) |
| PUT | `/areas/{area_id}` | Обновить район | Path: `area_id` (UUID), Body: `{"name_ru": "string"}` |
| DELETE | `/areas/{area_id}` | Удалить район | Path: `area_id` (UUID) |

#### Примеры запросов для Areas

**Создание района:**
```bash
curl -X POST "http://localhost:8000/areas/" \
  -H "Content-Type: application/json" \
  -d '{"name_ru": "Центральный район"}'
```

**Получение списка районов:**
```bash
curl "http://localhost:8000/areas/?skip=0&limit=10"
```

**Поиск по названию:**
```bash
curl "http://localhost:8000/areas/?name=Центральный"
```

**Получение района по ID:**
```bash
curl "http://localhost:8000/areas/{area_id}"
```

**Обновление района:**
```bash
curl -X PUT "http://localhost:8000/areas/{area_id}" \
  -H "Content-Type: application/json" \
  -d '{"name_ru": "Новое название"}'
```

**Удаление района:**
```bash
curl -X DELETE "http://localhost:8000/areas/{area_id}"
```

### Organizations (Организации)

Префикс: `/orgs`

| Метод | Путь | Описание | Параметры запроса |
|-------|------|----------|------------------|
| POST | `/orgs/` | Создать новую организацию | Body: `{"name_ru": "string"}` |
| GET | `/orgs/` | Получить список организаций | Query: `skip`, `limit`, `name` (опционально) |
| GET | `/orgs/{org_id}` | Получить организацию по ID | Path: `org_id` (UUID) |
| PUT | `/orgs/{org_id}` | Обновить организацию | Path: `org_id` (UUID), Body: `{"name_ru": "string"}` |
| DELETE | `/orgs/{org_id}` | Удалить организацию | Path: `org_id` (UUID) |

#### Примеры запросов для Organizations

**Создание организации:**
```bash
curl -X POST "http://localhost:8000/orgs/" \
  -H "Content-Type: application/json" \
  -d '{"name_ru": "ООО Рога и копыта"}'
```

**Получение списка организаций:**
```bash
curl "http://localhost:8000/orgs/?skip=0&limit=10"
```

**Поиск по названию:**
```bash
curl "http://localhost:8000/orgs/?name=Рога"
```

**Получение организации по ID:**
```bash
curl "http://localhost:8000/orgs/{org_id}"
```

**Обновление организации:**
```bash
curl -X PUT "http://localhost:8000/orgs/{org_id}" \
  -H "Content-Type: application/json" \
  -d '{"name_ru": "Новое название"}'
```

**Удаление организации:**
```bash
curl -X DELETE "http://localhost:8000/orgs/{org_id}"
```

## Схемы данных

### Area (Район)

```json
{
  "guid": "uuid",
  "name_ru": "string (1-500 символов)",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### Organization (Организация)

```json
{
  "guid": "uuid",
  "name_ru": "string (1-500 символов)",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

## Параметры пагинации и фильтрации

- **skip** — количество записей для пропуска (по умолчанию: 0, минимум: 0)
- **limit** — количество записей для возврата (по умолчанию: 100, минимум: 1, максимум: 1000)
- **name** — фильтрация по названию (частичное совпадение, опционально)

## Структура проекта

```
fastapi-test1/
├── src/
│   ├── main.py              # Точка входа приложения
│   ├── database/            # Конфигурация базы данных
│   │   ├── __init__.py
│   │   └── session.py       # Асинхронная сессия БД
│   ├── models/              # SQLAlchemy модели
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── area.py
│   │   └── org.py
│   ├── schemas/             # Pydantic схемы
│   │   ├── __init__.py
│   │   ├── area.py
│   │   └── org.py
│   ├── crud/                # CRUD операции
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── area.py
│   │   └── org.py
│   └── routers/             # API роутеры
│       ├── __init__.py
│       ├── area.py
│       └── org.py
├── alembic/                 # Миграции базы данных
│   ├── versions/
│   └── env.py
├── .env                     # Переменные окружения (создается пользователем)
├── .env.example             # Пример переменных окружения
├── alembic.ini              # Конфигурация Alembic
├── requirements.txt         # Зависимости Python
└── README.md                # Документация проекта
```

## Создание миграций

### Создание новой миграции

```bash
alembic revision --autogenerate -m "описание миграции"
```

### Применение миграций

```bash
alembic upgrade head
```

### Откат миграций

```bash
alembic downgrade -1
```

## CORS

CORS настроен для разрешения запросов со всех источников (`allow_origins=["*"]`). Для продакшена рекомендуется ограничить список разрешенных источников.

## Лицензия

MIT License