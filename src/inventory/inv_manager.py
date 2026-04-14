class StockItem:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

class Stock:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)

    def decrease_stock(self, name, amount):
        for item in self.items:
            if item.name == name and item.amount >= amount:
                item.amount -= amount
                return

    def increase_stock(self, name, amount):
        for item in self.items:
            if item.name == name:
                item.amount += amount
                return


