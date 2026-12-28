# '''Q1. Student Information Validator (6 Points)

# Create a Pydantic model called Student.

# Requirements:
# 1. Define name as str.
# 2. Define age as int.
# 3. Define marks as float.
# 4. Create one valid student object.
# 5. Print all student details.
# 6. Try passing invalid values and observe the ValidationError.'''

# from pydantic import BaseModel
# class Student(BaseModel):
#     name:str
#     age:int
#     marks:float

# s=Student(name="v",age=12,marks="ab")
# print(s)

'''
Q2. Automatic Type Conversion (6 Points)

Create a Pydantic model called Product.

Requirements:
1. Define product_id as int.
2. Define price as float.
3. Define name as str.
4. Pass "101" as the product ID.
5. Pass "499.99" as the price.
6. Print the values and their actual Python types.
'''

from pydantic import BaseModel

class Product(BaseModel):
    product_id:int
    price:float
    name:str
p=Product(product_id="101",price="499.99",name="abc")
# print(type(p.product_id))

'''
Q3. Required and Nullable Fields (8 Points)

Create a Pydantic model called Employee.

Requirements:
1. Define name as str.
2. Define age as int.
3. Define middle_name using Optional[str].
4. Create an object with middle_name=None.
5. Create another object without providing middle_name.
6. Observe the difference between both objects.
'''
from typing import Optional
class Employee(BaseModel):
    name:str
    age:int
    middle_name:Optional[str]=None
e=Employee(name="vh",age="123",middle_name=None)
e1=Employee(name="vh",age="124")
# print(e1)

'''
Q4. Dictionary to Pydantic Model (8 Points)

You are given the following employee data:
employee_data = {    "emp_id": "101",    "name": "Rahul",    "salary": "45000.50",    "department": "IT"}



Requirements:
1. Create an Employee model.
2. Define appropriate field types.
3. Convert the dictionary into a Pydantic model using **kwargs.
4. Convert the same dictionary using model_validate().
5. Print both objects.
6. Check the actual data types.
'''
# class Employee(BaseModel):
#     emp_id:int
#     name:str
#     salary:float
#     department:str



# employee_data = {"emp_id": "101","name": "Rahul","salary": "45000.50","department": "IT"}

# e=Employee(**employee_data)
# print(e)

'''
Q5. Handle Multiple Validation Errors (10 Points)

Create a Pydantic model called Product.

Requirements:
1. Define product_id as int.
2. Define name as str.
3. Define price as float.
4. Define quantity as int.
5. Pass invalid values for three fields.
6. Handle the exception using try-except.
7. Print the error message.
'''
# from pydantic import ValidationError
# class Product(BaseModel):
#     product_id:int
#     name:str
#     price:float
#     quantity:int
# try:
#     p=Product(product_id="er",name=123,price="a",quantity=12)
#     print(p)
# except ValidationError as e:
#     print("error")
#     print(e.error_count())

'''
Q6. Extract and Count Validation Errors (10 Points)

Create a Pydantic model called Student.

Requirements:
1. Define name as str.
2. Define age as int.
3. Define marks as float.
4. Pass invalid values for multiple fields.
5. Use errors() to extract error details.
6. Print loc, type, msg, and input.
7. Use error_count() to print the total number of errors.
'''
from pydantic import BaseModel,ValidationError
class Student(BaseModel):
    name:str
    age:int
    marks:float
try:
    s=Student(name=123,age="a",marks=67.0)
except ValidationError as err:
    e_d=err.errors()
    for e in e_d:
        print("location:",e["loc"])
        print("type:",e["type"])
        print("msg",e["msg"])
        print("input:",e["input"])
        print("-"*30)
    print("Total Error count:",err.error_count())


'''
Q7. Strict Employee Data Validator (12 Points)

Create a Pydantic model called Employee.

Requirements:
1. Define emp_id as a strict integer.
2. Define name as a string.
3. Define salary as a strict float.
4. Define age as a strict integer.
5. Create one object with correct data types.
6. Create another object using string values for integer fields.
7. Handle the validation errors.
8. Compare the results.

'''
# from pydantic import Field
# class Employee(BaseModel):
#     emp_id:int
#     name:str
#     salary:float=Field(strict=True)
    
from pydantic import BaseModel

class Student(BaseModel):
    subjects: list[str] 

s1 = Student(subjects=[])
s2 = Student(subjects=[])

s1.subjects.append("Python")
s2.subjects.append("j")

print(s1.subjects)
print(s2.subjects)
























# '''
# try writing a small product(basemodel) in your notebook with field
# '''

# from pydantic import BaseModel,ValidationError


# class Product(BaseModel):
#     p_id:int
#     name:str
#     price:float
#     s:bool

# try:
#     p=Product(p_id="50",price="199.9a",s="1")
# except ValidationError as e:
#     print(e.error_count())

