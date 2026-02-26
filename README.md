## README.md (версия 1.0.0)**

---
# TG06 Chatbot — Личный финансовый помощник

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge)
![Aiogram](https://img.shields.io/badge/Aiogram-3.x-0A66C2?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-07405E?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

Личный Telegram‑бот, который помогает пользователю управлять финансами: регистрироваться, получать советы по экономии, смотреть курсы валют и работать с финансовыми данными. 
Построен на **Aiogram 3.x**, использует **SQLite** и поддерживает расширение функционала.

---

## 🚀 Возможности

- **Регистрация пользователя**  
  Сохранение Telegram ID и имени в базе данных.

- **Курсы валют (USD → RUB, USD → EUR, EUR → RUB)**  
  Получение актуальных данных через Open ER API.

- **Советы по экономии**  
  Подбор полезных рекомендаций.

- **Личные финансы**  
  Раздел для будущего расширения (учёт расходов, доходов, статистика).

- **Инлайн‑меню**  
  Удобная навигация через InlineKeyboard.

---
## 📸 Скриншоты работы Telegram‑бота

| Главное меню                        | Учёт финансов                               |
|-------------------------------------|---------------------------------------------|
| ![](./screenshots/start_menu.png)   | ![](./screenshots/financial_accounting.png) |

---

## 📂 Структура проекта

```
TG06-Chatbot-Development/
│ .env
│ .env.example
│ bot.db
│ db.py
│ main.py
│ README.md
│ test_finances.py
│ requirements.txt
│
│
├── handlers/
│   ├── __init__.py
│   ├── currency.py│   
│   ├── fin_advices.py
│   ├── menu.py    
│   └── registration.py  
│
├── keyboards/
│    ├── __init__.py
│    └── inline.py
│
├── states/
│    ├── __init__.py
│    └── finances.py
│
└── screenshots/
     ├── start_menu.png    
     └── financial_accounting.png
```
---

## 🛠 Установка и запуск

### 1. Клонирование проекта

```bash
git clone https://github.com/vladTMA/TG06-Chatbot-Development.git
cd TG06-Chatbot-Development
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Создание файла `.env`

```
TELEGRAM_BOT_TOKEN=ваш_токен_бота
```

### 5. Запуск бота

```bash
python main.py
```
---

## 📜 Лицензия

Проект распространяется под лицензией **MIT**.

---
