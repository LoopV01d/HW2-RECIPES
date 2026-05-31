import pytest

from recipes import Ingredient, Recipe, DietaryRecipe, ShoppingList

def test_ingredient_init():
    ingredient = Ingredient("Мука", 500, "г")

    assert ingredient.name == "Мука"
    assert ingredient.quantity == 500
    assert ingredient.unit == "г"

def test_ingredient_str():
    ingredient = Ingredient("Мука", 500, "г")
    assert str(ingredient) == "Мука: 500.0 г"

def test_ingredient_eq_same():
    assert Ingredient("Мука", 500, "г") == Ingredient("Мука", 300, "г")

def test_ingredient_eq_different_name():
    assert Ingredient("Мука", 500, "г") != Ingredient("Сахар", 500, "г")

def test_ingredient_eq_different_unit():
    assert Ingredient("Мука", 500, "г") != Ingredient("Мука", 500, "кг")

def test_recipe_init():
    recipe = Recipe("Блинчики")
    assert recipe.title == "Блинчики"
    assert recipe.ingredients == []

def test_recipe_add_ingredient():
    recipe = Recipe("Блинчики")
    ingredient1 = Ingredient("Мука", 500, "г")
    recipe.add_ingredient(ingredient1)

    assert len(recipe.ingredients) == 1
    assert recipe.ingredients[0] == ingredient1

    ingredient2 = Ingredient("Мука", 300, "г")
    recipe.add_ingredient(ingredient2)

    assert len(recipe.ingredients) == 1
    assert recipe.ingredients[0].quantity == 800

def test_recipe_scale():
    recipe = Recipe("Блинчики")
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe.add_ingredient(Ingredient("Молоко", 1, "л"))

    scaled_recipe = recipe.scale(2)


    assert scaled_recipe.title == "Блинчики"
    assert len(scaled_recipe.ingredients) == 2
    assert scaled_recipe.ingredients[0].quantity == 1000
    assert scaled_recipe.ingredients[1].quantity == 2

    with pytest.raises(ValueError):
        recipe.scale(-1)

def test_recipe_len():
    recipe = Recipe("Блинчики")
    assert len(recipe) == 0

    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    assert len(recipe) == 1

    recipe.add_ingredient(Ingredient("Молоко", 1, "л"))
    assert len(recipe) == 2

    recipe.add_ingredient(Ingredient("Мука", 300, "г"))
    assert len(recipe) == 2

def test_shopping_list_add_recipe():
    shopping_list = ShoppingList()
    recipe1 = Recipe("Блинчики")
    recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
    shopping_list.add_recipe(recipe1, portions=1)

    assert len(shopping_list._items) == 1

    with pytest.raises(ValueError):
        shopping_list.add_recipe(recipe1, portions=-1)


def test_shopping_list_remove_recipe():
    shopping_list = ShoppingList()
    recipe1 = Recipe("Блинчики")
    recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
    shopping_list.add_recipe(recipe1, portions=1)

    shopping_list.remove_recipe("Блинчики")
    assert len(shopping_list._items) == 0

    shopping_list.remove_recipe("Несуществующий")



def test_shopping_list_get_list():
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

    assert len(ingredients) == 3
    assert Ingredient("Мука", 800, "г") in ingredients
    assert Ingredient("Молоко", 1, "л") in ingredients
    assert Ingredient("Томатный соус", 200, "г") in ingredients
    assert ingredients == sorted(ingredients, key=lambda x: x.name)

def test_shopping_list_add():
    shopping_list1 = ShoppingList()
    shopping_list2 = ShoppingList()

    recipe1 = Recipe("Блинчики")
    recipe1.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe2 = Recipe("Пицца")
    recipe2.add_ingredient(Ingredient("Мука", 300, "г"))

    shopping_list1.add_recipe(recipe1, portions=1)
    shopping_list2.add_recipe(recipe2, portions=1)

    combined = shopping_list1 + shopping_list2

    assert len(combined._items) == 2
    assert len(shopping_list1._items) == 1
    assert len(shopping_list2._items) == 1
