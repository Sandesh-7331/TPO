from pydantic import BaseModel , EmailStr, Field
'''
class Product(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0, lt=100, description="Must be greater than zero")
    contact_email: EmailStr

item = Product(title="Laptop", price=99.56, contact_email="sales@example.com")

print(item)
print(item.model_dump())
'''

class Teacher(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    salary: float = Field(gt=0, lt=90000, description="Must be greater than zero")
    email: EmailStr

item1 = Teacher(name="John Doe", salary=50000, email="john.doe@example.com")

print(item1)
print(item1.model_dump())