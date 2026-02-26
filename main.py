class Shop:
    def __init__(self, name, adress):
        self.name = name
        self.adress = adress

    def open(self):
        print('Do\'kon ochildi')


class OnlineShop(Shop):
    def __init__(self, name, adress, website):
        super().__init__(name, adress)
        self.website = website

    def open(self):
        super().open()
        print(f"Sayt manzili: {self.website}")


d = OnlineShop("miumiu","Uzbekistan", "html/shop/miumiu")
d.open()
