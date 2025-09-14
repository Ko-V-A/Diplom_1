from praktikum.database import Database
from praktikum.ingredient import Ingredient
from praktikum.bun import Bun
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestDatabase:
    def test_database_initial_lists(self):
        db = Database()

        buns = db.available_buns()
        ingredients = db.available_ingredients()

        assert isinstance(buns, list)
        assert all(isinstance(b, Bun) for b in buns)
        assert len(buns) >= 1

        assert isinstance(ingredients, list)
        assert all(isinstance(i, Ingredient) for i in ingredients)
        assert len(ingredients) >= 1

    def test_database_buns_contents(self):
        db = Database()
        buns = db.available_buns()

        names = [bun.get_name() for bun in buns]
        prices = [bun.get_price() for bun in buns]

        assert "black bun" in names
        assert 100 in prices

    def test_database_ingredients_contents(self):
        db = Database()
        ingredients = db.available_ingredients()

        types = [ingredient.get_type() for ingredient in ingredients]
        names = [ingredient.get_name() for ingredient in ingredients]

        assert INGREDIENT_TYPE_SAUCE in types
        assert INGREDIENT_TYPE_FILLING in types
        assert "hot sauce" in names
        assert "dinosaur" in names