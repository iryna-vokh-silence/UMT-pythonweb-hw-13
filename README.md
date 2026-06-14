# Contacts API

REST API для управління контактами з аутентифікацією, кешуванням і системою ролей.

## Технології

- **FastAPI** — веб-фреймворк
- **PostgreSQL** — основна база даних
- **Redis** — кешування поточного користувача
- **SQLAlchemy** — ORM
- **JWT** (python-jose) — авторизація (access + refresh токени)
- **bcrypt** — хешування паролів
- **fastapi-mail** — відправка email (верифікація, скидання пароля)
- **Cloudinary** — зберігання аватарів
- **slowapi** — rate limiting
- **Docker Compose** — оркестрація сервісів
- **pytest / pytest-cov** — тестування (покриття 90%+)
- **Sphinx** — документація

## Запуск

### 1. Налаштування змінних середовища

```bash
cp .env.example .env
```

Заповни `.env`:

| Змінна | Опис |
|---|---|
| `DATABASE_URL` | URL підключення до PostgreSQL |
| `SECRET_KEY` | Секретний ключ для JWT |
| `REDIS_URL` | URL Redis (за замовчуванням `redis://redis:6379`) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Час дії access токена (хв) |
| `REFRESH_TOKEN_EXPIRE_DAYS` | Час дії refresh токена (дні) |
| `MAIL_USERNAME` | SMTP логін |
| `MAIL_PASSWORD` | SMTP пароль |
| `MAIL_SERVER` | SMTP сервер |
| `CLOUDINARY_NAME` | Cloudinary cloud name |
| `CLOUDINARY_API_KEY` | Cloudinary API key |
| `CLOUDINARY_API_SECRET` | Cloudinary API secret |

### 2. Docker Compose

```bash
docker compose up --build
```

Запускає PostgreSQL, Redis і FastAPI. API доступне на `http://localhost:8000`.

### 3. Локальний запуск

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

> Потрібні запущені PostgreSQL і Redis. Відповідно налаштуй `DATABASE_URL` і `REDIS_URL` у `.env`.

## Ендпоінти

### Аутентифікація

| Метод | URL | Опис |
|---|---|---|
| `POST` | `/auth/signup` | Реєстрація |
| `POST` | `/auth/login` | Вхід (повертає `access_token` + `refresh_token`) |
| `POST` | `/auth/refresh` | Оновлення пари токенів |
| `GET` | `/auth/verify/{token}` | Підтвердження email |
| `POST` | `/auth/request-password-reset` | Запит на скидання пароля (лист на email) |
| `POST` | `/auth/reset-password` | Встановлення нового пароля за токеном |

### Користувач

| Метод | URL | Опис |
|---|---|---|
| `GET` | `/users/me` | Профіль поточного користувача (ліміт 10 запитів/хв) |
| `PATCH` | `/users/avatar` | Оновлення аватара — тільки для **admin** |

### Контакти (потребують авторизації)

| Метод | URL | Опис |
|---|---|---|
| `POST` | `/contacts/` | Створення контакту |
| `GET` | `/contacts/` | Список контактів (фільтри: `name`, `last_name`, `email`) |
| `GET` | `/contacts/birthdays` | Контакти з днями народження в наступні 7 днів |
| `GET` | `/contacts/{id}` | Отримання контакту за ID |
| `PUT` | `/contacts/{id}` | Оновлення контакту |
| `DELETE` | `/contacts/{id}` | Видалення контакту |

Інтерактивна документація Swagger: `http://localhost:8000/docs`

## Тестування

```bash
pytest tests/ --cov=. --cov-report=term-missing
```

Тести використовують SQLite in-memory та мокують Redis, тому запущені сервіси не потрібні.

## Sphinx документація

```bash
pip install sphinx sphinx-autodoc-typehints
cd docs && make html
```

Відкрий `docs/build/html/index.html` у браузері.

## Особливості

- Кожен користувач бачить лише свої контакти
- Паролі зберігаються у хешованому вигляді (bcrypt)
- Поточний користувач кешується в Redis на 15 хвилин
- Ролі: `user` (звичайний) і `admin` (може змінювати аватар)
- Скидання пароля через підписаний JWT-токен на email (діє 1 годину)
- Email верифікація при реєстрації (токен діє 24 години)
- Rate limiting на `/users/me`: 10 запитів на хвилину
