from fastapi import FastAPI, HTTPException,Query,Path
from service.products import get_all_products, get_product_by_id,add_product, remove_product,change_product
from schema.product import Product,ProductUpdate
from uuid import uuid4,UUID
from datetime import datetime

app = FastAPI()

@app.get("/")
def root():
    return {"Welcome to":" The FastAPI World",
            " Real World or Imaginary World":" This is Fully real world"}


@app.get("/products")
def list_products(
    name:str = Query(
        default=None,
        min_length=1,
        max_length=50,
        description="Search product by there name (case insenstive)"
    ),
    sort_by_price:bool = Query(default=False,description="Sort Product By Price"),
    order : str = Query(default="asc",description="Sort order when sort by price = true (asc,dsc)"),

    limit: int = Query(
        default=10,
        ge = 1,
        le=100,
        description="Number of Items to return"
    ),
    offset: int = Query(
        default=0,
        ge = 0,
        description="Pagination Offset"
    )

):
    products = get_all_products()

    if name:
        striped_name = name.strip().lower() 
        products =  [p for p in products if striped_name in p.get("name", "").lower()]

        if not products:
            raise HTTPException(status_code=404, detail=f"product not found with name = {name}")
        
    total = len(products)

    return {"total":total,
            "items":products[offset:limit+offset]}
'''
@app.get("/products/{product_id}")
def read_product(product_id: str):
    product = get_product_by_id(product_id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product
'''

@app.post("/product",status_code=201)
def create_product(product:Product):
    product_dict = product.model_dump(mode="json")
    product_dict["id"] = str(uuid4())
    product_dict["created_at"] = datetime.utcnow().isoformat()+"Z"

    try:
        add_product(product_dict)
    except ValueError as e:
        raise HTTPException(status_code=400,detail=str(e))

    return product.model_dump(mode="json")

@app.delete("/products/{product_id}")
def delete_product(product_id: UUID = Path(..., description="Product UUID")):
    try:
        res = remove_product(str(product_id))
        return res
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    

@app.put("/products/{product_id}")
def update_product(product_id: UUID = Path(..., description="Product UUID"),
                   payload :ProductUpdate = ...,):
    try:
        update_product = change_product(str(product_id), payload.model_dump(mode ="json", exclude_unset= True))
        return update_product
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
