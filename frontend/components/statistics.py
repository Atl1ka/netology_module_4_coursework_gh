import streamlit as st
import pandas as pd

from backend.services.statistics_service import (
    get_statistics,
    get_recent_attempts
)


def render_statistics_tab(user_id):
    """
    Отображение статистики обучения.
    """

    st.header("📊 Моя статистика")

    try:

        stats = get_statistics(user_id)

        recent_attempts = get_recent_attempts(
            user_id,
            limit=10
        )

        # Основные показатели
        col1, col2 = st.columns(2)

        col1.metric(
            "Изучено слов",
            stats["studied_words"]
        )

        col2.metric(
            "Всего попыток",
            stats["total_attempts"]
        )

        col3, col4 = st.columns(2)

        col3.metric(
            "Правильных ответов",
            stats["correct_answers"]
        )

        col4.metric(
            "Процент правильных ответов",
            f"{stats['accuracy']}%"
        )

        st.divider()

        # Дополнительная информация
        st.subheader("Последняя активность")

        if stats["last_activity"]:

            st.write(
                stats["last_activity"].strftime(
                    "%d.%m.%Y %H:%M"
                )
            )

        else:

            st.write("Пока нет активности.")

        st.divider()

        # История обучения
        st.subheader("Последние изученные слова")

        if recent_attempts:

            df = pd.DataFrame(recent_attempts)

            df = df.rename(
                columns={
                    "word_id": "ID слова",
                    "word_type": "Тип слова",
                    "correct_answers": "Правильные ответы",
                    "total_attempts": "Всего попыток",
                    "last_reviewed": "Последнее изучение"
                }
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "Вы ещё не изучали слова."
            )

    except Exception:

        st.error(
            "Не удалось получить статистику обучения."
        )