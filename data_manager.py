import pandas as pd


class DataManager:
    def __init__(self):   #chaaro csv files memory mmei load krne k liye
        self.products = pd.read_csv("products.csv")
        self.ingredients = pd.read_csv("ingredients.csv")
        self.recipes = pd.read_csv("recipes.csv")
        self.transactions = pd.read_csv("historical_transactions.csv")

        

    def get_products(self):  #saare products ka data return krne k liye
        return self.products

    def get_product(self, product_id):    #speific product ka data return krne k liye
        return self.products[
            self.products["product_id"] == product_id
        ]

    def get_inventory(self):  #saare ingredients table ka data return krne k liye
        return self.ingredients

    def get_recipe(self, product_id):      #specific product ka recipe data return krne k liye
        return self.recipes[
            self.recipes["product_id"] == product_id
        ]
    def save_inventory(self):
        self.ingredients.to_csv(
            "ingredients.csv", index=False
        )