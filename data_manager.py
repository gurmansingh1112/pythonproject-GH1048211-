import pandas as pd


class DataManager:
    """Managing data loading, retrieval and inventory storage."""

    def __init__(self):
        """Loading all the four CSV datasets into memory."""
        self.products = pd.read_csv("products.csv")
        self.ingredients = pd.read_csv("ingredients.csv")
        self.recipes = pd.read_csv("recipes.csv")
        self.transactions = pd.read_csv("historical_transactions.csv")

    def get_products(self):
        """returning the complete product catalogue."""
        return self.products

    def get_product(self, product_id):
        """returning product details for the given product ID."""
        return self.products[
            self.products["product_id"] == product_id
        ]

    def get_inventory(self):
        """ returning all ingredients and their current stock levels."""
        return self.ingredients

    def get_recipe(self, product_id):
        """returning the ingredient requirements for a specific product."""
        return self.recipes[
            self.recipes["product_id"] == product_id
        ]

    def save_inventory(self):
        """for saving the updated inventory to the ingredients CSV file."""
        self.ingredients.to_csv(
            "ingredients.csv", index=False
        )