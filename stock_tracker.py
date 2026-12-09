prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 370}

print("Stock Portfolio Tracker")
print("Available stocks:", prices)

total = 0
result = ""

while True:
    name = input("Enter stock name (or type done): ").upper()

    if name == "DONE":
        break

    if name not in prices:
        print("Stock not found")
        continue

    quantity = int(input("Enter quantity: "))
    value = prices[name] * quantity
    total = total + value

    print(name, "x", quantity, "=", value)
    result = result + name + " x " + str(quantity) + " = " + str(value) + "\n"

print("Total investment value:", total)

save = input("Save result to file? (y/n): ")
if save == "y":
    file = open("portfolio.txt", "w")
    file.write(result)
    file.write("Total: " + str(total))
    file.close()
    print("Saved in portfolio.txt")
