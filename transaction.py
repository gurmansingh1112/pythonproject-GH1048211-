from datetime import datetime
from pathlib import Path

import pandas as pd


class Transaction:
    """Manages customer sales, billing and transaction records."""

    def __init__(self, data, inventory, recipe):
        """Connecting the class to DataManager, Inventory and Recipe."""
        self.data = data
        self.inventory = inventory
        self.recipe = recipe

    def calculate_bill(self, product_id, quantity):
        """Calculating the total price of a customer order."""
        product = self.data.get_product(product_id)

        # Rejecting invalid product IDs or quantities
        if product.empty or quantity <= 0:
            return None

        price = product["unit_price"].iloc[0]

        return round(price * quantity, 2)

    def process_sale(self, product_id, quantity):
        """Process a sale and update the inventory."""
        bill = self.calculate_bill(product_id, quantity)

        if bill is None:
            return False

        # Checking if all required ingredients are available
        if not self.recipe.check_recipe_availability(
            product_id, quantity
        ):
            return False

        # Calculating ingredient quantities for the entire order
        requirements = self.recipe.calculate_requirements(
            product_id, quantity
        )

        # Deducting the required quantity of each ingredient
        for _, row in requirements.iterrows():
            self.inventory.deduct_stock(
                row["ingredient_id"],
                row["quantity_required"]
            )

        # Recording the sale once all ingredients have been deducted
        self.record_transaction(product_id, quantity, bill)
        self.data.save_inventory()

        return bill

    def record_transaction(self, product_id, quantity, bill):
        """This method records a completed sale in the sales CSV file."""
        now = datetime.now()

        # Creating a DataFrame containing the new transaction
        sale = pd.DataFrame([{
            "transaction_date": now.strftime("%Y-%m-%d"),
            "transaction_time": now.strftime("%H:%M:%S"),
            "product_id": product_id,
            "transaction_qty": quantity,
            "unit_price": round(bill / quantity, 2),
            "total_amount": bill
        }])

        # Appending the sale without overwriting previous transactions
        # Adding column headers only when creating a new file
        sale.to_csv(
            "sales.csv",
            mode="a",
            header=not Path("sales.csv").exists(),
            index=False
        )

    def get_sales_history(self):
        """This method returns the recorded sales history."""

        # Returning an empty DataFrame if no sales file exists
        if not Path("sales.csv").exists():
            return pd.DataFrame()

        return pd.read_csv("sales.csv")