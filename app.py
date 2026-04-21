import streamlit as st

# Page config
st.set_page_config(page_title="Coffee Shop", layout="wide")

# Sidebar navigation
st.sidebar.title("☕ Aman Coffee")
page = st.sidebar.radio("Go to", ["Home", "Menu", "Order"])

# Menu data
menu = {
    "Espresso": 100,
    "Cappuccino": 150,
    "Latte": 180,
    "Cold Coffee": 200
}

# -------- HOME --------
if page == "Home":
    st.title("Welcome to Aman Coffee ☕")
    
    
    st.write("Fresh coffee, made with love ❤️")

# -------- MENU --------
elif page == "Menu":
    st.title("📋 Menu")
    for item, price in menu.items():
        st.write(f"{item} — ₹{price}")

# -------- ORDER --------
elif page == "Order":
    st.title("🛒 Place Your Order")

    name = st.text_input("Your Name")
    item = st.selectbox("Select Drink", list(menu.keys()))
    qty = st.number_input("Quantity", min_value=1, step=1)

    if st.button("Order Now"):
        total = menu[item] * qty
        st.success(f"✅ Order placed! Total = ₹{total}")