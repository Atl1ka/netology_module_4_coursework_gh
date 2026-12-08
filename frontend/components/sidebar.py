import streamlit as st

from backend.services.auth_service import login_user


def render_sidebar():
    """
    Отображение боковой панели
    и авторизация пользователя.
    """

    with st.sidebar:

        st.title("📚 EnglishCard")

        st.divider()

        # Если пользователь не авторизован
        if not st.session_state.user_id:

            st.subheader("Авторизация")

            with st.form("login_form"):

                username = st.text_input(
                    "Введите имя пользователя",
                    max_chars=100
                )

                submitted = st.form_submit_button(
                    "Войти",
                    use_container_width=True
                )

                if submitted:

                    try:
                        user = login_user(username)

                        st.session_state.user_id = user["id"]
                        st.session_state.username = user["username"]

                        # Сбрасываем состояние обучения
                        st.session_state.current_word = None
                        st.session_state.options = []
                        st.session_state.answered = False

                        st.rerun()

                    except ValueError as error:
                        st.error(str(error))

                    except Exception:
                        st.error(
                            "Не удалось выполнить авторизацию. "
                            "Попробуйте позже."
                        )

        else:

            st.success(
                f"Привет, {st.session_state.username}!"
            )

            st.caption("Вы успешно вошли в приложение.")

            if st.button(
                    "Выйти",
                    use_container_width=True
            ):

                st.session_state.user_id = None
                st.session_state.username = None

                st.session_state.current_word = None
                st.session_state.options = []
                st.session_state.answered = False

                st.rerun()

        st.divider()

        st.caption(
            "EnglishCard — изучай английский "
            "с удовольствием!"
        )