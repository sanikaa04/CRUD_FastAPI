from fastapi import FastAPI
from models import Product    
from database import sessionmaker , engine
import database_model   


app = FastAPI()

database_model.Base.metadata.create_all(bind=engine)
@app.get("/")
async def read_root():
    return {"Hello": "World"}   


products = [
    Product(id=1, name="Phone", price=699.99, description="A smartphone", quantity=50),
    Product(id=2, name="Laptop", price=999.99, description="A laptop", quantity=30),
    Product(id=3, name="Tablet", price=399.99, description="A tablet", quantity=20),
]

def init_db():
    db=sessionmaker(autocommit=False, autoflush=False, bind=engine)

    count = db.query(database_model.Product).count()

    if count == 0:
     for product in products:
       db.add(database_model.Product(**product.model_dump()))
         
         
     db.commit()


init_db()

@app.get("/products")
async def get_all_products():
    #create a object for session
   
    return products  

@app.get("/products/{id}")
def get_product_by_id(id : int):
    for product in products:
        if product.id == id:
            return product
    return None 


@app.post("/products")
def add_product(product: Product):
    products.append(product)
    return product


@app.put("/products")
def update_product(id: int, updated_product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = updated_product
            return "product added successfully"
        
@app.delete("/products")
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "product deleted successfully"   