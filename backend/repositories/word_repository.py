from backend.database import db_connection


def get_common_words():
    """
    Получение всех слов общего словаря.
    """

    query = """
        SELECT id, russian_word, english_word
        FROM common_words
        ORDER BY russian_word;
    """

    with db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(query)
            rows = cursor.fetchall()

            return [
                {
                    "id": row[0],
                    "russian_word": row[1],
                    "english_word": row[2],
                    "word_type": "common"
                }
                for row in rows
            ]


def get_user_words(user_id):
    """
    Получение персональных слов пользователя.
    """

    query = """
        SELECT id, russian_word, english_word
        FROM user_words
        WHERE user_id = %s
        ORDER BY russian_word;
    """

    with db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(query, (user_id,))
            rows = cursor.fetchall()

            return [
                {
                    "id": row[0],
                    "russian_word": row[1],
                    "english_word": row[2],
                    "word_type": "personal"
                }
                for row in rows
            ]


def get_all_user_words(user_id):
    """
    Получение общего и персонального словаря.
    """

    common_words = get_common_words()
    personal_words = get_user_words(user_id)

    return common_words + personal_words


def add_user_word(user_id, russian_word, english_word):
    """
    Добавление персонального слова.
    """

    query = """
        INSERT INTO user_words (
            user_id,
            russian_word,
            english_word
        )
        VALUES (%s, %s, %s)
        RETURNING id;
    """

    with db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(
                query,
                (user_id, russian_word, english_word)
            )

            return cursor.fetchone()[0]


def delete_user_word(user_id, word_id):
    """
    Удаление персонального слова
    и его статистики.
    """

    with db_connection() as connection:
        with connection.cursor() as cursor:

            # Сначала удаляем статистику
            cursor.execute(
                """
                DELETE FROM learning_stats
                WHERE user_id = %s
                  AND word_id = %s
                  AND word_type = 'personal';
                """,
                (user_id, word_id)
            )

            # Удаляем само слово
            cursor.execute(
                """
                DELETE FROM user_words
                WHERE id = %s AND user_id = %s
                RETURNING id;
                """,
                (word_id, user_id)
            )

            return cursor.fetchone() is not None