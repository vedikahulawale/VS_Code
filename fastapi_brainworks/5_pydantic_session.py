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
# s={"name":"xyz","age":12,"address":{"city":"mumbai","state":"mh","pincode":"3233223"}}

m=Student.model_validate({"name":"xyz","age":12,"address":{"city":"mumbai","state":"mh","pincode":"3233223"}})
print(m.address.city)


d=m.model_dump()
print(d)

r=m.model_dump(exclude={"address":{"pincode"}})
print(r)

print("-"*50)

# -------------------------------------------------------------------------------------------------------

# Q7. List of Nested Models
# Create two models:

# OrderItem
# - product_name: string
# - price: float
# - quantity: integer
# - internal_cost: float
# Order
# - customer_name: string
# - order_id: UUID
# - items: list of OrderItem
# Tasks:
# 1. Create an order with at least 3 products.
# 2. Print the complete order.
# 3. Calculate the total order amount (price × quantity).
# 4. Convert the order into a dictionary.
# 5. Exclude internal_cost from every product using __all__.

from pydantic import BaseModel
from uuid import UUID,uuid4

class OrderItem(BaseModel):
    product_name:str
    price:float
    quantity:int
    internal_cost:float

class Order(BaseModel):
    customer_name:str
    order_id:UUID
    items:list[OrderItem]

data={"customer_name":"xy1","order_id":str(uuid4()),"items":[{"product_name":"laptop","price":3,"quantity":10,"internal_cost":3277.9},{"product_name":"keybord","price":2,"quantity":20,"internal_cost":88277.9},{"product_name":"mouse","price":1,"quantity":70,"internal_cost":3277.9}]}

m=Order.model_validate(data)
# print(m)

total = sum(i.price * i.quantity for i in m.items)
print("total_order_amount:", total)

print("")
d=m.model_dump()
print("dictionary:",d)

ex=m.model_dump(exclude={"item":{
    "__all__":{"internal_cost"}
}})
print(ex)

print("-"*50)
# -----------------------------------------------------------------------------------------------

# Q8. Advanced Serialization Challenge
# Create a User model with:
# - username: string
# - email: string
# - role: string (default = "User")
# - phone: optional string (default = None)
# - city: string (default = "Pune")
# - is_active: boolean (default = True)

# Create two objects:
# u1 = User(
#     username="Ram",
#     email="ram@gmail.com"
# )

# u2 = User(
#     username="Shyam",
#     email="shyam@gmail.com",
#     role="Admin",
#     phone=None,
#     city="Mumbai"
# )


# Tasks:
# 1. Print normal serialization for both objects.
# 2. Apply exclude_none=True.
# 3. Apply exclude_defaults=True.
# 4. Apply exclude_unset=True.
# 5. Compare the outputs of all three parameters.

from pydantic import BaseModel,Field

class User(BaseModel):
    username:str
    email:str
    role:str=Field(default="User")
    phone:str|None=Field(default=None)
    city:str=Field(default="Pune")
    is_active:bool=Field(default=True)

u1 = User(
    username="Ram",
    email="ram@gmail.com"
)
print(u1)
print("-"*20)
u2 = User(
    username="Shyam",
    email="shyam@gmail.com",
    role="Admin",
    phone=None,
    city="Mumbai"
)
print(u2)
print("-"*20)
print("Model--->Dictinary")
print(u1.model_dump())
print(u2.model_dump())

print("-"*10)
print("Model--->json")
print(u1.model_dump_json())
print(u2.model_dump_json())

print("-"*10)
print(u1.model_copy())

print("-"*20)
# 2. Apply exclude_none=True.
print(u1.model_dump(exclude_none=True))

# 3. Apply exclude_defaults=True.
print(u1.model_dump(exclude_defaults=True))

# 4. Apply exclude_unset=True.
print(u1.model_dump(exclude_unset=True))

print("-"*50)

# Q9. Nested Model + TypeAdapter + Filtering
# Create these models:

# Department
# - department_name: string
# - location: string
# Employee
# - employee_id: UUID
# - name: string
# - salary: float
# - department: Department
# Tasks:
# 1. Create at least 3 employee records.
# 2. Validate the list using TypeAdapter.
# 3. Print all employee names and department names.
# 4. Convert all records into JSON-compatible dictionaries.
# 5. Exclude the department location from every employee.
# 6. Print the final output.

from pydantic import BaseModel,TypeAdapter
from uuid import UUID,uuid4

class  Department(BaseModel):
    department_name:str
    location:str

class Employee(BaseModel):
    employee_id: UUID=Field(default_factory=uuid4)
    name: str
    salary:float
    department: Department

# 1. Create at least 3 employee records.
emps=[{"name":"emp1","salary":1.1,"department":{"department_name":"IT","location":"xxxx"}},
      {"name":"emp2","salary":2.1,"department":{"department_name":"IT","location":"xxxx"}},
      {"name":"emp3","salary":4.1,"department":{"department_name":"IT","location":"xxxx"}}]
a=TypeAdapter(list[Employee])
s=a.validate_python(emps)

# 3. Print all employee names and department names.

for i in s:
    print(i.name,i.department.department_name)

# 4. Convert all records into JSON-compatible dictionaries.

for i in s:
    r=i.model_dump(mode="json")
    print(r)

# 5. Exclude the department location from every employee.

for i in s:
    print(i.model_dump(exclude={"department":"location"}))

# 6. Print the final output.
result = a.dump_python(
    s,
    mode="json",
    exclude={"department": {"location"}}
)

print(result)

print("-"*59)
# -------------------------------------------------------------------------------------------------------------------
# Q10. Real-World API Response Challenge
# Imagine you are building an e-commerce API.

# Create these models:

# Product
# - product_id: UUID
# - name: string
# - price: float
# - stock: integer
# - internal_cost: float
# Customer
# - name: string
# - email: string
# Order
# - order_id: UUID
# - customer: Customer
# - products: list of Product
# - delivery_date: date
# - discount: optional float (default = None)
# Tasks:
# 1. Create an order with one customer and at least 3 products.
# 2. Print the complete order.
# 3. Calculate the total product price.
# 4. Convert the order into a JSON-compatible dictionary.
# 5. Exclude internal_cost from all products.
# 6. Exclude None values.
# 7. Generate formatted JSON using model_dump_json(indent=2).
# 8. Explain why internal_cost should not be included in a public API response.
from pydantic import BaseModel,Field,TypeAdapter
from uuid import UUID,uuid4
from datetime import date

class  Product(BaseModel):
    product_id: UUID=Field(default_factory=uuid4)
    name: str
    price: float
    stock: int
    internal_cost: float

class Customer(BaseModel):
    name: str
    email: str

class Order(BaseModel):
    order_id:UUID=Field(default_factory=uuid4)
    customer:Customer
    products:list[Product]
    delivery_date: date
    discount: float|None=Field(default = None)

p=Product(name="abc",price=382,stock=23,internal_cost=484.9)
print(p)

# 1. Create an order with one customer and at least 3 products.

o=[{"customer":{"name":"abc","email":"abc@gmail.com"},"products":[{"name":"p1","price":61.9,"stock":89,"internal_cost":67.8},{"name":"p2","price":62.9,"stock":89,"internal_cost":67.8},{"name":"p3","price":63.9,"stock":89,"internal_cost":67.8}],"delivery_date":"2000-02-01"}]
a=TypeAdapter(list[Order])
d=a.validate_python(o)
print(d)
print("*"*20)

# 2. Print the complete order.

print(d)
print("*"*20)
# 3. Calculate the total product price.

r=sum(j.price for i in d for j in i.products )

        
print("total product price: ", r)

# 4. Convert the order into a JSON-compatible dictionary.
for i in d:
    r=i.model_dump(mode="json")
    print(r)

# 5. Exclude internal_cost from all products.
for i in d:
    e=i.model_dump(exclude={"products":{
        "__all__":{"internal_cost"}
        }})
    print(e)
    print("*"*20)

# 6. Exclude None values.
for i in d:
    e=i.model_dump(exclude_none=True)
    print(e)

#  7. Generate formatted JSON using model_dump_json(indent=2).
for i in d:
    j=i.model_dump_json(indent=2)
    print(j)





















# --------------------------------------------------------------------------------------------------------------
