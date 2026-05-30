from fastapi import HTTPException
from starlette import status
from datetime import datetime, timezone
#said garcia
from dtos.product.product_response import ProductResponseDTO
from dtos.product.product_create import ProductCreateDTO
from dtos.product.product_update import ProductUpdateDTO

from simulations.products_data import products_data

products = products_data

class ProductService:

    @staticmethod
    def get_products():
        return [p for p in products if p.active]

    @staticmethod
    def find_product(product_id: int):

        product = next((p for p in products if p.id == product_id), None)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        return product

    @staticmethod
    def create_product(dto: ProductCreateDTO):

        product_id = max((p.id for p in products), default=0) + 1

        now = datetime.now(timezone.utc)

        product = ProductResponseDTO(
            id=product_id,
            barcode=dto.barcode,
            name=dto.name,
            description=dto.description,
            brand=dto.brand,
            price=dto.price,
            stock=dto.stock,
            active=True,
            created_at=now,
            updated_at=now
        )

        products.append(product)

        return product

    @staticmethod
    def update_product(dto: ProductUpdateDTO):

        product = ProductService.find_product(dto.id)

        product.barcode = dto.barcode
        product.name = dto.name
        product.description = dto.description
        product.brand = dto.brand
        product.price = dto.price
        product.stock = dto.stock
        product.updated_at = datetime.now(timezone.utc)

        return product

    @staticmethod
    def delete_product(product_id: int):

        product = ProductService.find_product(product_id)

        product.active = False
        product.updated_at = datetime.now(timezone.utc)

        return product