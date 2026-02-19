from typing import List, Dict,Optional
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "Temp.json"

def load_product() -> List[Dict]:
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"{DATA_FILE} not found")

    with open(DATA_FILE, "r") as f:
        return json.load(f)

def get_all_products() -> List[Dict]:
    return load_product()

def get_product_by_id(product_id: str) -> Optional[Dict]:
    products = load_product()

    for product in products:
        if product["id"] == product_id:
            return product

    return None

def save_product(products:List[Dict]) -> None:
    with open(DATA_FILE, "w",encoding="utf-8" ) as f:
        json.dump(products,f,indent=2, ensure_ascii=False)


def add_product(product:Dict) -> Dict:
    products = get_all_products()

    if any(p["sku"] == product["sku"] for p in products):
        raise ValueError("SKU alreadu exits")
    
    products.append(product)

    save_product(products)
    return product
    
def remove_product(id: str) -> str:
    products = get_all_products()
    for idx, p in enumerate(products):
        if p["id"] == str(id):
            deleted = products.pop(idx)
            save_product(products)
            return {"message": "Product deleted successfully", "data": deleted}

        
    
def change_product(product_id:str,update_data=Dict):
    products = get_all_products()
    for index, product in enumerate(products):
        if product["id"] == product_id:
            for key,value in update_data.items():
                
                if value is None:
                    continue

                if isinstance(value, dict) and isinstance(product.get(key), dict):
                    product[key].update(value)
                else:
                    product[key]=value


            products[index] = product
            save_product(products)  
            return product
    raise ValueError("Product not found")
     
   