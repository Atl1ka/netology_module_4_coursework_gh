import streamlit as st

from backend.services.word_service import (
    get_user_words,
    delete_personal_word
)


def render_delete_word_tab(words):
    """
    Отображение вкладки удаления слов.
    """

    st.header("🗑️ Удаление персональных слов")

    st.write(
        "Выберите слово, которое хотите удалить."
    )

    # Оставляем только персональные слова
    personal_words = [
        word for word in words
        if word["word_type"] == "personal"
    ]

    if not personal_words:

        st.info(
            "У вас пока нет персональных слов для удаления."
        )

        return

    # Создаём словарь для отображения
    word_options = {
        f"{word['russian_word']} — {word['english_word']} "
        f"(ID: {word['id']})": word["id"]
        for word in personal_words
    }

    with st.form("delete_word_form"):

        selected_word = st.selectbox(
            "Выберите слово",
            options=list(word_options.keys())
        )

        confirm = st.checkbox(
            "Я подтверждаю удаление выбранного слова"
        )

        submitted = st.form_submit_button(
            "Удалить слово",
            use_container_width=True
        )

        if submitted:

            if not confirm:

                st.warning(
                    "Необходимо подтвердить удаление."
                )

            else:

                word_id = word_options[selected_word]

                try:

                    result = delete_personal_word(
                        st.session_state.user_id,
                        word_id
                    )

                    if result:

                        st.success(
                            "Слово успешно удалено!"
                        )

                        st.rerun()

                    else:

                        st.warning(
                            "Не удалось найти выбранное слово."
                        )

                except Exception:

                    st.error(
                        "Ошибка при удалении слова."
                    )