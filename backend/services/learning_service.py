import random


def generate_options(correct_word, all_words):
    """
    Генерация четырёх вариантов ответа.

    Один вариант правильный,
    остальные случайные.
    """

    # Получаем все английские переводы
    translations = list({
        word["english_word"]
        for word in all_words
        if word["english_word"] != correct_word
    })

    # Выбираем не более трёх неправильных ответов
    wrong_options = random.sample(
        translations,
        min(3, len(translations))
    )

    # Добавляем правильный ответ
    options = wrong_options + [correct_word]

    # Если слов недостаточно, добавляем заглушки
    counter = 1

    while len(options) < 4:
        placeholder = f"Вариант {counter}"

        if placeholder not in options:
            options.append(placeholder)

        counter += 1

    # Перемешиваем варианты
    random.shuffle(options)

    return options


def get_random_word(all_words):
    """
    Выбор случайного слова для изучения.
    """

    if not all_words:
        return None

    return random.choice(all_words)


def check_answer(selected_answer, correct_answer):
    """
    Проверка ответа пользователя.

    Возвращает True или False.
    """

    if not selected_answer or not correct_answer:
        return False

    return (
            selected_answer.strip().casefold()
            == correct_answer.strip().casefold()
    )