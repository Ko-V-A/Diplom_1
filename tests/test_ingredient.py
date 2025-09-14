import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestIngredient:
    @pytest.mark.parametrize("ingredient_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "Кетчуп", 50),
        (INGREDIENT_TYPE_FILLING, "Сыр чеддер", 150),
    ])
    def test_ingredient_creation_and_properties(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == ingredient_type
        assert ingredient.get_name() == name
        assert ingredient.get_price() == price

    def test_ingredient_getters(self, sample_ingredient):
        assert sample_ingredient.get_name() == "Соус горчичный"
        assert sample_ingredient.get_price() == 100
        assert sample_ingredient.get_type() == INGREDIENT_TYPE_SAUCE