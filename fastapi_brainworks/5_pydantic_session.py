# Q1. Student Data Validation
# Create a Student model with these fields:
# - name: string
# - age: integer
# - gpa: float
# - dob: date
# - id: UUID
# Tasks:
# 1. Create a Python dictionary containing student information.
# 2. Validate the dictionary using model_validate().
# 3. Print the student object.
# 4. Print the type of the returned object.


from pydantic import BaseModel,PastDate
from uuid import UUID
class Student(BaseModel):
    name:str
    age:int
    gpa:float
    dob:PastDate
    id:UUID

s={"name":"vedika","age":12,"gpa":12.34,"dob":"2012-02-02","id":"123e4567-e89b-12d3-a456-426614174000"}
d=Student.model_validate(s)
print(d)
print(type(d))
print(type(s))
print(type(Student))
print("-"*50)
# --------------------------------------------------------------------------------------------------------------
# Q2. JSON Validation
# Create an Employee model with:
# - name: string
# - salary: float
# - department: string
# Tasks:
# 1. Create a JSON string containing employee information.
# 2. Validate it using model_validate_json().
# 3. Print the validated object.
# 4. Try passing an invalid salary and observe the validation error.

from pydantic import BaseModel

class Employee(BaseModel):
    name:str
    salary:float
    department:str

j='{"name":"vedika","salary":12121.21,"department":"IT"}'
d=Employee.model_validate_json(j)
print(d)
print("-"*50)
# ----------------------------------------------------------------------------------------------------------
# Q3. Model Serialization
# Create a Product model with:
# - name: string
# - price: float
# - manufacturing_date: date
# - product_id: UUID
# Tasks:
# 1. Create a product object.
# 2. Convert it into a Python dictionary.
# 3. Convert it into a JSON-compatible dictionary.
# 4. Convert it into a JSON string.
# 5. Print the type of the manufacturing date in both dictionary formats.
from pydantic import BaseModel
from datetime import date
import json
class Product(BaseModel):
    name:str
    price:float
    manufacturing_date:date
    product_id:UUID
p=Product(name="xyz",price=23.45,manufacturing_date="2001-02-02",product_id="123e4567-e89b-12d3-a456-426614174000")
d=p.model_dump()
dj=p.model_dump(mode="json")
j=p.model_dump_json()

print(type(d["manufacturing_date"]))
print(type(dj["manufacturing_date"]))
parsed_j = json.loads(j)
print(type(parsed_j["manufacturing_date"]))
print("-"*50)
# ---------------------------------------------------------------------------------------------------------------------------
# Q4. Filtering Model Exports
# Create a UserProfile model with:
# - username: string
# - email: string
# - role: string (default = "Student")
# - phone: optional string (default = None)
# - city: optional string (default = None)
# Create this object:
# u = UserProfile(
#     username="Ram",
#     email="ram@gmail.com",
#     city="Pune"
# )


# Tasks:
# 1. Print all fields using model_dump().
# 2. Export only username and email using include.
# 3. Exclude email using exclude.
# 4. Remove None values.
# 5. Remove default values.
# 6. Remove unset fields.

from pydantic import BaseModel,EmailStr,Field
class UserProfile(BaseModel):
    username:str
    email:EmailStr
    role:str=Field(default=None)
    phone:str|None=Field(default=None)
    city:str|None=Field(default=None)

u = UserProfile(
    username="Ram",
    email="ram@gmail.com",
    city="Pune"
)

r=u.model_dump()
print(r)
print(type(r))

d=u.model_dump(include={"username","email"})
print(d)

e=u.model_dump(exclude={"email"})
print(e)

n=u.model_dump(exclude_none=True)
print(n)

de=u.model_dump(exclude_defaults=True)
print(de)
nu=u.model_dump(exclude_unset=True)
print(nu)

print("-"*50)
# --------------------------------------------------------------------------------------------------------------
# Q5. JSON File + TypeAdapter
# Create an Employee model with:
# - id: UUID
# - name: string
# - joining_date: date
# - salary: float
# - department: string
# Tasks:
# 1. Create a JSON file named employees.json containing at least 5 employee records.
# 2. Read the file using Path.read_text().
# 3. Create a TypeAdapter for a list of employees.
# 4. Validate the JSON using validate_json().
# 5. Print all employee names and salaries.

from pydantic import BaseModel,TypeAdapter
from uuid import UUID
from datetime import date
from pathlib import Path


class Employee(BaseModel):
    id:UUID
    name:str
    joining_date:date
    salary:float
    department:str


f=Path(r"employees.json").read_text()
a=TypeAdapter(list[Employee])
s=a.validate_json(f)
print(s)
print(type(s))
print("-"*50)
# --------------------------------------------------------------------------------------------------------------
# Q6. Nested Models
# Create two models:

# Address
# - city: string
# - state: string
# - pincode: string
# Student
# - name: string
# - age: integer
# - address: Address
# Tasks:
# 1. Create a Student object using a nested dictionary.
# 2. Print the complete student object.
# 3. Access the city using dot notation.
# 4. Convert the student into a dictionary.
# 5. Exclude only the pincode from the output.
from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state:str
    pincode:str

class Student(BaseModel):
    name:str
    age:int
    address:Address













# --------------------------------------------------------------------------------------------------------------
