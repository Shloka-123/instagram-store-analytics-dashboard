import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Instagram Store Dashboard",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# CUSTOM STYLE
# -----------------------------
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #f5f6fa;
    color: #222222;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #2d2b55;
}

/* Sidebar text */
section[data-testid="stSidebar"] * {
    color: white !important;
}

/* Buttons */
.stButton>button {
    background-color: #7a5af8;
    color: white;
    border-radius: 8px;
    height: 40px;
    border: none;
}

.stButton>button:hover {
    background-color: #5a3ff0;
}

/* Fix input text */
input {
    color: black !important;
}

/* Fix labels */
label {
    color: #333333 !important;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# LOGIN DETAILS
# -----------------------------
USERNAME = "admin"
PASSWORD = "1234"


# -----------------------------
# LOGIN PAGE
# -----------------------------
def login():

    st.title("📊 Instagram Store Analytics")

    st.write("Login to access the dashboard")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username == USERNAME and password == PASSWORD:

            st.session_state["logged_in"] = True
            st.success("Login successful")

            st.experimental_rerun()

        else:

            st.error("Invalid credentials")


# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():

    products = pd.read_csv("products.csv")
    orders = pd.read_csv("orders.csv")
    instagram = pd.read_csv("instagram.csv")

    merged = pd.merge(orders, products, on="product")

    merged["revenue"] = merged["price"] * merged["quantity"]

    return products, orders, instagram, merged


# -----------------------------
# DASHBOARD
# -----------------------------
def dashboard():

    products, orders, instagram, merged = load_data()

    st.sidebar.title("📊 Navigation")

    page = st.sidebar.radio(
        "Go To",
        [
            "Dashboard",
            "Sales Analytics",
            "Instagram Analytics",
            "Data Tables"
        ]
    )

    st.sidebar.markdown("---")
    st.sidebar.write("Instagram Store Analytics")

    # -----------------------------
    # DASHBOARD
    # -----------------------------
    if page == "Dashboard":

        st.title("Store Performance Dashboard")

        total_revenue = merged["revenue"].sum()
        total_items = orders["quantity"].sum()
        total_orders = len(orders)

        top_product = (
            merged.groupby("product")["quantity"]
            .sum()
            .sort_values(ascending=False)
            .index[0]
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("💰 Revenue", f"₹{total_revenue}")
        col2.metric("🛒 Items Sold", total_items)
        col3.metric("📦 Orders", total_orders)
        col4.metric("🔥 Top Product", top_product)

        st.markdown("---")

        st.subheader("Revenue by Product")

        revenue_data = merged.groupby("product")["revenue"].sum()

        fig, ax = plt.subplots()

        revenue_data.plot(kind="bar", ax=ax)

        ax.set_xlabel("Product")
        ax.set_ylabel("Revenue")

        st.pyplot(fig)

    # -----------------------------
    # SALES ANALYTICS
    # -----------------------------
    elif page == "Sales Analytics":

        st.title("Sales Analytics")

        sales_data = merged.groupby("product")["quantity"].sum()

        fig, ax = plt.subplots()

        sales_data.plot(kind="bar", ax=ax)

        ax.set_xlabel("Product")
        ax.set_ylabel("Quantity Sold")

        st.pyplot(fig)

        st.subheader("Revenue Contribution")

        revenue_data = merged.groupby("product")["revenue"].sum()

        fig2, ax2 = plt.subplots()

        revenue_data.plot(kind="pie", autopct="%1.1f%%", ax=ax2)

        ax2.set_ylabel("")

        st.pyplot(fig2)

    # -----------------------------
    # INSTAGRAM ANALYTICS
    # -----------------------------
    elif page == "Instagram Analytics":

        st.title("Instagram Engagement")

        likes = instagram["likes"].sum()
        comments = instagram["comments"].sum()
        shares = instagram["shares"].sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("👍 Likes", likes)
        col2.metric("💬 Comments", comments)
        col3.metric("🔁 Shares", shares)

        st.markdown("---")

        st.subheader("Engagement Overview")

        fig3, ax3 = plt.subplots()

        instagram.sum().plot(kind="bar", ax=ax3)

        ax3.set_ylabel("Count")

        st.pyplot(fig3)

    # -----------------------------
    # DATA TABLES
    # -----------------------------
    elif page == "Data Tables":

        st.title("Dataset Viewer")

        st.subheader("Products Data")
        st.dataframe(products)

        st.subheader("Orders Data")
        st.dataframe(orders)

        st.subheader("Instagram Data")
        st.dataframe(instagram)


# -----------------------------
# APP FLOW
# -----------------------------
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if st.session_state["logged_in"]:
    dashboard()
else:
    login()