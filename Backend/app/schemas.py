from pydantic import BaseModel, Field
from typing import Optional


class ListingCreate(BaseModel):
    business_name: str = Field(..., min_length=1, max_length=255)
    category: str = Field(..., min_length=1, max_length=100)
    city: str = Field(..., min_length=1, max_length=100)
    address: Optional[str] = "Not Available"
    phone: Optional[str] = "Not Available"
    source: str = Field(default="Justdial", max_length=50)


class CountMetric(BaseModel):
    label: str
    count: int


class BulkInsertResponse(BaseModel):
    message: str
    inserted_count: int