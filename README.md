# Система учета движения денежных средств (ДДС)

Фулстек-приложение для финансового учета, построенное на Django с использованием современных стандартов веб-разработки.

## Стек технологий
- **Backend:** Python 3.13 / Django 4.2
- **База данных:** PostgreSQL (через psycopg2-binary)
- **API:** Django REST Framework (DRF)
- **Frontend:** Bootstrap 5 + Custom Dark UI
- **Инструментарий:** DBeaver (администрирование БД), PyCharm

## Ключевые возможности
- **Динамические формы:** Категории и подкатегории подгружаются асинхронно (AJAX + DRF) в зависимости от выбранного типа операции.
- **Гибкая фильтрация:** Поиск по статусам, категориям и диапазону дат.
- **Профессиональный UI:** Полностью кастомная темная тема (Dark Mode), адаптированная для работы в IDE-стиле.
- **Тестирование:** Логика связей моделей покрыта Unit-тестами (Django TestCase).

---

## Инструкция по запуску

### Требования
Убедитесь, что у вас установлен **Python 3.13** и запущен сервер **PostgreSQL**.

### Установка
```bash
# Клонирование и переход в папку
git clone git@github.com:anylaim/dds_web_app.git
cd Web_app_test

# Настройка виртуального окружения
python -m venv .venv
.venv\Scripts\activate  # Для Windows

# Установка зависимостей
pip install -r requirements.txt

```
## Настройка базы данных
1. Создайте в PostgreSQL базу с именем dds_db.

2.  В файле core/settings.py в секции DATABASES укажите ваш USER и PASSWORD.

3. Примените миграции и создайте админа:

```bash
python manage.py migrate
python manage.py createsuperuser
```
## Запуск и проверка

```bash
# Запуск тестов
python manage.py test

# Запуск сервера
python manage.py runserver