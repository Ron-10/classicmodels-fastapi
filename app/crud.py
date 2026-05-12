from sqlalchemy.orm import Session
from . import models, schemas
from .logger import logger

def get_customers(db: Session, skip: int = 0, limit: int = 10):
    logger.info(f"CRUD: Fetching customers with skip={skip} and limit={limit}")
    return db.query(models.Customer).offset(skip).limit(limit).all()

def get_customer(db: Session, customer_id: int):
    logger.info(f"CRUD: Fetching customer with ID={customer_id}")
    return db.query(models.Customer).filter(models.Customer.customerNumber == customer_id).first()

def create_customer(db: Session, customer: schemas.CustomerCreate):
    logger.info(f"CRUD: Creating new customer: {customer.customerName}")
    db_customer = models.Customer(**customer.model_dump())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

def update_customer(db: Session, customer_id: int, customer_update: schemas.CustomerUpdate):
    logger.info(f"CRUD: Updating customer with ID={customer_id}")
    db_customer = get_customer(db, customer_id)
    if not db_customer:
        logger.warning(f"CRUD: Customer with ID={customer_id} not found for update")
        return None
    
    update_data = customer_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_customer, key, value)
    
    db.commit()
    db.refresh(db_customer)
    return db_customer

def delete_customer(db: Session, customer_id: int):
    logger.info(f"CRUD: Deleting customer with ID={customer_id}")
    db_customer = get_customer(db, customer_id)
    if not db_customer:
        logger.warning(f"CRUD: Customer with ID={customer_id} not found for deletion")
        return None
    
    db.delete(db_customer)
    db.commit()
    return db_customer

def create_customers_bulk(db: Session, customers: list[schemas.CustomerCreate]):
    logger.info(f"CRUD: Creating {len(customers)} customers in bulk")
    
    db_customers = []
    for customer in customers:
        db_customers.append(models.Customer(**customer.model_dump()))
    
    db.add_all(db_customers)
    db.commit()
    
    # Refresh to get the generated customerNumber for each new customer
    for db_customer in db_customers:
        db.refresh(db_customer)
        
    logger.info(f"CRUD: Successfully created {len(db_customers)} customers")
    return db_customers
