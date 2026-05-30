from pydantic import BaseModel
from datetime import datetime

class SaleCreateDTO(BaseModel):
    folio: str
    location_id: int
    datetime: datetime
    total: float
    status: str