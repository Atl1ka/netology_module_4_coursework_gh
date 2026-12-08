from backend.repositories import user_repository


def login_user(username):
    """
    Авторизация пользователя.

    Если пользователь существует,
    возвращает его данные.

    Если нет — создаёт нового пользователя.
    """

    if not username or not username.strip():
        raise ValueError("Имя пользователя не может быть пустым")

    username = username.strip()

    if len(username) > 100:
        raise ValueError("Имя пользователя слишком длинное")

    user = user_repository.get_user_by_username(username)

    if user is not None:
        return user

    return user_repository.create_user(username)