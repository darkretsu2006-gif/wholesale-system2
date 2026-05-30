from pydantic import BaseModel
from datetime import datetime

class SaleUpdateDTO(BaseModel):
    id: int
    folio: str
    location_id: int
    datetime: datetime
    total: float
    status: str