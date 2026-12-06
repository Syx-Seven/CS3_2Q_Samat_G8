from Ferrer import Snack
from Paderna import Canteen

canteen = Canteen()

print("0 - Add Canteen Item")
    print("1 - Get Canteen Item")
    print("2 - Get All Items")
    print("3 - Remove Canteen Item")
    print("4 - Count Items")
    print("5 - Exit")
    op1 = input("What do you want to do? (0-5) ")

while op1 != "5":
    if op1 == "0":
        print(f"Fill out information about item:")
        name = input("Item Name: ")
        company = input("Manufacturer Company: ")
        date_exp = input("Date of Expiration (MM/DD/YYYY): ")
        cost = input("Item Price: ₱")
        weight = int(input("Snack Weight: "))
        snack = Snack(name,company,date_exp,cost,weight)
        canteen.add_item(snack)
    elif op1 == "1":
        canteen.get_by_attr()
    elif op1 == "2":
        canteen.get_all()  
    elif op1 == "3":
        canteen.remove_by_attr()
    elif op1 == "4":
        print(canteen.count())
    elif op1 == "5":
        print("Leaving canteen.")
        exit()
    else:
        print("Unknown command, try again.")
       
    print("")
    print("0 - Add Canteen Item")
    print("1 - Get Canteen Item")
    print("2 - Get All Items")
    print("3 - Remove Canteen Item")
    print("4 - Count Items")
    print("5 - Exit")
    op1 = input("What do you want to do? (0-5) ")
