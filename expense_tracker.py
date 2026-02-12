
def add_expense(amount, category):

    with open("expenses.txt", "a") as f:
        f.write(f"{amount}-{category}")

def show_total():

    with open("expenses.txt", "r") as f:

        amount_list = []

        for line in f:
            amount_str, category = line.split("-")
            amount = float(amount_str)
            amount_list.append(amount)

    total = sum(amount_list)
    return total


def show_category():

    totals = {}

    with open("expenses.txt", "r") as f:

        for line in f:

            line = line.strip()
            if not line:
                continue
            
            amount_str, category = line.split("-")
            amount = float(amount_str)

            if category in totals:
                totals[category] += amount
            else:
                totals[category] = amount

    print("\nSpending summary:")
    for category, total in totals.items():
        print(f"{category}: £{total:.2f}")


def main():

    open("expenses.txt", "w").close()
    
    while True:

        choice = input("What would you like to do (add expense, show total spent, show category summary, or 'no' to exit): ")

        if choice == "no":
            return

        elif choice == "add expense":

            amount = int(input("The amount you spent: "))
            category = input("The category of expense: ")

            add_expense(amount, category)

        elif choice == "show total spent":
            show_total()

        elif choice == "show category summary":
            show_category()
        
        else:
            continue
        
if __name__ == "__main__":
    main()