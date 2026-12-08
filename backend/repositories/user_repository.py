from backend.database import db_connection


def get_user_by_username(username):
    """
    Получение пользователя по имени.
    """

    query = """
        SELECT id, username, created_at
        FROM users
        WHERE LOWER(username) = LOWER(%s);
    """

    with db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(query, (username,))
            result = cursor.fetchone()

            if result is None:
                return None

            return {
                "id": result[0],
                "username": result[1],
                "created_at": result[2]
            }


def create_user(username):
    """
    Создание нового пользователя.
    """

    query = """
        INSERT INTO users (username)
        VALUES (%s)
        RETURNING id, username, created_at;
    """

    with db_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute(query, (username,))
            result = cursor.fetchone()

            return {
                "id": result[0],
                "username": result[1],
                "created_at": result[2]
            }