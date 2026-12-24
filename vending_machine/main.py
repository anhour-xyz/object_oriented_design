from vending_machine.machine import Machine
from vending_machine.item import Item
from vending_machine.coins import Coins

def main():
    vm = Machine("1")
    coke = Item("A1", "Coke", 50)
    water = Item("A2", "Water", 21)
    chip = Item("B1", "Chip", 10)

    vm.inventory.add_item("A1", coke, 5)
    vm.inventory.add_item("A2", water, 10)
    vm.inventory.add_item("B1", chip, 3)

    # Success Purchase
    vm.select_item("A1")
    vm.insert_coins(Coins.QUARTER)
    print(f"Current balance: {vm.balance}")
    res = vm.insert_coins(Coins.QUARTER)
    if res:
        item, change = res
        print(f"Dispensed: {item.get_name()}")
        print(f"Change: {change}")

    print(f"Remaning stock: {vm.inventory.stock_map["A1"]}")
    
    # Cancel Transaction
    vm.select_item("A1")
    vm.insert_coins(Coins.QUARTER)
    refund = vm.cancel()
    print(f"Refund: {refund}")

    # Invalid Operation
    vm.select_item("A2")
    vm.insert_coins(Coins.DIME)
    vm.insert_coins(Coins.DIME)
    print(f"Current balance: {vm.balance}")
    res = vm.insert_coins(Coins.DIME)
    if not res:
        raise ValueError("Insufficient balance")
    else:
        item, change = res
        print(f"Dispensed: {item.get_name()}")
        print(f"Change: {change}")
    print(f"Remaning stock: {vm.inventory.stock_map["A2"]}")


if __name__ == "__main__":
    main()
