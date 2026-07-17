import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("finance.db")

df = pd.read_sql_query("SELECT * FROM expenses", conn)

food = df["food"].sum()
travel = df["travel"].sum()
shopping = df["shopping"].sum()
entertainment = df["entertainment"].sum()
medical = df["medical"].sum()
others = df["others"].sum()

labels = ["Food","Travel","Shopping","Entertainment","Medical","Others"]

values = [food, travel, shopping, entertainment, medical, others]

plt.bar(labels, values)

plt.title("Expense Comparison")

plt.xlabel("Categories")

plt.ylabel("Amount")

plt.show()

conn.close()