import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE

@pytest.fixture
def sample_ingredient():
    return Ingredient(INGREDIENT_TYPE_SAUCE, "Соус горчичный", 100)