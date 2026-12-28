'''
Q1. Student Information (Basic  5 Points)

Create a function student_info() that accepts:
- name as a string.
- age as an integer.
- percentage as a float.
- is_passed as a boolean.
'''
d={}
def student_info(name:str,age:int,percentage:float,is_passed:bool):
    d["name"]=name
    d["age"]=age
    d["percentage"]=percentage
    d["is_passed"]=is_passed
    print(d)

student_info("xy",23,90,True)


'''Q2. Calculate Total Marks (Basic  5 Points)

Create a function calculate_total().

Requirements:
1. Accept three integer parameters.
2. Calculate their total.
3. Return an integer.
4. Add parameter and return type hints.'''

def calculate_total(sub1:int,sub2:int,sub3:int)->int:
    s=sub1+sub2+sub3
    return s
print(calculate_total(50,50,50))

'''
Q3. Process Student Names (Basic  5 Points)

Create a function process_names().

Requirements:
1. Accept a list of strings.
2. Convert every name into title case.
3. Return a new list of strings.
4. Do not modify the original list
'''
def process_names(name:list[str]):
    l=[]
    for i in name:
        l.append(i.title())
    return l
print(process_names(["xy","ab","abc"]))

"""
Q4. Product Price Dictionary (Intermediate – 8 Points)

Create a function calculate_prices(). 

Requirements:
1. Accept a dictionary with string keys and integer values.
2. Calculate the total price.
3. Return the total as an integer.
4. Use appropriate generic type hints.

"""

def calculate_prices(p:dict[str,int])->int:
    t=0
    for k,v in p.items():
        t=t+v
    print(f"Total {t}")


calculate_prices({
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1500,
    "Monitor": 12000
})


'''
Q5. Employee ID Processor (Intermediate  8 Points)

Create a function process_employee_id().

Requirements:
1. Accept an employee ID that can be either an integer or a string.
2. If the ID is an integer, convert it into a string.
3. If it is a string, convert it into uppercase.
4. Return a string.
5. Use Union Type Hints.

'''
def process_employee_id(emp_id:int|str)->str:
    if type(emp_id)==int:
        emp_id=str(emp_id)
        emp_id=emp_id.upper()
    else:
        emp_id=emp_id.upper()
    print(emp_id)

process_employee_id("abc")

'''
Q6. Optional Middle Name (Intermediate  8 Points)

Create a function full_name().

Requirements:
1. Accept first name as a string.
2. Accept middle name as a string or None.
3. Accept last name as a string.
4. If middle name is provided, include it.
5. Otherwise, return only first and last name.
6. Use Optional Type Hints.
'''
from typing import Optional
def full_name(first_name:str,middle_name:Optional[str],last_name:str):
    if middle_name is not None:
        return f"{first_name} {middle_name} {last_name}"
    else:
        return f"{first_name} {last_name}"
print(full_name("Ram",None,"yx"))





































