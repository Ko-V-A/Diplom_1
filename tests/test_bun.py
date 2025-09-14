from praktikum.bun import Bun

class TestBun:
    def test_get_name(self):
        bun = Bun("test bun", 123.45)
        assert bun.get_name() == "test bun"

    def test_get_price(self):
        bun = Bun("test bun", 123.45)
        assert bun.get_price() == 123.45