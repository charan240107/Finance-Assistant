import matplotlib.pyplot as plt
import os
import pandas as pd
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# =========================
# Default Page -> Login
# =========================
@app.route("/")
def main():
    return redirect("/login")


# =========================
# Finance Calculator
# =========================
@app.route("/home", methods=["GET", "POST"])
def home():

    total = None
    balance = None
    saving = None

    suggestion = None

    food_percent = None
    travel_percent = None
    shopping_percent = None
    entertainment_percent = None
    medical_percent = None
    others_percent = None

    extra_saving = None
    yearly_saving = None

    if request.method == "POST":

        income = float(request.form["income"])
        food = float(request.form["food"])
        travel = float(request.form["travel"])
        shopping = float(request.form["shopping"])
        entertainment = float(request.form["entertainment"])
        medical = float(request.form["medical"])
        others = float(request.form["others"])

        total = food + travel + shopping + entertainment + medical + others

        balance = income - total

        saving = balance * 0.3

        # Phase 12 What-If Savings
        extra_saving = shopping * 0.5
        yearly_saving = extra_saving * 12

        # Expense Percentages
        food_percent = round((food / total) * 100, 2)
        travel_percent = round((travel / total) * 100, 2)
        shopping_percent = round((shopping / total) * 100, 2)
        entertainment_percent = round((entertainment / total) * 100, 2)
        medical_percent = round((medical / total) * 100, 2)
        others_percent = round((others / total) * 100, 2)

        # AI Spending Analysis
        highest = max(
            food,
            travel,
            shopping,
            entertainment,
            medical,
            others
        )

        if highest == shopping:
            suggestion = "🛍 Shopping is your highest expense category."

        elif highest == food:
            suggestion = "🍔 Food is your highest expense category."

        elif highest == travel:
            suggestion = "🚌 Travel is your highest expense category."

        elif highest == entertainment:
            suggestion = "🎬 Entertainment is your highest expense category."

        elif highest == medical:
            suggestion = "🏥 Medical expenses are highest this month."

        else:
            suggestion = "✅ Your spending pattern looks balanced."

        conn = sqlite3.connect("finance.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO expenses
        (income, food, travel, shopping, entertainment, medical, others, total, balance, saving)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            income,
            food,
            travel,
            shopping,
            entertainment,
            medical,
            others,
            total,
            balance,
            saving
        ))

        conn.commit()
        conn.close()

    return render_template(
        "index.html",
        total=total,
        balance=balance,
        saving=saving,
        suggestion=suggestion,
        food_percent=food_percent,
        travel_percent=travel_percent,
        shopping_percent=shopping_percent,
        entertainment_percent=entertainment_percent,
        medical_percent=medical_percent,
        others_percent=others_percent,
        extra_saving=extra_saving,
        yearly_saving=yearly_saving
    )
# =========================
# History Page
# =========================
@app.route("/history")
def history():

    conn = sqlite3.connect("finance.db")

    df = pd.read_sql_query(
        "SELECT * FROM expenses",
        conn
    )

    data = df.to_dict(orient="records")

    conn.close()

    return render_template(
        "history.html",
        data=data
    )


# =========================
# Dashboard Page
# =========================
@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("finance.db")

    df = pd.read_sql_query(
        "SELECT * FROM expenses",
        conn
    )

    total_income = df["income"].sum()
    total_expense = df["total"].sum()
    total_saving = df["saving"].sum()
    count = len(df)

    # AI Suggestion

    if total_expense > total_income * 0.8:
        suggestion = "⚠️ Your expenses are very high. Try reducing unnecessary spending."

    elif total_saving > total_income * 0.3:
        suggestion = "✅ Excellent savings habit! Keep it up."

    else:
        suggestion = "💡 Try reducing shopping and entertainment expenses."

    # BAR CHART

    labels = ["Income", "Expenses", "Savings"]
    values = [total_income, total_expense, total_saving]

    plt.figure(figsize=(6, 4))
    plt.bar(labels, values)

    plt.title("Finance Overview")
    plt.ylabel("Amount (₹)")

    plt.savefig("static/chart.png")

    plt.close()

    # PIE CHART

    plt.figure(figsize=(5, 5))

    sizes = [total_expense, total_saving]

    pie_labels = ["Expenses", "Savings"]

    plt.pie(
        sizes,
        labels=pie_labels,
        autopct="%1.1f%%"
    )

    plt.title("Expense vs Savings")

    plt.savefig("static/piechart.png")

    plt.close()

    conn.close()

    return render_template(
        "dashboard.html",
        total_income=total_income,
        total_expense=total_expense,
        total_saving=total_saving,
        count=count,
        suggestion=suggestion
    )

# =========================
# Register Page
# =========================
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("finance.db")
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users(username, password) VALUES(?, ?)",
                (username, password)
            )

            conn.commit()

        except:
            return "Username already exists!"

        finally:
            conn.close()

        return redirect("/login")

    return render_template("register.html")


# =========================
# Login Page
# =========================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("finance.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            return redirect("/home")
        else:
            return "Invalid Username or Password"

    return render_template("login.html")
# =========================
# AI Chatbot Page
# =========================
@app.route("/chatbot", methods=["GET", "POST"])
def chatbot():

    response = ""

    if request.method == "POST":

        user_message = request.form["message"].lower()

        if "save money" in user_message:
            response = "💰 Try reducing shopping and entertainment expenses."

        elif "investment" in user_message:
            response = "📈 Consider SIPs, Mutual Funds, or Fixed Deposits."

        elif "budget" in user_message:
            response = "📊 Follow the 50-30-20 budgeting rule."

        elif "loan" in user_message:
            response = "🏦 Avoid taking loans unless absolutely necessary."

        elif "expense" in user_message:
            response = "📝 Track your expenses regularly to improve savings."

        else:
            response = "🤖 Sorry, I don't understand. Try asking about savings, budget, investments, or expenses."

    return render_template(
        "chatbot.html",
        response=response
    )


if __name__ == "__main__":
    app.run(debug=True)