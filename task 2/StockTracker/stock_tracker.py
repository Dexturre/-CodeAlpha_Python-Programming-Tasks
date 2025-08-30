# Stock Portfolio Tracker
# Simple application to track stock investments

def main():
    # Hardcoded stock prices dictionary
    stock_prices = {
        "AAPL": 180.50,
        "TSLA": 250.75,
        "MSFT": 345.20,
        "GOOGL": 135.80,
        "AMZN": 145.60,
        "NVDA": 420.30,
        "META": 320.15,
        "JPM": 165.90,
        "V": 245.25,
        "WMT": 155.40
    }
    
    print("=== Stock Portfolio Tracker ===")
    print("Available stocks:", ", ".join(stock_prices.keys()))
    print()
    
    portfolio = {}
    total_investment = 0
    
    while True:
        print("\n1. Add stock to portfolio")
        print("2. View current portfolio")
        print("3. Calculate total investment")
        print("4. Save portfolio to file")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            print("\nAvailable stocks:")
            for stock, price in stock_prices.items():
                print(f"{stock}: ${price:.2f}")
            
            stock_name = input("\nEnter stock symbol: ").upper().strip()
            
            if stock_name not in stock_prices:
                print(f"Error: {stock_name} is not in our database.")
                continue
            
            try:
                quantity = int(input(f"Enter quantity of {stock_name}: "))
                if quantity <= 0:
                    print("Quantity must be positive.")
                    continue
                
                if stock_name in portfolio:
                    portfolio[stock_name] += quantity
                else:
                    portfolio[stock_name] = quantity
                
                price = stock_prices[stock_name]
                investment = price * quantity
                print(f"Added {quantity} shares of {stock_name} at ${price:.2f} each")
                print(f"Investment: ${investment:.2f}")
                
            except ValueError:
                print("Please enter a valid number for quantity.")
        
        elif choice == "2":
            if not portfolio:
                print("\nPortfolio is empty.")
            else:
                print("\nCurrent Portfolio:")
                print("-" * 40)
                total_value = 0
                for stock, quantity in portfolio.items():
                    price = stock_prices[stock]
                    value = price * quantity
                    total_value += value
                    print(f"{stock}: {quantity} shares @ ${price:.2f} = ${value:.2f}")
                print("-" * 40)
                print(f"Total Portfolio Value: ${total_value:.2f}")
        
        elif choice == "3":
            total_investment = 0
            for stock, quantity in portfolio.items():
                total_investment += stock_prices[stock] * quantity
            
            print(f"\nTotal Investment Value: ${total_investment:.2f}")
        
        elif choice == "4":
            if not portfolio:
                print("Portfolio is empty. Nothing to save.")
                continue
            
            print("\nSave options:")
            print("1. Save as TXT file")
            print("2. Save as CSV file")
            
            save_choice = input("Choose format (1-2): ").strip()
            
            filename = input("Enter filename (without extension): ").strip()
            
            if save_choice == "1":
                filename += ".txt"
                with open(filename, 'w') as file:
                    file.write("Stock Portfolio Summary\n")
                    file.write("=" * 50 + "\n\n")
                    file.write("Stock\tQuantity\tPrice\t\tValue\n")
                    file.write("-" * 50 + "\n")
                    
                    for stock, quantity in portfolio.items():
                        price = stock_prices[stock]
                        value = price * quantity
                        file.write(f"{stock}\t{quantity}\t\t${price:.2f}\t\t${value:.2f}\n")
                    
                    file.write("-" * 50 + "\n")
                    total_value = sum(stock_prices[stock] * quantity for stock, quantity in portfolio.items())
                    file.write(f"Total\t\t\t\t\t${total_value:.2f}\n")
                
                print(f"Portfolio saved to {filename}")
            
            elif save_choice == "2":
                filename += ".csv"
                with open(filename, 'w') as file:
                    file.write("Stock,Quantity,Price,Value\n")
                    
                    for stock, quantity in portfolio.items():
                        price = stock_prices[stock]
                        value = price * quantity
                        file.write(f"{stock},{quantity},{price:.2f},{value:.2f}\n")
                    
                    total_value = sum(stock_prices[stock] * quantity for stock, quantity in portfolio.items())
                    file.write(f"Total,,,{total_value:.2f}\n")
                
                print(f"Portfolio saved to {filename}")
            
            else:
                print("Invalid choice for file format.")
        
        elif choice == "5":
            print("Thank you for using Stock Portfolio Tracker!")
            break
        
        else:
            print("Invalid choice. Please enter a number between 1-5.")

if __name__ == "__main__":
    main()
