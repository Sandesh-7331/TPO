from pydantic import BaseModel

class Address(BaseModel):
    city: str
    zip_code: str

class Customer(BaseModel):
    name: str
    address: Address

data = {
    "name": "Alice",
    "address": {"city": "Mumbai","zip_code": "10001"
    }
}

customer = Customer(**data)
print(customer.address.city)

