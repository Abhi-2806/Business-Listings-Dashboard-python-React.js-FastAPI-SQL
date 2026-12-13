from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List

from .database import engine, Base, get_db
from .models import ListingMaster
from .schemas import ListingCreate, CountMetric, BulkInsertResponse

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Business Listings Dashboard API",
    description="FastAPI + SQL Server (SSMS) backend for business directory analytics",
    version="1.0.0"
)

# Allow React frontend to call these endpoints
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return {"status": "ok", "database": "SQL Server (SSMS)", "message": "API is running"}


# 1. Bulk Insert Scraped Listings API
@app.post("/listings/bulk", response_model=BulkInsertResponse)
def bulk_insert_listings(listings: List[ListingCreate], db: Session = Depends(get_db)):
    if not listings:
        raise HTTPException(status_code=400, detail="Payload cannot be empty")

    db_objects = [
        ListingMaster(
            business_name=item.business_name.strip(),
            category=item.category.strip(),
            city=item.city.strip(),
            address=item.address.strip() if item.address else "Not Available",
            phone=item.phone.strip() if item.phone else "Not Available",
            source=item.source.strip() if item.source else "Justdial",
        )
        for item in listings
    ]

    db.bulk_save_objects(db_objects)
    db.commit()

    return BulkInsertResponse(
        message="Listings inserted successfully",
        inserted_count=len(db_objects)
    )


# 2A. City-wise Business Count
@app.get("/dashboard/city-wise", response_model=List[CountMetric])
def get_city_wise_count(db: Session = Depends(get_db)):
    rows = (
        db.query(ListingMaster.city, func.count(ListingMaster.id).label("count"))
        .group_by(ListingMaster.city)
        .order_by(func.count(ListingMaster.id).desc())
        .all()
    )
    return [CountMetric(label=row[0], count=row[1]) for row in rows]


# 2B. Category-wise Business Count
@app.get("/dashboard/category-wise", response_model=List[CountMetric])
def get_category_wise_count(db: Session = Depends(get_db)):
    rows = (
        db.query(ListingMaster.category, func.count(ListingMaster.id).label("count"))
        .group_by(ListingMaster.category)
        .order_by(func.count(ListingMaster.id).desc())
        .all()
    )
    return [CountMetric(label=row[0], count=row[1]) for row in rows]


# 2C. Source-wise Business Count
@app.get("/dashboard/source-wise", response_model=List[CountMetric])
def get_source_wise_count(db: Session = Depends(get_db)):
    rows = (
        db.query(ListingMaster.source, func.count(ListingMaster.id).label("count"))
        .group_by(ListingMaster.source)
        .order_by(func.count(ListingMaster.id).desc())
        .all()
    )
    return [CountMetric(label=row[0], count=row[1]) for row in rows]