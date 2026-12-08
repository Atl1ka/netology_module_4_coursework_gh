import streamlit as st

from backend.services.learning_service import (
    get_random_word,
    generate_options,
    check_answer
)

from backend.services.statistics_service import update_stats


def init_study_state():
    """
    Инициализация состояния обучения.
    """

    if "current_word" not in st.session_state:
        st.session_state.current_word = None

    if "options" not in st.session_state:
        st.session_state.options = []

    if "answered" not in st.session_state:
        st.session_state.answered = False

    if "answer_correct" not in st.session_state:
        st.session_state.answer_correct = False


def next_word(words):
    """
    Выбор следующего слова.
    """

    if not words:
        st.warning("В словаре пока нет слов.")
        return

    st.session_state.current_word = get_random_word(words)

    st.session_state.options = generate_options(
        st.session_state.current_word["english_word"],
        words
    )

    st.session_state.answered = False
    st.session_state.answer_correct = False


def submit_answer(selected_answer):
    """
    Обработка ответа пользователя.
    """

    current_word = st.session_state.current_word

    if current_word is None:
        return

    correct_answer = current_word["english_word"]

    is_correct = check_answer(
        selected_answer,
        correct_answer
    )

    # Сохраняем результат в БД
    update_stats(
        st.session_state.user_id,
        current_word["id"],
        current_word["word_type"],
        is_correct
    )

    st.session_state.answered = True
    st.session_state.answer_correct = is_correct


def render_study_tab(words):
    """
    Отображение вкладки изучения слов.
    """

    st.header("📖 Изучение английского")

    st.write(
        "Выберите правильный перевод предложенного слова."
    )

    if not words:
        st.info("Словарь пуст. Добавьте слова для обучения.")
        return

    init_study_state()

    # Если слово ещё не выбрано
    if st.session_state.current_word is None:
        next_word(words)

    current_word = st.session_state.current_word

    # Если слово было удалено или изменилось содержимое словаря
    if not any(
            word["id"] == current_word["id"]
            and word["word_type"] == current_word["word_type"]
            for word in words
    ):
        next_word(words)
        current_word = st.session_state.current_word

    st.divider()

    st.markdown(
        "<h2 style='text-align: center;'>"
        f"{current_word['russian_word']}"
        "</h2>",
        unsafe_allow_html=True
    )

    st.caption(
        "Выберите английский перевод:"
    )

    # Формируем две колонки
    col1, col2 = st.columns(2)

    for index, option in enumerate(
            st.session_state.options
    ):

        column = col1 if index % 2 == 0 else col2

        with column:

            if st.button(
                    option,
                    key=f"answer_{index}",
                    use_container_width=True,
                    disabled=st.session_state.answered
            ):

                try:
                    submit_answer(option)
                    st.rerun()

                except Exception:
                    st.error(
                        "Не удалось сохранить результат ответа."
                    )
                    raise

    # Отображение результата
    if st.session_state.answered:

        if st.session_state.answer_correct:

            st.success("Правильно! Отличная работа!")

        else:

            st.error(
                f"Неправильно. Правильный ответ: "
                f"{current_word['english_word']}"
            )

        st.divider()

        if st.button(
                "Следующее слово ➡️",
                use_container_width=True
        ):

            next_word(words)
            st.rerun()