from pydantic import BaseModel, ConfigDict
from typing import Optional


class CustomerBase(BaseModel):

    customerName: str
    contactLastName: str
    contactFirstName: str
    phone: str
    addressLine1: str
    addressLine2: Optional[str] = None
    city: str
    state: Optional[str] = None
    postalCode: Optional[str] = None
    country: str

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "customerName": "Zenitsu Electronics",
                "contactLastName": "Karki",
                "contactFirstName": "Roney",
                "phone": "+9779812345678",
                "addressLine1": "Mechinagar-12",
                "addressLine2": "Charali",
                "city": "Jhapa",
                "state": "Koshi",
                "postalCode": "44600",
                "country": "Nepal"
            }
        }
    )


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(BaseModel):

    customerName: Optional[str] = None
    contactLastName: Optional[str] = None
    contactFirstName: Optional[str] = None
    phone: Optional[str] = None
    addressLine1: Optional[str] = None
    addressLine2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postalCode: Optional[str] = None
    country: Optional[str] = None

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "customerName": "Updated Electronics",
                "city": "Kathmandu"
            }
        }
    )


class CustomerOut(CustomerBase):

    customerNumber: int

    model_config = ConfigDict(
        from_attributes=True
    )

class BulkCustomerCreate(BaseModel):

    customers: list[CustomerCreate]