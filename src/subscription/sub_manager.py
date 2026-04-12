class SubscriptionManager:
    def __init__(self):
        self.name = "Free"

    def get_level_name(self):
        return self.name

    def upgrade(self):
        self.name = "Premium"

