from fastapi import FastAPI,Depends,HTTPException,status
from pydantic import BaseModel
from sqlalchemy import text
from database3 import get_db
from inventories import create_inventory,get_all_inventory,get_inventory_bt_wh_code
from sqlalchemy.orm import Session

app = FastAPI()

class CreateInventory (BaseModel):
    warehouse_code:str
    location:str

@app.get('/test')
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return{
            'message' : "Success!"
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    
@app.get('/inventories')
def get_all(db:Session = Depends(get_db)):
    list_inventory = get_all_inventory(db)
    return {
        "message":"Success",
        "data": list_inventory
    }

@app.post('/inventories')
def create_inventorys(create_inventorys : CreateInventory,db:Session = Depends(get_db)):
    try:
        existing_inventory = get_inventory_bt_wh_code(db,create_inventorys.warehouse_code)
        if existing_inventory:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Inventory with warehouse already exists."
            )
        create_inventorys = create_inventory(db,create_inventorys.warehouse_code,create_inventorys.location)
        return{
            "message":"Success",
            "data":create_inventorys
        }
    except HTTPException as httperror:
        raise httperror

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
