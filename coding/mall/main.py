from test_connection import db, cursor   # CHANGE — bring connection and cursor into this file

class Mall: 

    def __init__(self,id,store_name,item_name,item_price,item_size):
        self.id = id
        self.store_name = store_name
        self.item_name = item_name
        self.item_price = item_price
        self.item_size = item_size

    def displayitems(self):
        print(f"{self.id}: {self.item_name} in size {self.item_size} for ${self.item_price}")

def diplaystores():  # CHANGE — fetch stores from SQL instead of dict
    cursor.execute("SELECT store_name FROM Stores")
    stores = cursor.fetchall()
    print("Stores in the mall:")
    for s in stores:
        print(s[0])

def additem():
    print("Current stores:")

    # CHANGE #3 — Load all stores from MySQL instead of Python dict
    cursor.execute("SELECT store_name FROM Stores")
    stores = cursor.fetchall()
    # WHY: You now store stores in SQL, so you must read them from SQL.

    for s in stores:
        print(s[0])

    store = input("Enter store name (new or existing): ").strip().title()

    # CHANGE #4 — Check if store exists in SQL
    cursor.execute("SELECT store_id FROM Stores WHERE store_name = %s", (store,))
    result = cursor.fetchone()
    # WHY: Must check SQL first because Python no longer holds your store list.

    if result is None:
        # CHANGE #5 — Insert NEW store into SQL
        cursor.execute("INSERT INTO Stores (store_name) VALUES (%s)", (store,))
        db.commit()
        store_id = cursor.lastrowid
        # WHY: Stores are no longer created in a Python dict, they must be saved in SQL.
    else:
        store_id = result[0]

    # Everything below stays mostly the same
    item = input("What is the item: ")
    price = input("What is the price: $")
    while not price.isdigit():
        price = input("Please enter a number: $")

    size = input("What size: ")

    # CHANGE #6 — Insert item into SQL instead of mall[store].append()
    cursor.execute(
        "INSERT INTO Items (item_name, item_size, price, store_id) VALUES (%s, %s, %s, %s)",
        (item, size, price, store_id)
    )
    db.commit()
    # WHY: Items are now saved in SQL, not stored in Python classes/dicts.

    print("Item added successfully!")



def listofstores():
    print("Here is a list of all the stores in the mall: ")
    cursor.execture("SELECT store_name FROM Stores")
    stores = cursor.fetchall()
    for s in stores:
        print(s[0])

def searchbystore():  # CHANGE — SQL version
    # Fetch all stores
    cursor.execute("SELECT store_name, store_id FROM Stores")
    stores = cursor.fetchall()
    store_names = [s[0] for s in stores]

    # Display stores
    print("Here is a list of all the stores in the mall:")
    for name in store_names:
        print(name)

    # Select store
    select = input("Please input which store you would like to enter: ").strip().title()
    while select not in store_names:
        if select.lower() == "q":
            return
        select = input("Invalid. Please input which store you would like to enter: ").strip().title()

    # Get store ID
    store_id = [s[1] for s in stores if s[0] == select][0]
    print(f"You have now entered {select}")

    # Fetch items in store
    cursor.execute("SELECT item_id, item_name, item_size, price FROM Items WHERE store_id = %s", (store_id,))
    items = cursor.fetchall()

    for item in items:
        print(f"{item[0]}: {item[1]} in size {item[2]} for ${item[3]}")

    # Purchase option
    choice = input("If anything interests you:\nPress 1 to make a purchase \nPress q to head back to main menu:").strip().lower()
    while choice not in ("1","q"):
        choice = input("Invalid choice. Press 1 to purchase or q to return:").strip().lower()

    if choice == "1":
        makepurchaseatstore(store_id)
    else:
        return


def makepurchaseatstore(storename):
    global balance
    for item in mall[storename]:
        item.displayitems()
    idinput = input("Please enter the ID of the item you would like to purchase: ")
    while not idinput.isdigit():
        print("Must be a number")
        idinput = input("Please enter the ID of the item you would like to purchase: ")
    interested = True
    while interested == True:
        found = False
        for item in mall[storename]:
            if item.id == int(idinput):
                found = True

                if balance >= int(item.item_price):
                    balance -= int(item.item_price)
                    bag.append(item)
                    print("Item has been purchased!")
                    print('Here is an updated list of whats in your bag:')
                    listofbag()
                else:
                    print("Insufficient Balance.")
                break
            if not found: 
                print("This is not a valid ID")

        stillinterested = input("Would you like to purchase anything else? (Y or N)")
        while stillinterested not in ('Y','N'):
            stillinterested = input("Would you like to purchase anything else? (Y or N)")

        if stillinterested == "Y":
            continue
        else:
            interested = False

    
def listofbag():
    for item in bag:
        item.displayitems()

def deposit():
    global balance
    print(f"Your balance is currently ${balance}.")
    depo = input("Enter how much would you like to deposit: ")
    while not depo.isdigit():
        depo = (input("Invalid. Enter how much would you like to deposit: "))
    depo = int(depo)
    while depo < 0:
        depo = int(input("Invalid. Enter how much would you like to deposit: "))
    balance += depo
    print(f"Deposit successful. Your new balance is: ${balance}")
    
def checkbalance():
    global balance
    print(f"Your balance is currently ${balance}.")


def main():
    global balance
    print("-----Welcome to the mall----")
    enter = input("Press any key to enter (q to exit): ")
    print("Please deposit some funds to enter the mall!")
    print()
    deposit()
    while enter.lower() != "q":
        print()
        print("------Main Menu----")
        select = input("Please select what you would like do:\n1 - to recieve a list of the current stores.\n2 - to enter a specific store\n3 - to add an item to a store\n4 - to check your balance\n5- to deposit more money\n   Press q to exit  ")
        if select.lower() == "q":
            return
        while select not in ('1','2','3','4','5'):
            select = input("Invalid option. Please select what you would like do:\n1 - to recieve a list of the current stores.\n2 - to enter a specific store\n3 - to add an item to a store\n4 - to check your balance\n5- to deposit more money\n   Press q to exit  ")

        if select == '1':
            listofstores()
        elif select == '2':
            searchbystore()
        elif select == '3':
            additem()
        elif select == '4':
            checkbalance()
        elif select == '5':
            deposit()
        elif select.lower() == 'q':
            return

        
bag = []
balance = 0
main()
