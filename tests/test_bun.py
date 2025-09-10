from praktikum.bun import Bun

# Не использовал здесь добавление через class,
# т.к. метод небольшой и, как вариант реализации,
# для покрытия на 100% много проверок не требуется.
def test_bun_name_and_price():
    bun = Bun("test bun", 123.45)
    assert bun.get_name() == "test bun"
    assert bun.get_price() == 123.45