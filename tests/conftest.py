import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from praktikum.bun import Bun

@pytest.fixture
def sample_ingredient():
    return Ingredient(INGREDIENT_TYPE_SAUCE, "Соус горчичный", 100)

@pytest.fixture
def sample_bun():
    return Bun("Test Bun", 150)

@pytest.fixture
def sample_ingredients():
    return [
        Ingredient(INGREDIENT_TYPE_SAUCE, "ketchup", 50),
        Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200),
        Ingredient(INGREDIENT_TYPE_FILLING, "cheese", 100),
    ]