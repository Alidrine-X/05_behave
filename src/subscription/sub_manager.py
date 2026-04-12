class SubscriptionManager:
    def __init__(self):
        self.name = "Free"
        self.price = 0

    def get_level_name(self):
        return self.name

    def get_level_price(self):
        return self.price

    def upgrade(self):
        if self.name == "Free":
            self.name = "Premium"
            self.price = 100
        else:
            self.name = "Ultra Deluxe"
            self.price = 150

