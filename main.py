from data_manager import DataManager
from inventory import Inventory

data = DataManager()                    #Jab data = DataManager() execute hota hai, constructor automatically execute hota hai aur chaaron CSV files DataFrames ke form mein memory mein load ho jaati hain 
                                        #jo ki isne data_manager wali file ke dataManager class se uthai h 
inventory = Inventory(data)             #Yaani Inventory ko humne chaaron tables individually nahi di. Humne usko woh poora object("data") de diya jiske andar chaaron tables already available hain.


'''1. Python Inventory class ke get_low_stock() method mein jaata hai.
2. Inventory class self.data.get_inventory() ke through DataManager se ingredients ki poori table maangti hai.
3. DataManager ingredients ka DataFrame return karta hai.
4. Inventory class us DataFrame mein current stock aur minimum stock compare karti hai.
5. Jin ingredients ka current stock minimum stock se kam ya barabar hai, unki rows return karti hai.
6. main.py returned result ko print karta hai.'''
### DataManager ka kaam data dena hai, Inventory ka kaam us data par stock-related operations perform karna hai, aur main.py ka kaam un operations ko call karna aur result dikhana hai.###


print(data.get_product(40))
print(data.get_recipe(40))
print(inventory.get_low_stock())
print(inventory.check_stock(6, 100))
print(inventory.check_stock(6, 150))
print(inventory.check_stock(999, 10))