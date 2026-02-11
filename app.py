import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from database import *

create_tables()

st.title("💰 Smart Expense Tracker")

menu = ["Add Expense", "View Analytics"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Add Expense":

    st.subheader("Add New Expense")

    amount = st.number_input("Amount", min_value=0.0)
    category = st.selectbox("Category",
        ["Food","Travel","Rent","Shopping","Bills","Other"])
    note = st.text_input("Note")
    date = st.date_input("Date")

    if st.button("Add"):
        add_expense(amount, category, note, str(date))
        st.success("Expense Added!")

elif choice == "View Analytics":

    data = get_expenses()
    df = pd.DataFrame(data, columns=["ID", "Amount", "Category", "Note", "Date"])

    st.subheader("All Expenses")
    st.dataframe(df)

    # Delete Expense
    delete_id = st.number_input("Enter ID to Delete", min_value=0)
    if st.button("Delete"):
        delete_expense(delete_id)
        st.success("Deleted Successfully!")
        st.rerun()

    total = df["Amount"].sum()
    st.info(f"Total Spent: ₹{total}")

    # Budget Alert
    budget = st.number_input("Set Monthly Budget", min_value=0.0)
    if total > budget and budget != 0:
        st.warning("⚠ Budget Exceeded!")

    # Category Pie Chart
    st.subheader("Category Distribution")
    if not df.empty:
        fig, ax = plt.subplots()
        df.groupby("Category")["Amount"].sum().plot(kind="pie", autopct='%1.1f%%', ax=ax)
        st.pyplot(fig)
        # Monthly Bar Chart
        st.subheader("Monthly Spending")

        df["Date"] = pd.to_datetime(df["Date"])
        df["Month"] = df["Date"].dt.to_period("M").astype(str)
        if not df.empty:
            monthly = df.groupby("Month")["Amount"].sum()

            fig2, ax2 = plt.subplots()
            monthly.plot(kind="bar", ax=ax2)
            st.pyplot(fig2)

    else:
        st.info("No Expenses to display!")

    # CSV Export
    csv = df.to_csv(index=False)
    st.download_button("Download CSV", csv, "expenses.csv")
