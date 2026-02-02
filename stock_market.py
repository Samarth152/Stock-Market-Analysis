# =============================================
# SMART STOCK MARKET ANALYSIS & PREDICTION SYSTEM
# =============================================
# Resume-Ready Professional Project
# Language: Python | GUI: Tkinter | ML: Scikit-Learn
# Platform: VS Code on macOS

import tkinter as tk
from tkinter import messagebox
import yfinance as yf
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression

# ================================
# APP THEME & COLORS
# ================================

BG_COLOR = "#0f172a"        # Dark blue
CARD_COLOR = "#111827"      # Dark card
BTN_COLOR = "#2563eb"       # Blue
BTN_HOVER = "#1d4ed8"
TEXT_COLOR = "#f5f2f5"      # Light text
ACCENT = "#22c55e"          # Green

# ================================
# MAIN WINDOW
# ================================

root = tk.Tk()
root.title("Stock Market Analysis System")
root.geometry("460x620")
root.configure(bg=BG_COLOR)
root.resizable(False, False)

# ================================
# FUNCTIONS
# ================================

def analyze_stock():
    symbol = entry_symbol.get().upper()
    if symbol == "":
        messagebox.showerror("Error", "Please enter a stock symbol")
        return
    try:
        data = yf.download(symbol, period="1y")
        if data.empty:
            raise Exception

        data['MA20'] = data['Close'].rolling(20).mean()
        data['MA50'] = data['Close'].rolling(50).mean()

        plt.figure()
        plt.plot(data['Close'], label='Close Price')
        plt.plot(data['MA20'], label='20-Day MA')
        plt.plot(data['MA50'], label='50-Day MA')
        plt.title(f"{symbol} Stock Trend Analysis")
        plt.xlabel("Date")
        plt.ylabel("Price")
        plt.legend()
        plt.show()
    except:
        messagebox.showerror("Error", "Invalid stock symbol or network issue")


def predict_price():
    symbol = entry_symbol.get().upper()
    if symbol == "":
        messagebox.showerror("Error", "Enter stock symbol first")
        return

    data = yf.download(symbol, period="6mo")
    data['Day'] = np.arange(len(data))

    X = data[['Day']]
    y = data['Close']

    model = LinearRegression()
    model.fit(X, y)

    prediction = model.predict([[len(data)]])[0]
    messagebox.showinfo("Prediction",
                        f"Predicted Next Closing Price: ₹{round(prediction, 2)}")

portfolio = []

def add_portfolio():
    symbol = entry_symbol.get().upper()
    shares = entry_shares.get()
    buy = entry_price.get()

    if symbol == "" or shares == "" or buy == "":
        messagebox.showerror("Error", "Fill all portfolio fields")
        return

    portfolio.append({"symbol": symbol, "shares": int(shares), "buy": float(buy)})
    messagebox.showinfo("Success", "Stock added to portfolio")


def view_portfolio():
    if not portfolio:
        messagebox.showinfo("Portfolio", "Portfolio is empty")
        return

    report = ""
    total = 0

    for stock in portfolio:
        current = yf.Ticker(stock['symbol']).history(period='1d')['Close'][0]
        profit = (current - stock['buy']) * stock['shares']
        value = current * stock['shares']
        total += value

        report += f"{stock['symbol']} | Shares: {stock['shares']} | P/L: ₹{round(profit,2)}\n"

    report += f"\nTotal Portfolio Value: ₹{round(total,2)}"
    messagebox.showinfo("Portfolio Summary", report)

# ================================
# UI COMPONENTS
# ================================

header = tk.Label(root, text="📈 Stock Market Analysis System",
                  bg=BG_COLOR, fg=TEXT_COLOR,
                  font=("Helvetica", 18, "bold"))
header.pack(pady=20)

card = tk.Frame(root, bg=CARD_COLOR, bd=0)
card.pack(padx=20, pady=10, fill="both")

# Stock Symbol

tk.Label(card, text="Stock Symbol",
         bg=CARD_COLOR, fg=ACCENT,
         font=("Helvetica", 15, "bold")).pack(pady=(15, 5))

entry_symbol = tk.Entry(card, width=25, font=("Helvetica", 12))
entry_symbol.pack(pady=5)

# Buttons

def styled_button(text, command):
    return tk.Button(card, text=text, command=command,
                     bg=BTN_COLOR, fg="black",
                     font=("Helvetica", 11, "bold"),
                     activebackground=BTN_HOVER,
                     relief="flat", padx=10, pady=6)

styled_button("Analyze Stock", analyze_stock).pack(pady=8)
styled_button("Predict Price (ML)", predict_price).pack(pady=8)

# Portfolio Section

tk.Label(card, text="Portfolio Management",
         
         
         bg=CARD_COLOR, fg=ACCENT,
         font=("Helvetica", 15, "bold")).pack(pady=(20, 10))

entry_shares = tk.Entry(card, width=25, font=("Helvetica", 12))
entry_shares.insert(0, "Number of Shares")
entry_shares.pack(pady=5)

entry_price = tk.Entry(card, width=25, font=("Helvetica", 12))
entry_price.insert(0, "Buy Price")
entry_price.pack(pady=5)

styled_button("Add to Portfolio", add_portfolio).pack(pady=8)
styled_button("View Portfolio", view_portfolio).pack(pady=8)

# Footer

tk.Label(root,
         text="Python • Data Analysis • Machine Learning",
         bg=BG_COLOR, fg="gray",
         font=("Helvetica", 10)).pack(pady=15)

root.mainloop()
