import streamlit as st

st.set_page_config(page_title="Expense Tracker", layout="centered")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.title("Expense Tracker")

with st.form("expense_form"):
    title = st.text_input("Title")
    amount = st.number_input("Amount", min_value=0.0, format="%.2f")
    category = st.selectbox("Category", ["Food", "Rent", "Transport", "Utilities", "Other"])
    submitted = st.form_submit_button("Add Expense")

if submitted:
    if title.strip() == "":
        st.warning("Please enter a title for the expense.")
    else:
        st.session_state.expenses.append(
            {"title": title, "amount": float(amount), "category": category}
        )
        st.success("Expense added.")

if st.session_state.expenses:
    total = sum(item["amount"] for item in st.session_state.expenses)
    st.metric("Total Expenses", f"${total:,.2f}")
    st.table(st.session_state.expenses)
else:
    st.info("No expenses recorded yet.")
