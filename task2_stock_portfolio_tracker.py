# Task 2: Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

while True:

    stock_name = input(
        "\nEnter stock name (or DONE to finish): "
    ).upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    portfolio[stock_name] = (
        portfolio.get(stock_name, 0) + quantity
    )

print("\n===== PORTFOLIO SUMMARY =====")

if not portfolio:
    print("No stocks added.")

else:
    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        value = price * quantity

        total_investment += value

        print(
            stock, "-", quantity,
            "shares x $", price,
            "= $", value
        )

    print("\nTotal Investment: $", total_investment)

    choice = input(
        "\nSave result to file? (yes/no): "
    ).lower().strip()

    if choice == "yes":

        with open("portfolio.txt", "w") as file:

            file.write("STOCK PORTFOLIO SUMMARY\n")

            for stock, quantity in portfolio.items():

                value = stock_prices[stock] * quantity

                file.write(
                    f"{stock}: {quantity} shares = ${value}\n"
                )

            file.write(
                f"\nTotal Investment: ${total_investment}"
            )

        print("Portfolio saved successfully!")