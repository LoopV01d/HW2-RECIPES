import unittest

from recipes import Ingredient, Recipe, DietaryRecipe, ShoppingList


class TestIngredient(unittest.TestCase):
    def test_init(self):
        ingredient = Ingredient("Мука", 500, "г")

        self.assertEqual(ingredient.name, "Мука")
        self.assertEqual(ingredient.quantity, 500)
        self.assertEqual(ingredient.unit, "г")

    def test_str(self):
        ingredient = Ingredient("Мука", 500, "г")
        self.assertEqual(str(ingredient), "Мука: 500.0 г")

    def test_eq_same(self):
        self.assertEqual(Ingredient("Мука", 500, "г"), Ingredient("Мука", 300, "г"))

    def test_eq_different_name(self):
        self.assertNotEqual(Ingredient("Мука", 500, "г"), Ingredient("Сахар", 500, "г"))

    def test_eq_different_unit(self):
        self.assertNotEqual(Ingredient("Мука", 500, "г"), Ingredient("Мука", 500, "кг"))


class TestRecipe(unittest.TestCase):
    def test_init(self):
        recipe = Recipe("Блинчики")
        self.assertEqual(recipe.title, "Блинчики")
        self.assertEqual(recipe.ingredients, [])

    def test_add_ingredient(self):
        recipe = Recipe("Блинчики")
        ingredient1 = Ingredient("Мука", 500, "г")
        recipe.add_ingredient(ingredient1)

        self.assertEqual(len(recipe.ingredients), 1)
        self.assertEqual(recipe.ingredients[0], ingredient1)

        ingredient2 = Ingredient("Мука", 300, "г")
        recipe.add_ingredient(ingredient2)

        self.assertEqual(len(recipe.ingredients), 1)
        self.assertEqual(recipe.ingredients[0].quantity, 800)

    def test_scale(self):
        recipe = Recipe("Блинчики")
        recipe.add_ingredient(Ingredient("Мука", 500, "г"))
        recipe.add_ingredient(Ingredient("Молоко", 1, "л"))

        scaled_recipe = recipe.scale(2)

        self.assertEqual(scaled_recipe.title, "Блинчики")
        self.assertEqual(len(scaled_recipe.ingredients), 2)
        self.assertEqual(scaled_recipe.ingredients[0].quantity, 1000)
        self.assertEqual(scaled_recipe.ingredients[1].quantity, 2)

        with self.assertRaises(ValueError):
            recipe.scale(-1)

    def test_len(self):
        recipe = Recipe("Блинчики")
        self.assertEqual(len(recipe), 0)

        recipe.add_ingredient(Ingredient("Мука", 500, "г"))
        self.assertEqual(len(recipe), 1)

        recipe.add_ingredient(Ingredient("Молоко", 1, "л"))
        self.assertEqual(len(recipe), 2)

        recipe.add_ingredient(Ingredient("Мука", 300, "г"))
        self.assertEqual(len(recipe), 2)


class TestShoppingList(unittest.TestCase):
    def test_add_recipe(self):
        shopping_list = ShoppingList()
        recipe1 = Recipe("Блинчики")
        recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
        shopping_list.add_recipe(recipe1, portions=1)

        self.assertEqual(len(shopping_list._items), 1)

        with self.assertRaises(ValueError):
            shopping_list.add_recipe(recipe1, portions=-1)

    def test_remove_recipe(self):
        shopping_list = ShoppingList()
        recipe1 = Recipe("Блинчики")
        recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
        shopping_list.add_recipe(recipe1, portions=1)

        shopping_list.remove_recipe("Блинчики")
        self.assertEqual(len(shopping_list._items), 0)

        shopping_list.remove_recipe("Несуществующий")

    def test_get_list(self):
        shopping_list = ShoppingList()

        recipe1 = Recipe("Блинчики")
        recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
        recipe1.add_ingredient(Ingredient("Молоко", 1, "л"))
        shopping_list.add_recipe(recipe1, portions=1)

        recipe2 = Recipe("Пицца")
        recipe2.add_ingredient(Ingredient("Мука", 300, "г"))
        recipe2.add_ingredient(Ingredient("Томатный соус", 200, "г"))
        shopping_list.add_recipe(recipe2, portions=1)

        ingredients = shopping_list.get_list()

        self.assertEqual(len(ingredients), 3)
        self.assertIn(Ingredient("Мука", 800, "г"), ingredients)
        self.assertIn(Ingredient("Молоко", 1, "л"), ingredients)
        self.assertIn(Ingredient("Томатный соус", 200, "г"), ingredients)
        self.assertEqual(ingredients, sorted(ingredients, key=lambda x: x.name))

    def test_add(self):
        shopping_list1 = ShoppingList()
        shopping_list2 = ShoppingList()

        recipe1 = Recipe("Блинчики")
        recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
        recipe2 = Recipe("Пицца")
        recipe2.add_ingredient(Ingredient("Мука", 300, "г"))

        shopping_list1.add_recipe(recipe1, portions=1)
        shopping_list2.add_recipe(recipe2, portions=1)

        combined = shopping_list1 + shopping_list2

        self.assertEqual(len(combined._items), 2)
        self.assertEqual(len(shopping_list1._items), 1)
        self.assertEqual(len(shopping_list2._items), 1)


if __name__ == '__main__':
    unittest.main()
