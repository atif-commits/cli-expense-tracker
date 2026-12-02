def total_by_category(expenses):
    total={}
    for (category, amount) in expenses:
        total[category]= total.get(category,0) + amount                                                                                                                 
    return total

def get_big_expenses(expenses, limit):
   
    expensive=[]
    for (category,amount) in expenses:
       if amount>=limit:
            expensive.append((category,amount))
    return expensive
def top_category(totals):
    highest_cat = None
    highest_amount = -1

    for category, amount in totals.items():
        if amount > highest_amount:
            highest_amount = amount
            highest_cat = category
           
            

    return highest_cat
def save_expense(expenses, category, amount):
    with open(expenses, "a") as file:
        file.write(f"{category},{amount}\n")
def load_expenses(expenses):
    expense=[]
    try:
        with open(expenses,"r") as f:
            for line in f:
                clean = line.strip()
                if not clean:
                    continue
                category, amount_str= clean.split(",")
                expense.append((category,int(amount_str)))
    except FileNotFoundError:
        print("file not found!!")
    return expense

def main():
    expenses=load_expenses("expenses.csv")
    while True:
        print("""
1. Add new expense

2. View category totals

3. View big expenses

4.View top spending category

5. Exit
""")
        
        
        choice=input("Enter your choice: ")

        
        
        if choice =="1":
            category= input("Enter category: ").strip().lower()
            amount= int(input("Enter the ammount you spent: "))
            save_expense("expenses.csv",category,amount)
            expenses.append((category,amount))
            print("Expense saved!!")

        
        
        
        
        elif choice=="2":
            total=total_by_category(expenses)
            if not total:
                print("No expenses recorded yet.")
            else:
                for category, amount in total.items():
                    print(f"{category}:{amount}")
        
        
        
        
        elif choice =="3":
            limit=int(input("Enter your limit: "))
            big_expense=get_big_expenses(expenses,limit)
            if not big_expense:
                print("No expenses found above that limit.")
            else:
                for category, amount in big_expense:
                    print(f"{category}:{amount}")
         
         
         
        elif choice=="4":
            totals=total_by_category(expenses)
            if not totals:
                print("No expenses recorded yet.")
            else:
                top_cat = top_category(totals)
                print(f"top category: {top_cat}({totals[top_cat]})")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please enter 1-5")
main()                       








