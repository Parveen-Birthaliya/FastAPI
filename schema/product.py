from pydantic import BaseModel,Field,AnyUrl,field_validator,model_validator,computed_field, EmailStr
from typing import List, Dict,Annotated,Literal,Optional
from uuid import UUID
from datetime import datetime

class Seller(BaseModel):
    seller_id:UUID 
    name:Annotated[str,Field(min_length=3,
                              max_length=50,
                              title="Seller Name",
                              
                              examples=["Realme X9 Pro","Apple Model X"])]
    description:Annotated[str,Field(max_length=200,
                              title="Product Description",
                              description="Brief desciption about the product ",
                              )
                              ]
    email :EmailStr
    website:AnyUrl

    @field_validator("email", mode="after")
    @classmethod
    def validate_email_input(cls, value:EmailStr):
        valid_domain = [
    "mistore.in",
    "realmeofficial.in",
    "samsungindia.in",
    "lenovostore.in",
    "asusexclusive.in",
    "hpworld.in",
    "applestoreindia.in",
    "dellexclusive.in",
    "oneplusstore.in",
    "sonycenter.in",
    "miindia.in",
    "realmeindia.in",
    "samsungstore.in",
    "appleindia.in",
    "dellstore.in",
    "asusindia.in",
    "hpstore.in",
    "oneplusindia.in",
    "lenovoindia.in",
    "sonyindia.in" ]
        
        domain = value.split("@")[-1].lower()
        if domain not in valid_domain:
            raise ValueError(f"The email contains invalid domain :{domain}")
        
        return value

class dimensionCM(BaseModel):
    length:Annotated[float,Field(ge=0,strict=True,description="length of the product")]
    width:Annotated[float,Field(ge=0,strict=True,description="width of the product")]
    height:Annotated[float,Field(ge=0,strict=True,description="height of the product")]


class Product(BaseModel):
    id:UUID 
    sku: Annotated[str,Field(min_length=5,
                              max_length=30,
                              title="SKU",
                              description="Stock Keeping Unit",
                              examples=["LENO-364GB-006","Ven-783-002"])]
    name:Annotated[str,Field(min_length=3,
                              max_length=50,
                              title="Product Name",
                              description="Readable Product Name",
                              examples=["Realme X9 Pro","Apple Model X"])]
    description:Annotated[str,Field(max_length=200,
                              title="Product Description",
                              description="Brief desciption about the product ",
                              )
                              ]
    category:Annotated[str,Field(min_length=3,
                                 max_length=30,
                              title="Product Category",
                              description="Product categories like mobiles/laptops/electronics"
                              )
                              ]
    brand :Annotated[str,Field(min_length=3, max_length=30,examples=["Apple","Sumsung"])]
    price : Annotated[float,Field(gt=0,strict=True, description="Base Price (INR)")]
    currency : Literal["INR"] ="INR"
    discount_percent: Annotated[int,Field(le=90,
                                          ge=0,description="Discount in Percent(0-90)"),] = 0
    stock : Annotated[int,Field(ge=0, description="Number of Unit of the product in Stock")]
    is_active:Annotated[
        bool,Field(description="Is product active")
        ]
    rating : Annotated[
        float, Field(ge=0,le=5,description="Rating from customer")
        ] 
    tags : Annotated[
        Optional[List[str]], Field(default=None, max_length=10,description="Upto 10 tags")
        ]
    
    image_urls : Annotated[
        Optional[List[AnyUrl]], Field(default=None, max_length=2,description="image links of the product")
        ]
    
    
    dimensions_cm:dimensionCM
    seller:Seller
    created_at:datetime

    @field_validator("sku", mode="after")
    @classmethod
    def validate_sku_input(cls, value:str):
        
        if "-" not in value:
            raise ValueError("SKU must have '-' " )
        
        last = value.split("-")[-1]
        if not (len(last) ==3 and last.isdigit()):
            raise ValueError("Last 3 character must be digit like -234")
        
        return value
    
    @model_validator(mode="after")
    def business_rule_validate(cls, model:"Product"):
        if model.stock ==0 and model.is_active == True :
            raise ValueError("When stock is 0 then Product can't be active")
        
        if model.discount_percent >0 and model.rating ==0:
            raise ValueError("For discounted Product there must be rating ")
        
        return model 
    
    @computed_field 
    @property
    def final_price(self) -> float:
        return round(self.price*(1-self.discount_percent/100),2)
    

    @computed_field 
    @property
    def volume_in_cm3(self) -> float:
        d = self.dimensions_cm
        return round(d.length*d.width*d.height,2)   


class SellerUpdate(BaseModel):
    name:Optional[str]= Field(min_length=3,max_length=60)
    email :Optional[EmailStr]
    website:Optional[AnyUrl]

    @field_validator("email", mode="after")
    @classmethod
    def validate_email_input(cls, value:EmailStr):
        valid_domain = [
    "mistore.in",
    "realmeofficial.in",
    "samsungindia.in",
    "lenovostore.in",
    "asusexclusive.in",
    "hpworld.in",
    "applestoreindia.in",
    "dellexclusive.in",
    "oneplusstore.in",
    "sonycenter.in",
    "miindia.in",
    "realmeindia.in",
    "samsungstore.in",
    "appleindia.in",
    "dellstore.in",
    "asusindia.in",
    "hpstore.in",
    "oneplusindia.in",
    "lenovoindia.in",
    "sonyindia.in" ]
        
        domain = value.split("@")[-1].lower()
        if domain not in valid_domain:
            raise ValueError(f"The email contains invalid domain :{domain}")
        
        return value

class dimensionCMUpdate(BaseModel):
    length:Optional[float]
    width:Optional[float]
    height:Optional[float]

class ProductUpdate(BaseModel):
    name:Optional[str] = Field(min_length=3 , max_length=60)
    description:Optional[str] = Field(min_length=3 , max_length=200)
    category:Optional[str]
    brand :Optional[str]
    price :Optional[float]= Field(gt=0)
    currency : Optional[Literal["INR"]]
    discount_percent: Optional[float]= Field(gt=0 , le=90)
    stock : Optional[int]
    is_active:Optional[bool]
    rating :Optional[float]=Field(gt=0, le=5)
    tags : Optional[List[str]] = Field(max_length=10)
    image_urls : Optional[List[AnyUrl]]
    dimensions_cm:Optional[dimensionCMUpdate]
    seller:Optional[SellerUpdate]
    

    
    @model_validator(mode="after")
    def business_rule_validate(cls, model:"Product"):
        if model.stock ==0 and model.is_active == True :
            raise ValueError("When stock is 0 then Product can't be active")
        
        if model.discount_percent >0 and model.rating ==0:
            raise ValueError("For discounted Product there must be rating ")
        
        return model 
    
    @computed_field 
    @property
    def final_price(self) -> float:
        return round(self.price*(1-self.discount_percent/100),2)
    

    @computed_field 
    @property
    def volume_in_cm3(self) -> float:
        d = self.dimensions_cm
        return round(d.length*d.width*d.height,2)   


