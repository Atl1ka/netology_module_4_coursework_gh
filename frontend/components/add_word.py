import streamlit as st

from backend.services.word_service import add_personal_word


def render_add_word_tab():
    """
    Отображение формы добавления слова.
    """

    st.header("➕ Добавление нового слова")

    st.write(
        "Добавьте новое слово в свой персональный словарь."
    )

    with st.form("add_word_form", clear_on_submit=True):

        russian_word = st.text_input(
            "Слово на русском",
            placeholder="Например, путешествие"
        )

        english_word = st.text_input(
            "Перевод на английском",
            placeholder="Например, travel"
        )

        submitted = st.form_submit_button(
            "Добавить слово",
            use_container_width=True
        )

        if submitted:

            try:

                result = add_personal_word(
                    st.session_state.user_id,
                    russian_word,
                    english_word
                )

                if result:

                    st.success(
                        f"Слово «{russian_word}» "
                        "успешно добавлено!"
                    )

                else:

                    st.warning(
                        "Такое слово уже существует в словаре."
                    )

            except ValueError as error:

                st.error(str(error))

            except Exception:

                st.error(
                    "Не удалось добавить слово. "
                    "Проверьте подключение к базе данных."
                )