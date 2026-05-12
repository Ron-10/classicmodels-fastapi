from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import crud, schemas
from ..database import get_db
from ..logger import logger

router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

@router.get("/", response_model=List[schemas.CustomerOut])
def read_customers(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    logger.info(f"API: GET /customers?skip={skip}&limit={limit}")
    customers = crud.get_customers(db, skip=skip, limit=limit)
    return customers

@router.get("/{id}", response_model=schemas.CustomerOut)
def read_customer(id: int, db: Session = Depends(get_db)):
    logger.info(f"API: GET /customers/{id}")
    customer = crud.get_customer(db, customer_id=id)
    if customer is None:
        logger.error(f"API: Customer with ID={id} not found")
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@router.post("/", response_model=schemas.CustomerOut, status_code=status.HTTP_201_CREATED)
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(get_db)):
    logger.info(f"API: POST /customers - Creating customer {customer.customerName}")
    return crud.create_customer(db, customer=customer)

@router.put("/{id}", response_model=schemas.CustomerOut)
def update_customer(id: int, customer: schemas.CustomerUpdate, db: Session = Depends(get_db)):
    logger.info(f"API: PUT /customers/{id}")
    updated_customer = crud.update_customer(db, customer_id=id, customer_update=customer)
    if updated_customer is None:
        logger.error(f"API: Customer with ID={id} not found for update")
        raise HTTPException(status_code=404, detail="Customer not found")
    return updated_customer

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(id: int, db: Session = Depends(get_db)):
    logger.info(f"API: DELETE /customers/{id}")
    deleted_customer = crud.delete_customer(db, customer_id=id)
    if deleted_customer is None:
        logger.error(f"API: Customer with ID={id} not found for deletion")
        raise HTTPException(status_code=404, detail="Customer not found")
    return None

@router.post(
    "/bulk",
    response_model=list[schemas.CustomerOut],
    status_code=201
)
def create_bulk_customers(
    payload: schemas.BulkCustomerCreate,
    db: Session = Depends(get_db)
):

    return crud.create_multiple_customers(
        db,
        payload.customers
    )