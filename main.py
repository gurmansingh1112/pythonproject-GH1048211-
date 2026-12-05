from data_manager import DataManager
from inventory import Inventory

from recipe import Recipe
from transaction import Transaction

data = DataManager()                    #Jab data = DataManager() execute hota hai, constructor automatically execute hota hai aur chaaron CSV files DataFrames ke form mein memory mein load ho jaati hain 
                                        #jo ki isne data_manager wali file ke dataManager class se uthai h 
inventory = Inventory(data)             #Yaani Inventory ko humne chaaron tables individually nahi di. Humne usko woh poora object("data") de diya jiske andar chaaron tables already available hain.


recipe = Recipe(data, inventory)
transaction = Transaction(data, inventory, recipe)

'''1. Python Inventory class ke get_low_stock() method mein jaata hai.
2. Inventory class self.data.get_inventory() ke through DataManager se ingredients ki poori table maangti hai.
3. DataManager ingredients ka DataFrame return karta hai.
4. Inventory class us DataFrame mein current stock aur minimum stock compare karti hai.
5. Jin ingredients ka current stock minimum stock se kam ya barabar hai, unki rows return karti hai.
6. main.py returned result ko print karta hai.'''
### DataManager ka kaam data dena hai, Inventory ka kaam us data par stock-related operations perform karna hai, aur main.py ka kaam un operations ko call karna aur result dikhana hai.###


while True:
    print("\n================================")
    print("CAFE INVENTORY MANAGEMENT SYSTEM")
    print("================================")
    print("1. View product catalogue")
    print("2. View current inventory")
    print("3. View low-stock ingredients")
    print("4. View product recipe")
    print("5. Check product availability")
    print("6. Replenish stock")
    print("7. Process customer sale")
    print("8. View sales history")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print(data.get_products().to_string(index=False))

    elif choice == "2":
        print(data.get_inventory().to_string(index=False))

    elif choice == "3":
        print(inventory.get_low_stock().to_string(index=False))
    
    elif choice == "4":
        try:
            product_id = int(input("Enter product ID: "))
            print(data.get_recipe(product_id).to_string(index=False))
        except ValueError:
            print("Please enter a valid product ID.")

    elif choice == "5":
        try:
            product_id = int(input("Enter product ID: "))
            quantity = int(input("Enter quantity: "))

            if recipe.check_recipe_availability(product_id, quantity):
                print("Sufficient stock available.")
            else:
                print("Insufficient stock or invalid order.")

        except ValueError:
            print("Please enter valid numbers.")
    
    elif choice == "6":
        try:
            ingredient_id = int(input("Enter ingredient ID: "))
            quantity = int(input("Enter replenishment quantity: "))

            if inventory.replenish_stock(ingredient_id, quantity):
                print("Stock replenished successfully.")
            else:
                print("Invalid ingredient ID or quantity.")

        except ValueError:
            print("Please enter valid numbers.")

        except OSError:
            print("Unable to save inventory. Restart the application.")
            break
    
    elif choice == "7":
        try:
            product_id = int(input("Enter product ID: "))
            quantity = int(input("Enter order quantity: "))

            bill = transaction.process_sale(product_id, quantity)

            if bill is False:
                print("Sale rejected. Invalid order or insufficient stock.")
            else:
                print("Sale completed successfully.")
                print(f"Total bill: ${bill:.2f}")

        except ValueError:
            print("Please enter valid numbers.")

        except OSError:
            print("File saving failed. Check sales and inventory records.")
            break
        
    elif choice == "8":
        try:
            sales = transaction.get_sales_history()

            if sales.empty:
                print("No sales recorded yet.")
            else:
                print(sales.to_string(index=False))

        except OSError:
            print("Unable to read sales history.")
    
    
    elif choice == "9":
        print("Thank you. Goodbye!")
        break

    else:
        print("Invalid choice. Please select from 1 to 9.")
