# src/charts.py

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st


# Load dataset
def load_df():
    return pd.read_csv("data/sme_finance.csv")


# Calculate Q1 rows
def get_q1_df():
    df = load_df()
    return df[df["Month"].isin(["Jan-23", "Feb-23", "Mar-23"])]



# ------------------ CHART 1: SALES TREND ------------------
def plot_sales_q1():
    df = get_q1_df()

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(df["Month"], df["Sales (INR)"], marker="o")
    ax.set_title("Q1 Sales Trend")
    ax.set_ylabel("Sales (₹)")
    ax.set_xlabel("Month")

    st.pyplot(fig)


# ------------------ CHART 2: EXPENSE TREND ------------------
def plot_expenses_q1():
    df = get_q1_df()

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(df["Month"], df["Expenses (INR)"], marker="o")
    ax.set_title("Q1 Expense Trend")
    ax.set_ylabel("Expenses (₹)")
    ax.set_xlabel("Month")

    st.pyplot(fig)


# ------------------ CHART 3: PROFIT TREND ------------------
def plot_profit_q1():
    df = get_q1_df()
    df["Profit"] = df["Sales (INR)"] - df["Expenses (INR)"]

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(df["Month"], df["Profit"], marker="o")
    ax.set_title("Q1 Profit Trend")
    ax.set_ylabel("Profit (₹)")
    ax.set_xlabel("Month")

    st.pyplot(fig)
