from backend.database import db_connection


def update_word_stats(
        user_id,
        word_id,
        word_type,
        is_correct
):
    """
    Добавление или обновление статистики слова.
    """

    query = """
        INSERT INTO learning_stats (
            user_id,
            word_id,
            word_type,
            correct_answers,
            total_attempts,
            last_reviewed
        )
        VALUES (
            %s,
            %s,
            %s,
            %s,
            1,
            CURRENT_TIMESTAMP
        )
        ON CONFLICT (user_id, word_id, word_type)
        DO UPDATE SET
            correct_answers =
                learning_stats.correct_answers + EXCLUDED.correct_answers,
            total_attempts =
                learning_stats.total_attempts + 1,
            last_reviewed = CURRENT_TIMESTAMP;
    """

    correct_value = 1 if is_correct else 0

    with db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(
                query,
                (
                    user_id,
                    word_id,
                    word_type,
                    correct_value
                )
            )


def get_user_statistics(user_id):
    """
    Получение общей статистики пользователя.
    """

    query = """
        SELECT
            COUNT(*) AS studied_words,
            COALESCE(SUM(correct_answers), 0) AS correct_answers,
            COALESCE(SUM(total_attempts), 0) AS total_attempts,
            MAX(last_reviewed) AS last_activity
        FROM learning_stats
        WHERE user_id = %s;
    """

    with db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(query, (user_id,))
            row = cursor.fetchone()

            return {
                "studied_words": row[0],
                "correct_answers": row[1],
                "total_attempts": row[2],
                "last_activity": row[3]
            }


def get_recent_attempts(user_id, limit=10):
    """
    Получение последних изученных слов
    с результатами обучения.
    """

    query = """
        SELECT
            word_id,
            word_type,
            correct_answers,
            total_attempts,
            last_reviewed
        FROM learning_stats
        WHERE user_id = %s
        ORDER BY last_reviewed DESC
        LIMIT %s;
    """

    with db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(query, (user_id, limit))
            rows = cursor.fetchall()

            return [
                {
                    "word_id": row[0],
                    "word_type": row[1],
                    "correct_answers": row[2],
                    "total_attempts": row[3],
                    "last_reviewed": row[4]
                }
                for row in rows
            ]