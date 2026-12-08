from backend.repositories import statistics_repository


def update_stats(user_id, word_id, word_type, is_correct):
    """
    Обновление статистики изучения слова.
    """

    if not user_id or not word_id:
        raise ValueError("Не указан пользователь или слово")

    if word_type not in ("common", "personal"):
        raise ValueError("Некорректный тип слова")

    if not isinstance(is_correct, bool):
        raise ValueError("Результат должен быть True или False")

    statistics_repository.update_word_stats(
        user_id,
        word_id,
        word_type,
        is_correct
    )


def get_statistics(user_id):
    """
    Получение общей статистики пользователя.
    """

    if not user_id:
        raise ValueError("Не указан пользователь")

    stats = statistics_repository.get_user_statistics(user_id)

    total_attempts = stats["total_attempts"]
    correct_answers = stats["correct_answers"]

    # Расчёт процента правильных ответов
    if total_attempts > 0:
        accuracy = round(
            correct_answers / total_attempts * 100,
            2
        )
    else:
        accuracy = 0

    return {
        "studied_words": stats["studied_words"],
        "correct_answers": correct_answers,
        "total_attempts": total_attempts,
        "accuracy": accuracy,
        "last_activity": stats["last_activity"]
    }


def get_recent_attempts(user_id, limit=10):
    """
    Получение последних записей статистики.
    """

    if not user_id:
        raise ValueError("Не указан пользователь")

    if not isinstance(limit, int) or not 1 <= limit <= 100:
        raise ValueError("Лимит должен быть от 1 до 100")

    return statistics_repository.get_recent_attempts(
        user_id,
        limit
    )