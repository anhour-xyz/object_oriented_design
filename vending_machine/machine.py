from vending_machine.item import Item
from vending_machine.coins import Coins
from vending_machine.inventory import Inventory
from vending_machine.state import VendingMachineState, IdleState

class Machine:
    def __init__(self,machine_id:str):
        self.machine_id = machine_id
        self.inventory = Inventory()
        self.state: VendingMachineState = IdleState(self)
        self.selected_item = None
        self.balance = 0

    def set_state(self, state):
        self.state = state

    def select_item(self,item_id:str):
        return self.state.select_item(item_id)

    def insert_coins(self,coin:Coins):
        return self.state.insert_coins(coin)

    def dispense_item(self):
        return self.state.dispense_item()

    def cancel(self):
        return self.state.cancel()

    def reset(self):
        self.selected_item = None
        self.balance = 0
        self.set_state(IdleState(self))




    