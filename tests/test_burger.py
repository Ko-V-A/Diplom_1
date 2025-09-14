from praktikum.burger import Burger
from unittest.mock import Mock

class TestBurger:
    def test_set_buns(self, sample_bun):
        burger = Burger()
        burger.set_buns(sample_bun)
        assert burger.bun == sample_bun

    def test_add_ingredient(self, sample_bun, sample_ingredients):
        burger = Burger()
        burger.set_buns(sample_bun)
        burger.add_ingredient(sample_ingredients[0])
        assert len(burger.ingredients) == 1

    def test_remove_ingredient(self, sample_bun, sample_ingredients):
        burger = Burger()
        burger.set_buns(sample_bun)
        for ing in sample_ingredients:
            burger.add_ingredient(ing)
        burger.remove_ingredient(1)
        assert len(burger.ingredients) == 2
        assert sample_ingredients[1] not in burger.ingredients

    def test_move_ingredient(self, sample_bun, sample_ingredients):
        burger = Burger()
        burger.set_buns(sample_bun)
        for ing in sample_ingredients:
            burger.add_ingredient(ing)
        burger.move_ingredient(2, 0)
        assert burger.ingredients[0] == sample_ingredients[2]

    def test_get_price_calculation(self, sample_bun, sample_ingredients):
        burger = Burger()
        burger.set_buns(sample_bun)
        for ing in sample_ingredients:
            burger.add_ingredient(ing)
        expected_price = sample_bun.get_price() * 2 + sum(i.get_price() for i in sample_ingredients)
        assert burger.get_price() == expected_price

    def test_get_receipt_content(self, sample_bun, sample_ingredients):
        burger = Burger()
        burger.set_buns(sample_bun)
        for ing in sample_ingredients:
            burger.add_ingredient(ing)
        receipt = burger.get_receipt()
        assert sample_bun.get_name() in receipt
        for ingredient in sample_ingredients:
            assert ingredient.get_name() in receipt
        assert str(burger.get_price()) in receipt

    def test_get_price_with_mocks(self):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = 150
        burger.set_buns(mock_bun)
        mock_ing1 = Mock()
        mock_ing1.get_price.return_value = 50
        burger.add_ingredient(mock_ing1)
        assert burger.get_price() == 350