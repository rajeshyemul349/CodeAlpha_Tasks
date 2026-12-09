import csv

# Predefined stock prices
stock_prices = {
    "AAPL": 188,
    "TSLA": 250,
    "GOOGL": 175,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Take input from user
while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    price = stock_prices[stock_name]
    investment = price * quantity

    total_investment += investment

    portfolio.append({
        "Stock": stock_name,
        "Quantity": quantity,
        "Price": price,
        "Investment": investment
    })

    print("Stock added successfully!")

# Display portfolio
print("\n====================================")
print("          YOUR PORTFOLIO")
print("====================================")

if len(portfolio) == 0:
    print("No stocks added.")

else:
    for item in portfolio:
        print("\nStock:", item["Stock"])
        print("Quantity:", item["Quantity"])
        print("Price: $", item["Price"])
        print("Investment: $", item["Investment"])

    print("\n------------------------------------")
    print("Total Investment: $", total_investment)
    print("------------------------------------")

    # Save portfolio to CSV file
    with open("stock_portfolio.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Stock", "Quantity", "Price", "Investment"]
        )

        writer.writeheader()
        writer.writerows(portfolio)

    print("\nPortfolio saved successfully!")
    print("File name: stock_portfolio.csv")

print("\nThank you for using Stock Portfolio Tracker!")