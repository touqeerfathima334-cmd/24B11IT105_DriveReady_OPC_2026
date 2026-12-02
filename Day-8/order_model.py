from pydantic import BaseModel

class CakeOrder(BaseModel):
    name: str
    item: str
    qty: int
    date: str
    eggless: bool
    total: int