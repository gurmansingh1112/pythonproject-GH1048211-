class Recipe:      #DataManager se ek product ki recipe lo, uski copy banao, ingredient quantities ko order quantity se multiply karo aur calculated DataFrame return kar do.
    def __init__(self, data, inventory):
        self.data = data
        self.inventory = inventory

    def calculate_requirements(self, product_id, quantity):
        recipe = self.data.get_recipe(product_id).copy()   #DataManager bhai, mujhe product 40 ki recipe nikaal ke de. Aur uski ek separate copy bana de,
                                                           #kyunki main uspar calculations karne wala hoon aur original recipe ko disturb nahi karna chahta.

        if recipe.empty or quantity <= 0:
            return None

        recipe["quantity_required"] *= quantity

        return recipe
    
    def get_recipe_details(self, product_id):
        recipe = self.data.get_recipe(product_id)
        ingredients = self.data.get_inventory()

        return recipe.merge(
            ingredients[["ingredient_id", "ingredient_name", "unit"]],
            on="ingredient_id",
            how="left"
        )
    
    def get_missing_ingredients(self, product_id, quantity):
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
        missing = self.get_missing_ingredients(
            product_id, quantity
        )

        return missing is not None and len(missing) == 0