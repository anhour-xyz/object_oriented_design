from vending_machine.item import Item

class Inventory:
    def __init__(self):
        self.item_map: dict[str,Item] = {}
        self.stock_map: dict[str,int] = {}

    def add_item(self, item_id:str, item: Item, quantity: int):
        self.item_map[item_id] = item
        self.stock_map[item_id]  = self.stock_map.get(item_id, 0) + quantity

    def get_item(self, item_id:str):
        if item_id in self.item_map:
            return self.item_map[item_id] 
        raise ValueError("Not found item")

    def reduce_item(self,item_id:str):
        if item_id in self.stock_map:
            if self.stock_map[item_id] >= 1:
                self.stock_map[item_id] -= 1
                return
        raise ValueError("Item out of stock")