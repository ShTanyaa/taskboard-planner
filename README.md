# TaskBoard — Планер и трекер командных задач

Веб-приложение для управления рабочими задачами, назначения ответственных и отслеживания статусов выполнения («Активные» и «Выполнены»).

## Стек технологий
- **Backend:** Python 3, FastAPI, SQLAlchemy, SQLite
- **Frontend:** HTML5, CSS3, React 18 (в стилистике дизайн-макета)

## Инструкция по запуску проекта

### 1. Клонирование репозитория
```bash
git clone https://github.com
cd taskboard-planner
```

### 2. Запуск Backend-части (FastAPI + SQLite)
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
После запуска API и документация Swagger будут доступны по адресу: `http://127.0.0`

### 3. Запуск Frontend-части
Откройте файл `frontend/index.html` в любом современном браузере (или через расширение Live Server в VS Code). Фронтенд автоматически подключается к API на порту `8000`.
