"""Interactive menu for the cafe inventory management system."""

from data_manager import DataManager
from inventory import Inventory
from recipe import Recipe
from transaction import Transaction


# When data = DataManager() is executed, the constructor
# automatically runs and loads all four CSV files into memory
# as DataFrames through the DataManager class in data_manager.py.
data = DataManager()

# I have not passed the four tables individually to Inventory.
# Instead, I have passed the entire object (data), which
# already contains all four tables.
inventory = Inventory(data)

recipe = Recipe(data, inventory)
transaction = Transaction(data, inventory, recipe)


# Understanding the execution flow of get_low_stock():
#
# 1. Python enters the get_low_stock() method of the Inventory class.
# 2. Inventory requests the complete ingredients table from
#    DataManager through self.data.get_inventory().
# 3. DataManager returns the ingredients DataFrame.
# 4. Inventory compares the current stock and minimum stock
#    in that DataFrame.
# 5. It returns the rows of ingredients whose current stock
#    is less than or equal to their minimum stock.
# 6. main.py prints the returned result.

# DataManager provides the data, Inventory performs stock-related
# operations on that data, and main.py calls those operations
# and displays their results.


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
            print(recipe.get_recipe_details(product_id).to_string(index=False))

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