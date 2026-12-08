import os
from pathlib import Path
from dotenv import load_dotenv


# Корневая директория проекта
BASE_DIR = Path(__file__).resolve().parent.parent

# Загрузка переменных окружения
load_dotenv(BASE_DIR / ".env")


# Настройки PostgreSQL
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "database": os.getenv("DB_NAME", "english_card"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD"),
}

# Проверка обязательных параметров
if not DB_CONFIG["password"]:
    raise ValueError(
        "Не задан пароль PostgreSQL. "
        "Проверь файл .env"
    )


# Настройки приложения
APP_NAME = "EnglishCard"