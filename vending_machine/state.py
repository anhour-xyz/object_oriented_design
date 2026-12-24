from abc import ABC, abstractmethod
from vending_machine.coins import Coins

class VendingMachineState(ABC):
    def __init__(self, machine):
        self.machine = machine

    @abstractmethod
    def select_item(self,machine, item_id:str):
        pass

    @abstractmethod
    def insert_coins(self,machine, coin:Coins):
        pass

    @abstractmethod
    def dispense_item(self):
        pass

    @abstractmethod
    def cancel(self,machine):
        pass

class IdleState(VendingMachineState):
    def select_item(self, item_id:str):
        item = self.machine.inventory.get_item(item_id)
        if self.machine.inventory.stock_map.get(item_id,0) <= 0:
            raise ValueError("Item out of stock")
        self.machine.selected_item = item
        self.machine.set_state(ItemSelectedState(self.machine))

    def insert_coins(self,coin:Coins):
        raise ValueError("Select an item first")

    def dispense_item(self):
        raise ValueError("No item selected")

    def cancel(self):
        return 0


class ItemSelectedState(VendingMachineState):

    def select_item(self, machine, item_id):
        raise ValueError("Item already selected")

    def insert_coins(self,coin:Coins):
        self.machine.set_state(HasMoneyState(self.machine))
        return self.machine.insert_coins(coin)

    def dispense_item(self):
        raise ValueError("Insert coins first")

    def cancel(self):
        self.machine.reset()
        return 0


class HasMoneyState(VendingMachineState):
    def select_item(self, item_id: str):
        raise ValueError("Item already selected")

    
    def insert_coins(self,coin:Coins):
        self.machine.balance += coin.value
        item = self.machine.selected_item
        price = item.get_price()
        if self.machine.balance >= price:
            return self.dispense_item()
        else:
            return None

    def dispense_item(self):
        item = self.machine.selected_item
        change = self.machine.balance - item.get_price() 
        self.machine.inventory.reduce_item(item.item_id)
        self.machine.reset()
        return [item, change]

    def cancel(self):
        refund = self.machine.balance
        self.machine.reset()
        return refund
    

    


    

    
    