import streamlit as st
from pathlib import Path

from backend.database import init_database

from backend.services.word_service import get_user_words

from frontend.components.sidebar import render_sidebar
from frontend.components.study import render_study_tab
from frontend.components.add_word import render_add_word_tab
from frontend.components.delete_word import render_delete_word_tab
from frontend.components.statistics import render_statistics_tab
from frontend.components.schema import render_schema


# ============================================================
# НАСТРОЙКА СТРАНИЦЫ
# ============================================================

st.set_page_config(
    page_title="EnglishCard - Изучение английского",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# ПОДКЛЮЧЕНИЕ CSS
# ============================================================

def load_css():
    """
    Загрузка пользовательских CSS-стилей.
    """

    css_path = (
            Path(__file__).parent
            / "styles"
            / "style.css"
    )

    if css_path.exists():

        with open(css_path, encoding="utf-8") as file:

            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )


# ============================================================
# ИНИЦИАЛИЗАЦИЯ БАЗЫ ДАННЫХ
# ============================================================

@st.cache_resource
def initialize_database():
    """
    Однократная инициализация БД
    в рамках процесса приложения.
    """

    init_database()

    return True


# ============================================================
# ИНИЦИАЛИЗАЦИЯ SESSION STATE
# ============================================================

def init_session_state():
    """
    Инициализация состояния пользовательской сессии.
    """

    defaults = {
        "user_id": None,
        "username": None,
        "current_word": None,
        "options": [],
        "answered": False,
        "answer_correct": False
    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value


# ============================================================
# ГЛАВНАЯ ФУНКЦИЯ
# ============================================================

def main():

    # Загрузка CSS
    load_css()

    # Инициализация состояния
    init_session_state()

    # Инициализация БД
    try:

        initialize_database()

    except Exception:

        st.error(
            "Не удалось подключиться к базе данных PostgreSQL. "
            "Проверьте настройки подключения."
        )

        st.stop()

    # Заголовок приложения
    st.title(
        "📚 EnglishCard — изучай английский с удовольствием!"
    )

    st.divider()

    # Боковая панель
    render_sidebar()

    # Проверка авторизации
    if not st.session_state.user_id:

        st.markdown(
            """
            ## Добро пожаловать в EnglishCard!

            Приложение поможет вам:

            - 📖 Изучать английские слова.
            - ➕ Создавать собственный словарь.
            - 🗑️ Управлять персональными словами.
            - 📊 Отслеживать результаты обучения.

            Для начала работы авторизуйтесь
            через боковую панель.
            """
        )

        st.stop()

    # Получение слов пользователя
    try:

        words = get_user_words(
            st.session_state.user_id
        )

    except Exception:

        st.error(
            "Не удалось загрузить словарь пользователя."
        )

        st.stop()

    # Создание вкладок
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "📖 Изучение",
            "➕ Добавить слово",
            "🗑️ Удалить слово",
            "📊 Статистика",
            "🗄️ Схема БД"
        ]
    )

    # ========================================================
    # ВКЛАДКА 1. ИЗУЧЕНИЕ
    # ========================================================

    with tab1:

        render_study_tab(words)

    # ========================================================
    # ВКЛАДКА 2. ДОБАВЛЕНИЕ СЛОВА
    # ========================================================

    with tab2:

        render_add_word_tab()

    # ========================================================
    # ВКЛАДКА 3. УДАЛЕНИЕ СЛОВА
    # ========================================================

    with tab3:

        render_delete_word_tab(words)

    # ========================================================
    # ВКЛАДКА 4. СТАТИСТИКА
    # ========================================================

    with tab4:

        render_statistics_tab(
            st.session_state.user_id
        )

    # ========================================================
    # ВКЛАДКА 5. СХЕМА БД
    # ========================================================

    with tab5:

        render_schema()


# ============================================================
# ЗАПУСК ПРИЛОЖЕНИЯ
# ============================================================

if __name__ == "__main__":

    main()