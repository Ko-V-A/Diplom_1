import pytest
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from unittest.mock import Mock

def test_get_price_with_mocks():
    burger = Burger()
    
    mock_bun = Mock()
    mock_bun.get_price.return_value = 150
    burger.set_buns(mock_bun)
    
    mock_ing1 = Mock()
    mock_ing1.get_price.return_value = 50
    burger.add_ingredient(mock_ing1)
    
    assert burger.get_price() == 350

@pytest.fixture
def sample_bun():
    return Bun("Test Bun", 150)

@pytest.fixture
def sample_ingredients():
    return [
        Ingredient("SAUCE", "ketchup", 50),
        Ingredient("FILLING", "cutlet", 200),
        Ingredient("FILLING", "cheese", 100),
    ]

def test_set_buns_and_add_ingredients(sample_bun, sample_ingredients):
    burger = Burger()
    burger.set_buns(sample_bun)
    assert burger.bun == sample_bun

    burger.add_ingredient(sample_ingredients[0])
    burger.add_ingredient(sample_ingredients[1])
    assert len(burger.ingredients) == 2

def test_remove_ingredient(sample_bun, sample_ingredients):
    burger = Burger()
    burger.set_buns(sample_bun)
    for ing in sample_ingredients:
        burger.add_ingredient(ing)

    burger.remove_ingredient(1)
    assert len(burger.ingredients) == 2
    assert sample_ingredients[1] not in burger.ingredients

def test_move_ingredient(sample_bun, sample_ingredients):
    burger = Burger()
    burger.set_buns(sample_bun)
    for ing in sample_ingredients:
        burger.add_ingredient(ing)

    burger.move_ingredient(2, 0)  # Перемещаем последний в начало
    assert burger.ingredients[0] == sample_ingredients[2]

def test_get_price_calculation(sample_bun, sample_ingredients):
    burger = Burger()
    burger.set_buns(sample_bun)
    for ing in sample_ingredients:
        burger.add_ingredient(ing)

    expected_price = sample_bun.get_price() * 2 + sum(i.get_price() for i in sample_ingredients)
    assert burger.get_price() == expected_price

def test_get_receipt_content(sample_bun, sample_ingredients):
    burger = Burger()
    burger.set_buns(sample_bun)
    for ing in sample_ingredients:
        burger.add_ingredient(ing)

    receipt = burger.get_receipt()

    # Проверяем, что имя булочки есть в рецепте
    assert sample_bun.get_name() in receipt

    # Проверяем, что каждый ингредиент есть в рецепте (имя и тип в нижнем регистре)
    for ingredient in sample_ingredients:
        assert ingredient.get_name() in receipt
        assert ingredient.get_type().lower() in receipt

    # Проверяем, что цена в рецепте соответствует расчету
    assert str(burger.get_price()) in receipt