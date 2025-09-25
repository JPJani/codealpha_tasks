#Hardcoded stock pricec dictionary
stock_prices={
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "MSFT": 300
}

def main():
    portfolio = {}
    print("Enter your stock holdings. Type 'done' when finished.")

    while True:
        stock = input("Stock symbol:").upper()
        if stock == 'DONE':
            break
        if stock not in stock_prices:
            print(f"Sorry, price for {stock} is not available.")
            continue
        try:
            quantity = int(input(f"Quantity of {stock}: "))
        except ValueError:
            print("\nPlease enter a valid number.")
            continue

        # Add to portfolio
        portfolio[stock] = portfolio.get(stock, 0) + quantity

     # ---- After DONE, show portfolio ----
    if not portfolio:
        print("\nNo stocks entered.")
        return

    total_investment = 0
    print("\nYour Portfolio:")
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        total_investment += value
        print(f"{stock}: {qty} shares x ${price} = ${value}")

    print(f"\nTotal Investment Value: ${total_investment}")

    # Optionally save to file
    save = input("\nSave portfolio to file? (y/n): ").lower()
    if save == "y":
        filename = input("Enter filename (with .txt or .csv extension): ")
        try:
            with open(filename, "w") as f:
                f.write("Stock,Quantity,Price,Value\n")
                for stock, qty in portfolio.items():
                    price = stock_prices[stock]
                    value = price * qty
                    f.write(f"{stock},{qty},{price},{value}\n")
                f.write(f"\nTotal Investment Value,,,{total_investment}\n")
            print(f"\nPortfolio saved to {filename}")
        except Exception as e:
            print(f"Error saving file: {e}")

if __name__ == "__main__":
    main()
