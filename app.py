import streamlit as st
import matplotlib.pyplot as plt

# PAGE CONFIG
st.set_page_config(
    page_title="EcoTrack",
    page_icon="🌍",
    layout="wide"
)

# SESSION STATE
if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "results" not in st.session_state:
    st.session_state.results = None

if "username" not in st.session_state:
    st.session_state.username = ""

# CUSTOM CSS
st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #d4fc79,
        #96e6a1,
        #c2e9fb,
        #e0c3fc
    );
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
}

.title {
    text-align: center;
    font-size: 55px;
    font-weight: 900;
    color: #087f5b;
    text-shadow: 2px 2px 5px #ffffff;
}

.subtitle {
    text-align: center;
    color: #34495e;
    font-size: 20px;
}

[data-testid="stForm"] {
    background: rgba(255,255,255,0.88);
    padding: 30px;
    border-radius: 25px;
    border: 2px solid #a8e6cf;
    box-shadow: 0 8px 25px #087f5b30;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(
        90deg,
        #00b894,
        #00cec9,
        #6c5ce7
    );
    color: white;
    border: none;
    border-radius: 15px;
    height: 50px;
    font-weight: bold;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    background: #087f5b;
    color: white;
    border: 2px solid white;
}

[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0 5px 15px #00000015;
}

h1, h2, h3 {
    color: #087f5b;
}

input {
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)
# HEADER
st.markdown(
    '<div class="title">🌍 EcoTrack</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Your Personal Carbon Footprint System</div>',
    unsafe_allow_html=True
)

st.write("")


# LOGIN / REGISTER
if not st.session_state.logged_in:

    st.markdown(
        '<div class="card"><h3>🌿 Welcome to EcoTrack</h3>'
        '<p>Protect Nature, Reduce Carbon Emissions!</p></div>',
        unsafe_allow_html=True
    )

    st.write("")

    choice = st.radio(
        "Select Option",
        ["Login", "Register"],
        horizontal=True
    )

    if choice == "Register":

        st.subheader("📝 Create New Account")

        with st.form("register_form"):

            name = st.text_input("Full Name")
            username = st.text_input("Username")
            password = st.text_input(
                "Password", type="password"
            )
            confirm = st.text_input(
                "Confirm Password", type="password"
            )

            register = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )

            if register:

                if not name or not username or not password:
                    st.error("Please fill all fields.")

                elif username in st.session_state.users:
                    st.error("Username already exists.")

                elif password != confirm:
                    st.error("Passwords do not match.")

                else:
                    st.session_state.users[username] = {
                        "name": name,
                        "password": password
                    }

                    st.success(
                        "Account created successfully! "
                        "Now select Login."
                    )

    else:

        st.subheader("🔐 User Login")

        with st.form("login_form"):

            username = st.text_input("Username")
            password = st.text_input(
                "Password", type="password"
            )

            login = st.form_submit_button(
                "Login",
                use_container_width=True
            )

            if login:

                user = st.session_state.users.get(username)

                if user and user["password"] == password:

                    st.session_state.logged_in = True
                    st.session_state.username = username

                    st.success("Login Successful!")
                    st.rerun()

                else:
                    st.error(
                        "Invalid username or password."
                    )


# MAIN WEBSITE
else:

    username = st.session_state.username
    user = st.session_state.users[username]

    st.sidebar.title("🌍 EcoTrack")

    st.sidebar.success(
        "Welcome, " + user["name"]
    )

    page = st.sidebar.radio(
        "Navigation",
        [
            "🏠 Home",
            "📝 Carbon Calculator",
            "📊 Dashboard",
            "🌿 Eco Tips"
        ]
    )

    if st.sidebar.button("🚪 Logout"):

        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()


    # HOME PAGE
    if page == "🏠 Home":

        st.title("🌿 Welcome to EcoTrack")

        st.write(
            "Understand your carbon footprint "
            "and build a greener future."
        )

        st.image(
            "https://images.unsplash.com/photo-1441974231531-c6227db76b6e",
            use_container_width=True
        )

        st.subheader("🌎 Protect Our Planet")

        col1, col2, col3 = st.columns(3)

        col1.metric("🌱 Mission", "Go Green")
        col2.metric("⚡ Focus", "Save Energy")
        col3.metric("💧 Goal", "Save Water")

        st.info(
            "Small changes today create a better "
            "environment tomorrow!"
        )


    # CARBON CALCULATOR
    elif page == "📝 Carbon Calculator":

        st.title("📝 Carbon Footprint Calculator")

        with st.form("carbon_form"):

            col1, col2 = st.columns(2)

            with col1:

                electricity = st.number_input(
                    "⚡ Monthly Electricity (kWh)",
                    min_value=0.0,
                    value=100.0
                )

                distance = st.number_input(
                    "🚗 Daily Travel Distance (km)",
                    min_value=0.0,
                    value=10.0
                )

                vehicle = st.selectbox(
                    "🚘 Transport Type",
                    [
                        "Bike",
                        "Car",
                        "Bus",
                        "Electric Vehicle"
                    ]
                )

            with col2:

                water = st.number_input(
                    "💧 Daily Water Usage (litres)",
                    min_value=0.0,
                    value=100.0
                )

                food = st.selectbox(
                    "🥗 Food Habit",
                    [
                        "Vegetarian",
                        "Mixed Diet",
                        "Non-Vegetarian"
                    ]
                )

                days = st.slider(
                    "📅 Days per Month",
                    1, 31, 30
                )

            calculate = st.form_submit_button(
                "🌍 Calculate Carbon Footprint",
                use_container_width=True
            )

        if calculate:

            electricity_emission = electricity * 0.70

            transport_factors = {
                "Bike": 0.04,
                "Car": 0.15,
                "Bus": 0.08,
                "Electric Vehicle": 0.05
            }

            food_factors = {
                "Vegetarian": 1.5,
                "Mixed Diet": 2.5,
                "Non-Vegetarian": 3.5
            }

            transport_emission = (
                distance * days *
                transport_factors[vehicle]
            )

            water_emission = water * days * 0.0003

            food_emission = food_factors[food] * days

            total = (
                electricity_emission
                + transport_emission
                + water_emission
                + food_emission
            )

            st.session_state.results = {
                "Electricity": electricity_emission,
                "Transport": transport_emission,
                "Water": water_emission,
                "Food": food_emission,
                "Total": total,
                "Days": days,
                "Food Habit": food
            }

            st.success(
                "Carbon footprint calculated successfully!"
            )


    # DASHBOARD
    elif page == "📊 Dashboard":

        st.title("📊 Carbon Dashboard")

        if st.session_state.results is None:

            st.warning(
                "Please calculate your carbon footprint first."
            )

        else:

            result = st.session_state.results

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "🌍 Monthly Footprint",
                f"{result['Total']:.2f} kg CO₂e"
            )

            col2.metric(
                "📅 Daily Average",
                f"{result['Total']/result['Days']:.2f} kg CO₂e"
            )

            col3.metric(
                "🌱 Categories",
                "4 Activities"
            )

            st.divider()

            left, right = st.columns(2)

            labels = [
                "Electricity",
                "Transport",
                "Water",
                "Food"
            ]

            values = [
                result["Electricity"],
                result["Transport"],
                result["Water"],
                result["Food"]
            ]

            with left:

                st.subheader("🍃 Pie Chart")

                fig, ax = plt.subplots()

                ax.pie(
                    values,
                    labels=labels,
                    autopct="%1.1f%%",
                    startangle=90,
                    colors=[
                        "#3498db",
                        "#e74c3c",
                        "#2ecc71",
                        "#f39c12"
                    ]
                )

                ax.set_title("Emission Distribution")

                st.pyplot(fig)
                plt.close(fig)

            with right:

                st.subheader("📈 Bar Chart")

                fig, ax = plt.subplots()

                ax.bar(
                    labels,
                    values,
                    color=[
                        "#3498db",
                        "#e74c3c",
                        "#2ecc71",
                        "#f39c12"
                    ]
                )

                ax.set_ylabel("CO₂e Emissions (kg)")
                ax.set_title("Category Comparison")

                plt.xticks(rotation=20)

                st.pyplot(fig)
                plt.close(fig)

            st.divider()

            st.subheader("📥 Download Report")

            report = f"""
EcoTrack Carbon Footprint Report

User: {user['name']}

Electricity: {result['Electricity']:.2f} kg CO2e
Transport: {result['Transport']:.2f} kg CO2e
Water: {result['Water']:.2f} kg CO2e
Food: {result['Food']:.2f} kg CO2e

Total: {result['Total']:.2f} kg CO2e
"""

            st.download_button(
                "Download My Report",
                data=report,
                file_name="EcoTrack_Report.txt",
                mime="text/plain"
            )


    # ECO TIPS
    elif page == "🌿 Eco Tips":

        st.title("🌿 Green Lifestyle Tips")

        tips = [
            "⚡ Switch off unused electrical appliances.",
            "💧 Save water whenever possible.",
            "🚲 Walk or cycle for short distances.",
            "🌳 Plant more trees.",
            "♻️ Reuse and recycle materials.",
            "🥗 Include more plant-based meals.",
            "🚌 Use public transportation."
        ]

        for tip in tips:
            st.success(tip)


# FOOTER
st.divider()

st.markdown("""
<div style="text-align:center;color:#087f5b">
<h4>🌍 EcoTrack - Carbon Footprint System</h4>
<p>Built with Python & Streamlit</p>
<p>Go Green, Live Clean 🌿</p>
</div>
""", unsafe_allow_html=True)