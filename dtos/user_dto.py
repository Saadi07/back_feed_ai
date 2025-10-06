from pydantic import BaseModel
from datetime import datetime

class User(BaseModel):
    first_name: str | None
    last_name: str | None
    email: str 
    password: str
    created_at: datetime | None

class Company(User):
    company_name:str
    company_address: str | None
    company_phone: str | None
    company_website: str | None
    industry_type: str
    employees_strength: str


