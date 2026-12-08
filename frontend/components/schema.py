import streamlit as st


def render_schema():
    """
    Отображение структуры базы данных.
    """

    st.header("🗄️ Структура базы данных")

    st.write(
        "База данных приложения: english_card"
    )

    schema = {
        "users": [
            "id — SERIAL PRIMARY KEY",
            "username — VARCHAR(100)",
            "created_at — TIMESTAMP"
        ],

        "common_words": [
            "id — SERIAL PRIMARY KEY",
            "russian_word — VARCHAR(255)",
            "english_word — VARCHAR(255)",
            "created_at — TIMESTAMP"
        ],

        "user_words": [
            "id — SERIAL PRIMARY KEY",
            "user_id — INTEGER REFERENCES users(id)",
            "russian_word — VARCHAR(255)",
            "english_word — VARCHAR(255)",
            "created_at — TIMESTAMP"
        ],

        "learning_stats": [
            "id — SERIAL PRIMARY KEY",
            "user_id — INTEGER REFERENCES users(id)",
            "word_id — INTEGER",
            "word_type — VARCHAR(20)",
            "correct_answers — INTEGER",
            "total_attempts — INTEGER",
            "last_reviewed — TIMESTAMP"
        ]
    }

    for table_name, columns in schema.items():

        with st.expander(
                f"Таблица: {table_name}"
        ):

            for column in columns:

                st.write(f"• {column}")

    st.divider()

    st.subheader("Связи между таблицами")

    st.markdown("""
    ```text
    users
      |
      | 1:N
      |
    user_words

    users
      |
      | 1:N
      |
    learning_stats

    common_words
      |
      | word_id + word_type
      |
    learning_stats
    ```
    """)

    st.info(
        "Связь learning_stats с common_words и user_words "
        "определяется комбинацией word_id и word_type. "
        "Для неё не используется обычный внешний ключ PostgreSQL."
    )