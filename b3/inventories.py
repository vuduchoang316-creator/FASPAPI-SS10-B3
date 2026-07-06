from sqlalchemy.orm import Session
from model3 import InventoryModel


def create_inventory(db:Session,warehouse_code:str,location:str):
    new_inventory = InventoryModel(
        warehouse_code = warehouse_code.upper(),
        location = location.title()
    )
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)
    return new_inventory



def get_all_inventory(db:Session):
    list_inventory = db.query(InventoryModel).all()
    return list_inventory

def get_inventory_bt_wh_code(db:Session,wh_code:str):
    inventory = db.query(InventoryModel).filter(InventoryModel.warehouse_code == wh_code.upper()).first()
    return inventory