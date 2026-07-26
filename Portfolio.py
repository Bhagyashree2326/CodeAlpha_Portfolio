# dictionary of stock prices
stock_prices = {
    "AAPL": 1800,
    "TCS": 2500,
    "GOOG": 1500,
    "MSFT": 3200,
    "AMZN": 1400
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")
print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ₹{price}")

n = int(input("\nEnter the number of different stocks you want to buy: "))

for i in range(n):
    stock_name = input("\nEnter Stock Name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter Quantity: "))

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print(f"Investment in {stock_name}:₹{investment}")
    else:
        print("Stock not found!")

print("\n==============================")
print(f"Total Investment Value = ₹{total_investment}")
print("==============================")

# Optional: Save result to a text file
choice = input("\nDo you want to save the result? (yes/no): ").lower()

if choice == "yes":
    file = open("portfolio.txt", "w")
    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("--------------------------\n")
    file.write(f"Total Investment Value = ₹{total_investment}\n")
    file.close()

    print("Report saved successfully in portfolio.txt")
else:
    print("Result not saved.")