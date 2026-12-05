from pydantic import BaseModel, EmailStr, Field, ValidationError

class Student(BaseModel):
    name: str = Field(min_length=3, max_length=10)
    email: EmailStr
    age: int = Field(gt=18, lt=100, description="Must be greater than 18")

try:
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    age = int(input("Enter your age: "))

    item = Student(name=name, email=email, age=age)
    print(item)
    print(item.model_dump())

except ValidationError as e:
    print("Validation error:")
    print(e)


