from fastapi import FastAPI

from routes import client_api
from routes import location_api
from routes import product_api
from routes import sale_api
from routes import sale_detail_api

app = FastAPI(
    title="Wholesale System",
    description="API Service",
    version="1.0.0"
)

# Endpoint de entrada o de raíz
@app.get("/")
def read_root():
    return {"Hello": "World"}

# Endpoints
app.include_router(client_api.router)
app.include_router(location_api.router)
app.include_router(product_api.router)
app.include_router(sale_api.router)
app.include_router(sale_detail_api.router)
#said garcia