from datetime import datetime, timezone
from dtos.product.product_response import ProductResponseDTO
#said garcia
products_data = [
    ProductResponseDTO(
        id=1,
        barcode="7501234567890",
        name="Laptop",
        description="Laptop HP",
        brand="HP",
        price=15000.00,
        stock=10,
        active=True,
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc)
    )
]