class Inventory:
    """This class manages ingredient stock levels and inventory operations."""

    def __init__(self, data):
        """Connecting the inventory class to the DataManager object."""
        self.data = data

    def get_low_stock(self):
        """This method will return ingredients at or below their minimum stock levels."""
        ingredients = self.data.get_inventory()

        return ingredients[
            ingredients["current_stock"] <= ingredients["minimum_stock"]
        ]

    def check_stock(self, ingredient_id, quantity):
        """This method will check if the required ingredient quantity is available."""
        ingredients = self.data.get_inventory()

        item = ingredients[
            ingredients["ingredient_id"] == ingredient_id
        ]

        if item.empty or quantity <= 0:
            return False

        return item["current_stock"].iloc[0] >= quantity

    def deduct_stock(self, ingredient_id, quantity):
        """This method will deduct the required quantity from the current stock."""

        # Checking if sufficient stock is available
        if not self.check_stock(ingredient_id, quantity):
            return False

        # Retrieving the ingredients DataFrame
        ingredients = self.data.get_inventory()

        # Reducing the stock of the selected ingredient
        ingredients.loc[
            ingredients["ingredient_id"] == ingredient_id,
            "current_stock"
        ] -= quantity

        return True

    def replenish_stock(self, ingredient_id, quantity):
        """Increase the current stock and save the updated inventory."""

        # Retrieving the ingredients DataFrame
        ingredients = self.data.get_inventory()

        # Finding the ingredient using its ID
        item = ingredients["ingredient_id"] == ingredient_id

        # Rejecting invalid ingredient IDs or quantities
        if not item.any() or quantity <= 0:
            return False

        # Adding received quantity to existing stock
        ingredients.loc[item, "current_stock"] += quantity

        self.data.save_inventory()

        return True