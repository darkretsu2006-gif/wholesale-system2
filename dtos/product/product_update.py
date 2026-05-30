from pydantic import BaseModel

class ProductUpdateDTO(BaseModel):
    id: int
    barcode: str
    name: str
    description: str
    brand: str
    price: float
    stock: int
    #said garcia