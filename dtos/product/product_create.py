from pydantic import BaseModel

class ProductCreateDTO(BaseModel):
    barcode: str
    name: str
    description: str
    brand: str
    price: float
    stock: int
    #said garcia