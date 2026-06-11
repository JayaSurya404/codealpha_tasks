stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 350
}

total = 0

print("===== STOCK PORTFOLIO TRACKER =====")

while True:

    stock = input("Enter Stock Name (or done): ").upper()

    if stock == "DONE":
        break

    if stock not in stocks:
        print("Stock not available")
        continue

    quantity = int(input("Enter Quantity: "))

    investment = stocks[stock] * quantity

    total += investment

    print("Investment Value =", investment)

print("\nTotal Portfolio Value =", total)

file = open("portfolio.txt", "w")

file.write("Total Portfolio Value = " + str(total))

file.close()

print("Saved to portfolio.txt")