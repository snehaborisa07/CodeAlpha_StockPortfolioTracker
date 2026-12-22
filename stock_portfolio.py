stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

num_stocks = int(input("How many different stocks do you want to add? "))

for i in range(num_stocks):

    stock = input("Enter stock symbol (AAPL/TSLA/GOOGL/MSFT): ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock] * quantity
        portfolio[stock] = quantity

        total_investment += investment

    else:
        print("Invalid stock symbol!")

print("\n----- Your Stock Portfolio -----")

for stock, quantity in portfolio.items():
    print(stock, "Quantity:", quantity)

print("\nTotal Investment:", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("----- Your Stock Portfolio -----\n")

    for stock, quantity in portfolio.items():
        file.write(stock + " Quantity: " + str(quantity) + "\n")

    file.write("Total Investment: " + str(total_investment))
    
print("\nPortfolio saved successfully!")
