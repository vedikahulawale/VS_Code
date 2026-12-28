# Q1. Employee Numeric Validation
# Create an Employee model using BaseModel.

# Requirements:
# 1. employee_id: Integer greater than 0 and less than or equal to 1000.
# 2. age: Integer greater than or equal to 18.
# 3. salary: Integer greater than 15000.
# 4. experience: Integer between 0 and 40.
# 5. batch_size: Integer that must be a multiple of 8.
# Tasks:
# - Create one valid employee object.
# - Create one invalid employee object.
# - Handle the validation error.
from pydantic import BaseModel,Field,ValidationError

# class Employee(BaseModel):
#     emp_id:int=Field(gt=0,le=1000)
#     salary:int=Field(gt=15000)
#     experience:int=Field(ge=0,le=40)
#     batch_size:int=Field(multiple_of=8)

# try:
#     e1=Employee(emp_id=1,salary=200000,experience=34,batch_size=16)
#     print(e1)
# except ValidationError as e:
#     print(e.error_count())
#     print(e.errors())
# ----------------------------------------------------------------------------
# Q2. Product Price Validation
# Create a Product model.

# Requirements:
# 1. product_name: String with minimum 3 and maximum 30 characters.
# 2. price: Decimal with maximum 7 digits and 2 decimal places.
# 3. quantity: Use PositiveInt.
# 4. discount: Float greater than or equal to 0 and less than 100.
# Tasks:
# - Create two valid products.
# - Try an invalid price.
# - Display the validation error.

# from pydantic import PositiveInt
# from decimal import Decimal

# class Product(BaseModel):
#     product_name:str=Field(min_length=3,max_length=30)
#     price:Decimal=Field(max_digits=7,decimal_places=2)
#     quantity:PositiveInt
#     discount:float=Field(ge=0,lt=100)

# try:
#     p=Product(product_name="aioi",price=17778.22,quantity=3,discount=3)
#     print(p)
# except ValidationError as e:
#     print(e.errors())

# ------------------------------------------------------------------------------------------------
# Q3. Student String Validation
# Create a Student model.

# Requirements:
# 1. name: Remove leading and trailing whitespace.
# 2. Convert the name into uppercase.
# 3. Name must contain at least 3 characters.
# 4. email: Validate using a regular expression.
# 5. country: Convert into lowercase.
# 6. product_code: Must follow the format ABC123 (3 uppercase letters followed by 3 digits).
# Tasks:
# - Create a valid student.
# - Print all transformed values.
# - Try an invalid product code.


# from pydantic import BaseModel,Field,StringConstraints
# from typing import Annotated

# Name=Annotated[
#     str,StringConstraints(
#         strip_whitespace=True,
#         to_upper=True,
#         min_length=3
#     )
# ]
# C=Annotated[
#     str,StringConstraints(
#         to_lower=True
#     )
# ]

# class Student(BaseModel):
#     name:Name
#     email:str
#     country:C
#     product_code:str=Field(pattern=r"^[A-Z]{3}[0-9]{3}$")

# s=Student(name="irei",email="fdjgd",country="ewllewQ",product_code="ABN123")
# print(s)


# Q4. Student Marks List Validation
# Create a Student model.

# Requirements:
# 1. name: String.
# 2. marks: List of integers.
# 3. Minimum 3 and maximum 5 marks.
# 4. Every mark must be between 0 and 100.
# 5. Every mark must be a strict integer (no automatic conversion from strings).

# from pydantic import BaseModel,Field
# from typing import Annotated
# M=Annotated[int,
#             Field(ge=0,le=100,strict=True)]
# class Student(BaseModel):
#     name:str
#     marks:list[M]=Field(min_length=3,max_length=5)
# s1=Student(name="v",marks=[12,34,56])
# print(s1)
# s2=Student(name="re",marks=[23,46,89])
# print(s2)

# Q5. User Account Management
# Create a User model.

# Requirements:
# 1. user_id: Integer and frozen.
# 2. username: String with minimum 3 characters.
# 3. password: Hide it from the model representation using repr=False.
# 4. api_token: Exclude it from serialization using exclude=True.
# 5. age: Strict integer.
# Tasks:
# - Create a user object.
# - Print the model.
# - Print model_dump().
# - Try changing user_id.
# - Try changing username.

# from pydantic import BaseModel,Field

# class User(BaseModel):
#     user_id:int=Field(frozen=True)
#     username:str=Field(min_length=3)
#     password:int=Field(repr=False)
#     api_token:int=Field(exclude=True)
#     age:int=Field(strict=True)
# u1=User(user_id=1,username="jfkj",password=21021,api_token=9329,age=34)
# print(u1)
# print(u1.model_dump())


# ---------------------------------------------------------------------------------------------------------------

# Q6. Model Serialization Practice
# Create an Employee model.

# Requirements:
# 1. name: String.
# 2. age: Integer.
# 3. city: String with default value "Pune".
# 4. email: Optional string with default value None.
# 5. salary: Positive integer.
# Tasks:
# 1. Create an employee without providing city and email.
# 2. Use model_dump().
# 3. Use model_dump_json().
# 4. Use include to display only name and salary.
# 5. Use exclude_none=True.
# 6. Use exclude_unset=True.
# Explain the difference between exclude_none and exclude_unset.

# from pydantic import BaseModel,Field,PositiveInt

# class Employee(BaseModel):
#     name:str
#     age:int
#     city:str=Field(default="Pune")
#     email:str|None=Field(default=None)
#     salary:PositiveInt

# try:
#     e1=Employee(name="vedika",age=12,salary=233)
#     print(e1)
#     r=e1.model_dump()
#     print(r)
#     j=e1.model_dump_json()
#     print(j)
# except ValidationError as e:
#     print(e.error_count())

# ---------------------------------------------------------------------------------------------------------------
from pydantic import BaseModel

class OrderItem(BaseModel):
    name: str
    price: float

class O(BaseModel):
    customer: str
    i: list[OrderItem]

o = O(
    customer="Ram",
    i=[
        {"name": "Book", "price": 500},
        {"name": "Pen", "price": 100}
    ]
)

print(o)



