# Q&A API Service
API-сервис для вопросов и ответов, построенный на FastAPI.
## Функциональность
- Создание, получение и удаление вопросов
- Добавление, получение и удаление ответов на вопросы
- Автоматическое каскадное удаление ответов при удалении вопроса
- Валидация входных данных
- Логирование операций
## Технологии
- FastAPI - веб-фреймворк
- SQLAlchemy - ORM
- PostgreSQL - база данных
- Alembic - миграции базы данных
- Docker - контейнеризация
- Pytest - тестирование
## Запуск проекта
### Требования
- Docker
- Docker Compose
### Инструкция по запуску
1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd qa-api
```
2. Создайте файл `.env` из примера:
```bash
cp .env.example .env
```
3. Запустите проект с помощью Docker Compose:
```bash
docker-compose up --build
```
4. Приложение будет доступно по адресу: http://localhost:8000
5. Документация API доступна по адресу: http://localhost:8000/docs
## Миграции базы данных
Миграции выполняются автоматически при запуске контейнера. Для создания новых миграций:
1. Войдите в контейнер:
```bash
docker-compose exec web bash
```
2. Создайте новую миграцию:
```bash
alembic revision --autogenerate -m "Description of changes"
```
3. Примените миграции:
```bash
alembic upgrade head
```
## Тестирование
Для запуска тестов:
```bash
docker-compose exec web pytest
```
## API endpoints
### Вопросы
- `GET /api/v1/questions/` - Получить список вопросов
- `POST /api/v1/questions/` - Создать новый вопрос
- `GET /api/v1/questions/{question_id}` - Получить вопрос с ответами
- `DELETE /api/v1/questions/{question_id}` - Удалить вопрос
### Ответы
- `POST /api/v1/answers/questions/{question_id}/answers` - Добавить ответ к вопросу
- `GET /api/v1/answers/{answer_id}` - Получить ответ
- `DELETE /api/v1/answers/{answer_id}` - Удалить ответ
## Структура проекта
```
qa-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── dependencies.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── questions.py
│   │   └── answers.py
│   └── logging_config.py
├── migrations/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_questions.py
│   └── test_answers.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── alembic.ini
└── README.md
```