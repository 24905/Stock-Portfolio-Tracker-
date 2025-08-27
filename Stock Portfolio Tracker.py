stock_prices = {
    "apple": 180,
    "tesla": 250,
    "google": 140,
    "microsoft": 320,
    "amazon": 135
}

portfolio = {}
n = int(input("How many different stocks do you want to add? "))

for i in range(n):
    stock = input("Enter stock name: ").lower()
    qty = int(input(f"Enter quantity of {stock}: "))
    if stock in stock_prices:
        portfolio[stock] = portfolio.get(stock, 0) + qty
    else:
        print("Stock not found in price list.")

total_value = 0
print("\nPortfolio Summary:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_value += value
    print(f"{stock}: {qty} × {price} = {value}")

print("Total Investment Value =", total_value)
