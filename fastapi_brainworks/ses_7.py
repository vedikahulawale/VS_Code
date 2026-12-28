
from typing import List, Optional, Union, Annotated
from typing_extensions import Annotated as TypingAnnotated
from pydantic import (
    BaseModel,
    Field,
    BeforeValidator,
    field_validator,
    model_validator,
    field_serializer
)


# 1. UserSignup: Field Validator + Model Validator

class UserSignup(BaseModel):
    username: str
    password: str
    confirm_password: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, value):
        if len(value) < 8:
            raise ValueError("Password must contain at least 8 characters")

        if not any(char.isdigit() for char in value):
            raise ValueError("Password must contain at least one digit")

        return value

    @model_validator(mode="after")
    def validate_passwords(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")

        return self


# 2. Reusable CleanTagList: BeforeValidator

def clean_tags(value):
    if isinstance(value, str):
        value = value.split(",")

    if isinstance(value, list):
        if not all(isinstance(tag, str) for tag in value):
            return value

        cleaned = []
        for tag in value:
            tag = tag.strip().lower()

            if tag and tag not in cleaned:
                cleaned.append(tag)

        return cleaned

    return value


CleanTagList = Annotated[
    List[str],
    BeforeValidator(clean_tags)
]


class Student(BaseModel):
    name: str
    tags: CleanTagList


# 3. PredictionLog: Field Serializer

class PredictionLog(BaseModel):
    label: str
    confidence: Optional[float] = None

    @field_serializer(
        "confidence",
        when_used="json-unless-none"
    )
    def serialize_confidence(self, value):
        return round(value, 3)


# Testing all three models

print("----- User Signup -----")

user = UserSignup(
    username="vedika",
    password="python123",
    confirm_password="python123"
)

print(user)


print("\n----- Clean Tag List -----")

student = Student(
    name="Vedika",
    tags=" Python, SQL, python, FastAPI, SQL "
)

print(student.tags)


print("\n----- Prediction Log -----")

prediction = PredictionLog(
    label="Cat",
    confidence=0.987654
)

print(prediction.model_dump_json())

prediction_none = PredictionLog(
    label="Dog"
)

print(prediction_none.model_dump_json())
