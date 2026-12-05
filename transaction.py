import pandas as pd
from datetime import datetime
from pathlib import Path




class Transaction:
    def __init__(self, data, inventory, recipe):
        self.data = data
        self.inventory = inventory
        self.recipe = recipe

    def calculate_bill(self, product_id, quantity):
        product = self.data.get_product(product_id)

        if product.empty or quantity <= 0:
            return None

        price = product["unit_price"].iloc[0]

        return round(price * quantity, 2)
       
    def process_sale(self, product_id, quantity):
        bill = self.calculate_bill(product_id, quantity)

        if bill is None:
            return False

        if not self.recipe.check_recipe_availability(
            product_id, quantity
        ):
            return False

        requirements = self.recipe.calculate_requirements(
            product_id, quantity
        )

        for _, row in requirements.iterrows():
            self.inventory.deduct_stock(
                row["ingredient_id"],
                row["quantity_required"]
            )
        self.record_transaction(product_id, quantity, bill)
        self.data.save_inventory()

        return bill

        


    def record_transaction(self, product_id, quantity, bill):
        now = datetime.now()

        sale = pd.DataFrame([{
            "transaction_date": now.strftime("%Y-%m-%d"),
            "transaction_time": now.strftime("%H:%M:%S"),
            "product_id": product_id,
            "transaction_qty": quantity,
            "unit_price": round(bill / quantity, 2),
            "total_amount": bill
        }])

        sale.to_csv(
            "sales.csv",
            mode="a",
            header=not Path("sales.csv").exists(),
            index=False
        )

    def get_sales_history(self):
        if not Path("sales.csv").exists():
            return pd.DataFrame()

        return pd.read_csv("sales.csv")