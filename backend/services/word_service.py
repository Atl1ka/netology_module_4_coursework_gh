from backend.repositories import word_repository


def get_user_words(user_id):
    """
    Получение общего и персонального словаря пользователя.
    """

    if not user_id:
        raise ValueError("Не указан пользователь")

    return word_repository.get_all_user_words(user_id)


def add_personal_word(user_id, russian_word, english_word):
    """
    Добавление персонального слова.

    Возвращает True при успешном добавлении.
    """

    if not user_id:
        raise ValueError("Не указан пользователь")

    if not russian_word or not english_word:
        raise ValueError("Необходимо заполнить оба поля")

    russian_word = russian_word.strip()
    english_word = english_word.strip()

    if not russian_word or not english_word:
        raise ValueError("Слова не могут состоять из пробелов")

    if len(russian_word) > 255 or len(english_word) > 255:
        raise ValueError("Длина слова не должна превышать 255 символов")

    # Получаем общий и персональный словарь
    words = word_repository.get_all_user_words(user_id)

    # Проверяем дубликаты
    for word in words:

        same_russian = (
                word["russian_word"].casefold()
                == russian_word.casefold()
        )

        same_english = (
                word["english_word"].casefold()
                == english_word.casefold()
        )

        if same_russian and same_english:
            return False

    # Добавляем новое слово
    word_repository.add_user_word(
        user_id,
        russian_word,
        english_word
    )

    return True


def delete_personal_word(user_id, word_id):
    """
    Удаление персонального слова пользователя.
    """

    if not user_id or not word_id:
        return False

    return word_repository.delete_user_word(
        user_id,
        word_id
    )