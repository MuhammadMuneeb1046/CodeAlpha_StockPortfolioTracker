stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 200,
    "MSFT": 400
}

total_investment = 0

file = open("portfolio.txt", "w")
file.write("----- STOCK PORTFOLIO -----\n\n")

n = int(input("How many stocks do you own? "))

for i in range(n):

    stock_name = input("\nEnter stock symbol: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:

        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        print(f"{stock_name}: ${investment}")

        file.write(
            f"{stock_name} | Quantity: {quantity} | Price: ${price} | Value: ${investment}\n"
        )

    else:
        print("Stock not available.")

file.write("\n")
file.write(f"Total Portfolio Value = ${total_investment}")

file.close()

print("\nTotal Portfolio Value =", total_investment)
print("Portfolio saved successfully in portfolio.txt")