class Item:
    def __init__(self, item_id: str, name: str, price: int):
        self.item_id = item_id
        self.name = name
        self.price = price

    def get_name(self):
        return self.name

    def get_price(self):
        return self.price

    