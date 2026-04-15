import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Student Dashboard",
    layout="wide",
    page_icon="📊"
)

# ---------------- TITLE ----------------
st.title("📊 Student Management Dashboard")

# ---------------- DATA ----------------
if "df" not in st.session_state:
    st.session_state.df = pd.DataFrame({
        "Name": ["Ali", "Sara", "Ahmed", "Zara"],
        "Marks": [80, 90, 75, 85],
        "Age": [20, 21, 19, 22],
        "City": ["Lahore", "Karachi", "Islamabad", "Faisalabad"]
    })

df = st.session_state.df

# ---------------- SIDEBAR ----------------
st.sidebar.title("📂 Menu")
option = st.sidebar.radio("Go to", ["Home", "Analytics", "Add Student"])

# =====================================================
# 🏠 HOME PAGE
# =====================================================
if option == "Home":
    st.subheader("📋 Student Data Overview")

    # Filter
    city_filter = st.selectbox("Filter by City", ["All"] + list(df["City"].unique()))

    if city_filter != "All":
        filtered_df = df[df["City"] == city_filter]
    else:
        filtered_df = df

    st.dataframe(filtered_df, use_container_width=True)

    # Metrics
    st.subheader("📌 Quick Stats")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Students", len(df))
    col2.metric("Average Marks", round(df["Marks"].mean(), 2))
    col3.metric("Max Marks", df["Marks"].max())

# =====================================================
# 📊 ANALYTICS PAGE
# =====================================================
elif option == "Analytics":
    st.subheader("📈 Analytics Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        st.write("### Marks Distribution")
        st.bar_chart(df.set_index("Name")["Marks"])

    with col2:
        st.write("### Age Distribution")
        st.line_chart(df.set_index("Name")["Age"])

# =====================================================
# ➕ ADD STUDENT PAGE
# =====================================================
elif option == "Add Student":
    st.subheader("➕ Add New Student")

    with st.form("add_form"):
        name = st.text_input("Name")
        marks = st.number_input("Marks", 0, 100)
        age = st.number_input("Age", 10, 30)
        city = st.text_input("City")

        submitted = st.form_submit_button("Add Student")

        if submitted:
            if name and city:
                new_data = pd.DataFrame({
                    "Name": [name],
                    "Marks": [marks],
                    "Age": [age],
                    "City": [city]
                })

                st.session_state.df = pd.concat([df, new_data], ignore_index=True)

                st.success("Student Added Successfully ✅")
                st.rerun()
            else:
                st.warning("Please fill all fields ⚠️")