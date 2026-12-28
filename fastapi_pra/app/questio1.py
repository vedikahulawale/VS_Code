'''Q1. Raw Student Record Cleaner (Easy --- 6 Points)
You are given messy raw student records from a training batch:
raw_records = [
    {"name": "  ram patil  ", "score": 82},
    {"name": "SHYAM JOSHI ", "score": 45},
    {"name": "  geeta rao", "score": 91},
    {"name": "arjun ", "score": 59},
]
Tasks: 1. Using a list comprehension (or dictionary
comprehension inside a list comprehension), build passed_students
containing only students with score >= 60, where each "name" is
stripped of extra whitespace and converted to Title Case
("Ram Patil"). 2. Write a function
average_score(records: list[dict]) -> float that returns the average
score of a list of records, and safely handles an empty list []
using try / except ZeroDivisionError (returning 0.0). 3. Print
passed_students, average_score(passed_students), and
average_score([]).'''

raw_records = [
    {"name": "  ram patil  ", "score": 82},
    {"name": "SHYAM JOSHI ", "score": 45},
    {"name": "  geeta rao", "score": 91},
    {"name": "arjun ", "score": 59},
]

passed_students = [
    {"name": record["name"].strip().title(), "score": record["score"]}
    for record in raw_records
    if record["score"] >= 60
]

def average_score(records: list[dict]) -> float:
    try:
        return sum(record["score"] for record in records) / len(records)
    except ZeroDivisionError:
        return 0.0

print(passed_students)
print(average_score(passed_students))
print(average_score([]))

'''Build a plain Python class BankAccount (no Pydantic yet):

Requirements: 1. __init__(self, owner: str, balance: float = 0.0)
stores owner and balance. Raise ValueError if the initial
balance < 0. 2. deposit(self, amount: float) -> float: adds amount
to balance and returns the new balance. Raise ValueError if
amount <= 0. 3. withdraw(self, amount: float) -> float: subtracts
amount from balance and returns the new balance. Raise ValueError
if amount <= 0 or if amount > self.balance
("Insufficient funds"). 4. __str__(self) -> str: returns a clean
readable summary like "BankAccount(owner='Ram', balance=1500.00)".

Verification Checks: - Create an account for "Ram" with 1000.0,
deposit 500.0, withdraw 300.0, and print the account. - Prove via
try / except ValueError that withdrawing 5000.0 and depositing
-100.0 both raise ValueError.'''
class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance

    def __str__(self) -> str:
        return f"BankAccount(owner='{self.owner}', balance={self.balance:.2f})"


account = BankAccount("Ram", 1000.0)
account.deposit(500.0)
account.withdraw(300.0)
print(account)

try:
    account.withdraw(5000.0)
except ValueError as e:
    print(e)

try:
    account.deposit(-100.0)
except ValueError as e:
    print(e)


'''You are building a lightweight text preprocessing pipeline in pure
Python OOP:

Requirements: 1. Create a parent class BaseProcessor: -
__init__(self, name: str) stores self.name. -
process(self, text: str) raises
NotImplementedError("Subclasses must implement process()"). 2. Create
child class TextCleaner(BaseProcessor) that overrides
process(self, text: str) -> str to strip leading/trailing spaces and
convert the text to lowercase. 3. Create child class
WordCounter(BaseProcessor) that overrides
process(self, text: str) -> int to return the number of words in the
cleaned text. 4. Put instances of both subclasses into a processors
list, loop over them on "   Hello AI Engineers   ", and print
f"{p.name} -> {p.process(sample)}".'''
class BaseProcessor:
    def __init__(self, name: str):
        self.name = name

    def process(self, text: str):
        raise NotImplementedError("Subclasses must implement process()")


class TextCleaner(BaseProcessor):
    def process(self, text: str) -> str:
        return text.strip().lower()


class WordCounter(BaseProcessor):
    def process(self, text: str) -> int:
        cleaned_text = text.strip().lower()
        return len(cleaned_text.split())


processors = [
    TextCleaner("Text Cleaner"),
    WordCounter("Word Counter")
]

sample = "   Hello AI Engineers   "

for p in processors:
    print(f"{p.name} -> {p.process(sample)}")
'''
Write clean Python type hints (no Pydantic yet) for the following:

Requirements: 1. Define a StrEnum named LogLevel with
INFO = "info", WARNING = "warning", ERROR = "error". 2. Write a
function
format_metric(name: ..., value: ..., unit: ... = None) -> str: -
name is a str - value can be an int or float - unit is
optional (str | None = None) - Returns "accuracy = 0.94" (when
unit is None) or "latency = 120 ms" (when unit="ms"). 3. Write a
function
log_alert(message: str, priority: Literal["low", "medium", "high"], level: LogLevel = LogLevel.INFO) -> str
that returns a formatted alert string. 4. Write a function
count_labels(labels: list[str]) -> dict[str, int] that returns a
frequency dictionary of each label. 5. Runtime Proof: Demonstrate in
2 lines why plain Python type hints are passive (e.g., passing
"not_a_number" or "critical" still executes without raising a
runtime TypeError).'''


from enum import StrEnum
from typing import Literal


class LogLevel(StrEnum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


def format_metric(
    name: str,
    value: int | float,
    unit: str | None = None
) -> str:
    if unit is None:
        return f"{name} = {value}"
    return f"{name} = {value} {unit}"


def log_alert(
    message: str,
    priority: Literal["low", "medium", "high"],
    level: LogLevel = LogLevel.INFO
) -> str:
    return f"[{level.value.upper()}] [{priority.upper()}] {message}"


def count_labels(labels: list[str]) -> dict[str, int]:
    counts = {}
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return counts


print(format_metric("accuracy", 0.94))
print(format_metric("latency", 120, "ms"))
print(log_alert("CPU usage is high", "high", LogLevel.WARNING))
print(count_labels(["AI", "ML", "AI"]))

# Runtime proof: plain type hints do not validate values.
print(format_metric("accuracy", "not_a_number"))
print(log_alert("Alert", "critical"))



'''Q5. Product Model, Lax Coercion, & Multi-Error Inspection (Easy --- 8 Points --- Step 1)
Create a Pydantic BaseModel named Product with fields: -
product_id: int - name: str - price: float - in_stock: bool

Tasks: 1. Valid Coerced Path: Validate
{"product_id": "50", "name": "Mechanical Keyboard", "price": "199.99", "in_stock": "yes"},
print the model, and print type(...) for all 4 attributes to prove
coercion happened. 2. Broken Input Path (All-at-Once Errors): Inside
try / except ValidationError as e:, test an invalid payload with at
least 3 simultaneous errors (for example: product_id=12.7 \(lossy
float\), name=101 \(int passed to str in v2\), and missing price).
Print e.error_count() and loop over e.errors() printing
err["loc"], err["type"], and err["msg"].'''

from pydantic import BaseModel, ValidationError


class Product(BaseModel):
    product_id: int
    name: str
    price: float
    in_stock: bool


valid_data = {
    "product_id": "50",
    "name": "Mechanical Keyboard",
    "price": "199.99",
    "in_stock": "yes"
}

product = Product.model_validate(valid_data)
print(product)
print(type(product.product_id))
print(type(product.name))
print(type(product.price))
print(type(product.in_stock))

invalid_data = {
    "product_id": 12.7,
    "name": 101
}

try:
    Product.model_validate(invalid_data)
except ValidationError as e:
    print("Error count:", e.error_count())
    for err in e.errors():
        print(err["loc"], err["type"], err["msg"])








from datetime import datetime, timezone
from uuid import UUID, uuid4
from pydantic import BaseModel, Field, ValidationError


class ExperimentLog(BaseModel):
    run_id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    experiment_name: str
    parent_run_id: str | None
    learning_rate: float = 0.001
    notes: str | None = None
    tags: list[str] = Field(default_factory=list)


log1 = ExperimentLog(
    experiment_name="baseline_v1",
    parent_run_id=None
)
log2 = ExperimentLog(
    experiment_name="tuned_v2",
    parent_run_id="run-001",
    notes="Best run"
)

print(log1.run_id != log2.run_id)
print(log1.tags is not log2.tags)
print(log1.model_fields_set)
print(log2.model_fields_set)

try:
    ExperimentLog(experiment_name="missing_parent")
except ValidationError as e:
    print(e)

try:
    ExperimentLog(
        experiment_name="invalid_learning_rate",
        parent_run_id=None,
        learning_rate=None
    )
except ValidationError as e:
    print(e)









from pydantic import BaseModel, Field, ValidationError


class MLTrainingConfig(BaseModel):
    epochs: int = Field(ge=1, le=500)
    batch_size: int = Field(default=32, gt=0, le=256, multiple_of=8)
    learning_rate: float = Field(gt=0.0, lt=1.0, allow_inf_nan=False)
    dropout: float = Field(
        default=0.1, ge=0.0, le=0.5, allow_inf_nan=False
    )


valid_config = MLTrainingConfig(
    epochs=1,
    learning_rate=0.001,
    dropout=0.0
)
print(valid_config)

bad_cases = [
    {"epochs": 0, "learning_rate": 0.001},
    {"epochs": 10, "batch_size": 15, "learning_rate": 0.001},
    {"epochs": 10, "learning_rate": float("nan")},
    {"epochs": 10, "learning_rate": 0.001, "dropout": float("inf")}
]

for case in bad_cases:
    try:
        MLTrainingConfig(**case)
    except ValidationError as e:
        print(e)








from typing import Annotated
from pydantic import (
    BaseModel, Field, StringConstraints, ValidationError
)


CleanName = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=2)
]

CourseCode = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        to_upper=True,
        pattern=r"^[A-Z]{2,4}-[0-9]{3}$"
    )
]

Probability = Annotated[
    float,
    Field(ge=0.0, le=1.0, allow_inf_nan=False)
]


class EvalSubmission(BaseModel):
    student_name: CleanName
    course_code: CourseCode
    scores: list[Probability] = Field(min_length=1, max_length=5)
    embedding: list[float] = Field(
        min_length=3, max_length=3, repr=False
    )


submission = EvalSubmission(
    student_name="  ram patil  ",
    course_code="  ml-204 ",
    scores=[0.85, 0.92],
    embedding=[0.1, -0.4, 0.7]
)
print(submission)
print(submission.course_code == "ML-204")
print("embedding" not in repr(submission))

try:
    EvalSubmission(
        student_name="   ",
        course_code="ML-204",
        scores=[0.8, 0.9],
        embedding=[0.1, 0.2, 0.3]
    )
except ValidationError as e:
    print(e)

try:
    EvalSubmission(
        student_name="Ram Patil",
        course_code="ML-204",
        scores=[0.8, 1.25],
        embedding=[0.1, 0.2, 0.3]
    )
except ValidationError as e:
    for err in e.errors():
        print(err["loc"])











from datetime import date
from enum import StrEnum
from typing import Literal
from uuid import UUID
from pydantic import BaseModel, PastDate, AwareDatetime, ValidationError


class Department(StrEnum):
    CS = "Computer Science"
    AI = "Artificial Intelligence"
    DS = "Data Science"


class StudentEnrollment(BaseModel):
    enrollment_id: UUID
    student_name: str
    dob: PastDate
    department: Department
    study_mode: Literal["online", "offline", "hybrid"]
    enrolled_at: AwareDatetime


valid_record = StudentEnrollment(
    enrollment_id="d15782d9-3d8f-4624-a88b-c8e836569df8",
    student_name="Ram",
    dob="2001-08-15",
    department="Artificial Intelligence",
    study_mode="hybrid",
    enrolled_at="2026-12-05T10:30:00+05:30"
)

print(valid_record)
print(type(valid_record.enrollment_id))
print(type(valid_record.dob))
print(valid_record.department == "Artificial Intelligence")

invalid_record = {
    "enrollment_id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
    "student_name": "Ram",
    "dob": "2099-01-01",
    "department": "Artificial Intelligence",
    "study_mode": "weekend",
    "enrolled_at": "2026-12-05T10:30:00"
}

try:
    StudentEnrollment.model_validate(invalid_record)
except ValidationError as e:
    for err in e.errors():
        print(err["loc"], err["type"], err["msg"])