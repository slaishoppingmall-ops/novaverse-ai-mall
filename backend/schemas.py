from pydantic import BaseModel
class ProductOut(BaseModel):
    id:int; title:str; category:str; price:float; currency:str; affiliate_url:str
    class Config: orm_mode = True

class ClickIn(BaseModel):
    user_id:int|None=None; plaza:str; product_id:int; source:str