from pydantic import BaseModel

class Productschema(BaseModel):
    name: str
    price: float
    description: str
    quantity: int
    id: int