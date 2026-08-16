import streamlit as st

# -------------------------------------------------
# Page configuration
# -------------------------------------------------

st.set_page_config(
    page_title="GameHub",
    page_icon="🎮",
    layout="centered"
)


# -------------------------------------------------
# Session state
# -------------------------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# -------------------------------------------------
# LOGIN PAGE
# -------------------------------------------------

if not st.session_state.logged_in:

    # Title
    st.title("GameHub")

    st.subheader("Game Management System")

    st.write(
        "Manage your games, players, tournaments and "
        "gaming activities from one place."
    )

    st.divider()

    # Login section
    st.header("Login")

    username = st.text_input(
        "Username",
        placeholder="Enter your username"
    )

    password = st.text_input(
        "Password",
        type="password",
        placeholder="Enter your password"
    )

    login = st.button(
        "Sign In",
        type="primary",
        use_container_width=True
    )

    if login:

        if username == "admin" and password == "1234":

            st.session_state.logged_in = True

            st.success("Login successful!")
            st.rerun()

        elif username == "" or password == "":

            st.warning(
                "Please enter your username and password."
            )

        else:

            st.error(
                "Invalid username or password."
            )

    st.divider()

    # Demo credentials
    with st.expander("Demo Login Details"):

        st.write("**Username:** admin")
        st.write("**Password:** 1234")


# -------------------------------------------------
# DASHBOARD
# -------------------------------------------------

else:

    st.title("GameHub")

    st.subheader("Admin Dashboard")

    st.success("Welcome back, Admin!")

    st.divider()

    # Dashboard statistics
    st.header("System Overview")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            label="🎮 Games",
            value="25"
        )

    with col2:

        st.metric(
            label="👥 Players",
            value="120"
        )

    with col3:

        st.metric(
            label="🏆 Tournaments",
            value="8"
        )

    st.divider()

    # Features
    st.header("Management Options")

    option1, option2 = st.columns(2)

    with option1:

        with st.container(border=True):

            st.subheader("🎮 Game Library")

            st.write(
                "Add, remove and manage games "
                "in the game library."
            )

            st.button(
                "Manage Games",
                use_container_width=True
            )

    with option2:

        with st.container(border=True):

            st.subheader("👥 Player Management")

            st.write(
                "View and manage registered players "
                "and their information."
            )

            st.button(
                "Manage Players",
                use_container_width=True
            )

    st.write("")

    option3, option4 = st.columns(2)

    with option3:

        with st.container(border=True):

            st.subheader("🏆 Tournaments")

            st.write(
                "Create and manage gaming tournaments."
            )

            st.button(
                "Manage Tournaments",
                use_container_width=True
            )

    with option4:

        with st.container(border=True):

            st.subheader("📊 Reports")

            st.write(
                "View statistics and system reports."
            )

            st.button(
                "View Reports",
                use_container_width=True
            )

    st.divider()

    # Logout
    if st.button(
        "Logout",
        type="secondary",
        use_container_width=True
    ):

        st.session_state.logged_in = False
        st.rerun()