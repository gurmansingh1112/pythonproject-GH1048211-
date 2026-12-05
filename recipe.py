class Recipe:
    """Managing product recipes and check ingredient availability."""

    def __init__(self, data, inventory):
        """Connecting the Recipe class to DataManager and Inventory."""
        self.data = data
        self.inventory = inventory

    def calculate_requirements(self, product_id, quantity):
        """Calculate the ingredient quantities required for an order."""

        # Gets a product's recipe from DataManager, makes a copy,
        # multiply ingredient quantities by the order quantity
        # and return the calculated DataFrame.

        # Making a separate copy because calculations will be
        # performed on it without disturbing the original recipe.
        recipe = self.data.get_recipe(product_id).copy()

        if recipe.empty or quantity <= 0:
            return None

        recipe["quantity_required"] *= quantity

        return recipe

    def get_recipe_details(self, product_id):
        """This method returns recipe details with ingredient names and units."""
        recipe = self.data.get_recipe(product_id)
        ingredients = self.data.get_inventory()

        return recipe.merge(
            ingredients[["ingredient_id", "ingredient_name", "unit"]],
            on="ingredient_id",
            how="left"
        )

    def get_missing_ingredients(self, product_id, quantity):
        """This method returns ingredient IDs with insufficient available stock."""
        requirements = self.calculate_requirements(
            product_id, quantity
        )

        if requirements is None:
            return None

        missing = []

        for _, row in requirements.iterrows():
            ingredient_id = row["ingredient_id"]
            required = row["quantity_required"]

            if not self.inventory.check_stock(
                ingredient_id, required
            ):
                missing.append(ingredient_id)

        return missing

    def check_recipe_availability(self, product_id, quantity):
        """This method will check whether all required ingredients are available."""
        missing = self.get_missing_ingredients(
            product_id, quantity
        )

        return missing is not None and len(missing) == 0