# expense tracker 
expenseslist=[]#list of expenses in form of dictionary .
print ( " WELCOME TO EXPENSE TRACKER")

while True:
    print ("=====MANU====")
    print ("1. ADD EXPENSE")
    print ("2.VIEW EXPENSE")
    print ( "3. VIEW TOTAL EXPENSE")
    print (" 4. EXIT")
    choice= int (input ("PLEASE ENTER YOUR CHOICE"))

    # Add expense
    if ( choice ==1):
        date = input("PLEASE ENTER DATE OF EXPENSE :")
        category= input("PLEASE ENTER TYPE OF EXPENSE ?(FOOD, TRAVEL ,BOOK):")
        description= input ("PLEASE ENTER MORE DETAIL :")
        amount = float (input( " enter the amount:"))

        expenses={
            "date": date,
            "category": category,
            "description": description,
            "amount": amount,
        }
        expenseslist.append (expenses)
        print (" EXPENSES ADDED SUCCESFULLY")

# VIEW ALL EXPENSES
    elif (choice==2):
        if (len(expenseslist)==0):
            print("NO EXPENSES ADDED")
        else:
            print("===THIS IS YOUR EXPENSES===")
            count=1
            for expenses in expenseslist:
                print(f"Expenses number({count}) -> Date: {expenses['date']}, Category: {expenses['category']}, Description: {expenses['description']}, Amount: {expenses['amount']}")
                count=count+1


# VIEW TOTAL EXPENSES
    elif (choice==3):
        total=0
        for expenses in expenseslist:
            total = total + expenses ["amount"]
            print("\n total expenses=",total)

# want to exit
    else:
        print(" you are succesfully exit")
        print(" THANK YOU FOR VISIT EXPENSES TRACKER")


3



