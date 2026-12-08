import psycopg2
import logging
from contextlib import contextmanager

from backend.config import DB_CONFIG


logger = logging.getLogger(__name__)


def get_db_connection():
    """
    Создание подключения к PostgreSQL.
    """
    try:
        connection = psycopg2.connect(**DB_CONFIG)
        return connection

    except psycopg2.Error:
        logger.exception("Ошибка подключения к PostgreSQL")
        raise


@contextmanager
def db_connection():
    """
    Контекстный менеджер для работы с БД.

    Автоматически:
    - открывает подключение;
    - фиксирует транзакцию при успехе;
    - выполняет rollback при ошибке;
    - закрывает подключение.
    """
    connection = get_db_connection()

    try:
        with connection:
            yield connection

    finally:
        connection.close()


def init_database():
    """
    Создание таблиц базы данных
    и заполнение общего словаря.
    """

    create_tables_query = """
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username VARCHAR(100) NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS common_words (
            id SERIAL PRIMARY KEY,
            russian_word VARCHAR(255) NOT NULL,
            english_word VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE (russian_word, english_word)
        );

        CREATE TABLE IF NOT EXISTS user_words (
            id SERIAL PRIMARY KEY,
            user_id INTEGER NOT NULL
                REFERENCES users(id) ON DELETE CASCADE,
            russian_word VARCHAR(255) NOT NULL,
            english_word VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS learning_stats (
            id SERIAL PRIMARY KEY,
            user_id INTEGER NOT NULL
                REFERENCES users(id) ON DELETE CASCADE,
            word_id INTEGER NOT NULL,
            word_type VARCHAR(20) NOT NULL
                CHECK (word_type IN ('common', 'personal')),
            correct_answers INTEGER DEFAULT 0,
            total_attempts INTEGER DEFAULT 0,
            last_reviewed TIMESTAMP,
            UNIQUE (user_id, word_id, word_type),
            CHECK (correct_answers >= 0),
            CHECK (total_attempts >= correct_answers)
        );

        CREATE INDEX IF NOT EXISTS idx_user_words_user_id
            ON user_words(user_id);

        CREATE INDEX IF NOT EXISTS idx_learning_stats_user_id
            ON learning_stats(user_id);
        
        CREATE UNIQUE INDEX IF NOT EXISTS
                idx_user_words_unique_pair
            ON user_words (
                user_id,
                LOWER(russian_word),
                LOWER(english_word)
            );
    """

    initial_words = [
        ("красный", "red"),
        ("синий", "blue"),
        ("зелёный", "green"),
        ("дом", "house"),
        ("книга", "book"),
        ("вода", "water"),
        ("солнце", "sun"),
        ("кошка", "cat"),
        ("собака", "dog"),
        ("машина", "car"),
        ("яблоко", "apple"),
        ("стол", "table"),
        ("окно", "window"),
        ("друг", "friend"),
        ("работа", "work"),
    ]

    insert_words_query = """
        INSERT INTO common_words (russian_word, english_word)
        VALUES (%s, %s)
        ON CONFLICT (russian_word, english_word) DO NOTHING;
    """

    try:
        with db_connection() as connection:

            with connection.cursor() as cursor:

                cursor.execute(create_tables_query)

                cursor.executemany(
                    insert_words_query,
                    initial_words
                )

        logger.info("База данных успешно инициализирована")

    except psycopg2.Error:
        logger.exception("Ошибка инициализации базы данных")
        raise