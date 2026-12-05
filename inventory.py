class Inventory:
    def __init__(self, data):
        self.data = data
    def get_low_stock(self):
        ingredients = self.data.get_inventory()
        return ingredients[
            ingredients["current_stock"] <= ingredients["minimum_stock"]
        ]
    def check_stock(self, ingredient_id, quantity):
        ingredients = self.data.get_inventory()

        item = ingredients[
            ingredients["ingredient_id"] == ingredient_id
        ]

        if item.empty or quantity <= 0:
            return False

        return item["current_stock"].iloc[0] >= quantity


    def deduct_stock(self, ingredient_id, quantity):
        # Checking  if sufficient stock is available
        if not self.check_stock(ingredient_id, quantity):
            return False

        # Retrieving the ingredients dataframe
        ingredients = self.data.get_inventory()

        # Reducing the stock of the selected ingredient
        ingredients.loc[
            ingredients["ingredient_id"] == ingredient_id,
            "current_stock"
        ] -= quantity

        return True
    def replenish_stock(self, ingredient_id, quantity):
        # retrieving the ingredients dataframe
        ingredients = self.data.get_inventory()

        # findingthe ingredient using its ID
        item = ingredients["ingredient_id"] == ingredient_id

        # rejecting invalid ingredient IDs or quantities
        if not item.any() or quantity <= 0:
            return False

        # Adding received quantity to existing stock
        ingredients.loc[item, "current_stock"] += quantity

        self.data.save_inventory()

        return True