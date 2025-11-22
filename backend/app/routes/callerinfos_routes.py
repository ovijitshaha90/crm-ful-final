from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from app.controllers import post_category_controller
from app.database import get_db
# from app.schemas import TodoCreate, TodoUpdate
from app import models, schemas, auth_utils
from sqlalchemy import desc, and_
from datetime import datetime
from sqlalchemy.exc import SQLAlchemyError
from fastapi.responses import StreamingResponse
import csv
import io



router = APIRouter()

@router.get("/")
def list_all(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    user_id: int = Depends(auth_utils.get_current_user),
    start_date: str | None = Query(None, description="Filter from this date (YYYY-MM-DD)"),
    end_date: str | None = Query(None, description="Filter until this date (YYYY-MM-DD)"),
    month: str | None = Query(None, description="Filter until this date (YYYY-MM)"),
    district: str | None = Query(None, description="Filter by district"),
    nationality: str | None = Query(None, description="Filter by nationality (National or Rohingya)"),
    db: Session = Depends(get_db)
    ):
    offset = (page - 1) * limit
    query = db.query(models.Callerinfos)
    if start_date and end_date:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        query = query.filter(models.Callerinfos.created_at.between(start, end))
    # 🔹 Filter by nationality
    if nationality:
        query = query.filter(models.Callerinfos.nationality.ilike(nationality))
     # 🔹 Filter by month (e.g., 2025-09)
    if month:
        try:
            year, month_num = map(int, month.split('-'))
            start_month = datetime(year, month_num, 1)
            if month_num == 12:
                end_month = datetime(year + 1, 1, 1)
            else:
                end_month = datetime(year, month_num + 1, 1)
            query = query.filter(models.Callerinfos.created_at.between(start_month, end_month))
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid month format. Use YYYY-MM")

    # 🔹 Filter by district (case-insensitive)
    if district:
        query = query.filter(models.Callerinfos.district.ilike(f"%{district}%"))
    total = query.count() 
    data = query.order_by(desc(models.Callerinfos.id)).offset(offset).limit(limit).all()
    return {
        "page": page,
        "limit": limit,
        "total": total,
        "pages": (total + limit - 1) // limit,  # total pages
        "items": data
    }

@router.get("/single/{id}")
def get_item(id: str, user_id: int = Depends(auth_utils.get_current_user),db: Session = Depends(get_db)):
    category = db.query(models.Callerinfos).filter(models.Callerinfos.id == id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Referrals with '{id}' not found"
        )
    return category

@router.post("/")
def create_item(data: schemas.Callerinfo, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    try:
        if data.age is None:
            data.age = 0
        
        if data.age <10:
            data.age_category = "below 10"
        elif 10 <= data.age <= 14:
            data.age_category = "10-14"
        elif 15 <= data.age <= 19:
            data.age_category = "15-19"
        else:
            data.age_category = "Above 20"

        if data.nationality == 'National':
            data.camp = ''
        else :
            data.thana = ''
        
        user = db.query(models.Users).filter(models.Users.id == user_id).first()
        data.user_id = user_id
        data.data_inputted_by = f"{user.first_name} {user.last_name}"
        data.data_verified_by = f"{user.first_name} {user.last_name}"
        data.data_verified_date = datetime.utcnow()

        data = data.model_dump()
        if data['risk_assessment'] == "":
            data['risk_assessment'] = data['risk_assessment_o']
            data.pop('risk_assessment_o')
        else:
            data.pop('risk_assessment_o')
            
        qData = models.Callerinfos(**data, created_at=datetime.utcnow(),
        updated_at=datetime.utcnow())
        db.add(qData)
        db.commit()
        db.refresh(qData)
        return qData
    except SQLAlchemyError as e:
        db.rollback()  # 🔹 Rollback if commit fails
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")

    except Exception as e:
        db.rollback()  # 🔹 Rollback for any other error
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

@router.put("/{id}")
def update_item(id: int, data: schemas.Callerinfo, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    try:
        if data.age is None:
            data.age = 0
        
        if data.age <10:
            data.age_category = "below 10"
        elif 10 <= data.age <= 14:
            data.age_category = "10-14"
        elif 15 <= data.age <= 19:
            data.age_category = "15-19"
        else:
            data.age_category = "Above 20"

        if data.nationality == 'National':
            data.camp = ''
        else :
            data.thana = ''
        
        

        data = data.model_dump()
        if data['risk_assessment'] == "":
            data['risk_assessment'] = data['risk_assessment_o']
            data.pop('risk_assessment_o')
        else:
            data.pop('risk_assessment_o')
        data.pop('user_id')
        data['data_verified_date'] = datetime.fromisoformat(data['data_verified_date'])
        record = db.query(models.Callerinfos).filter(models.Callerinfos.id == id).first()
        if not record:
            raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Referrals with id {id} not found"
        )
        for key, value in data.items():
                setattr(record, key, value)
        record.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(record)
        return data
    except SQLAlchemyError as e:
        db.rollback()  # 🔹 Rollback if commit fails
        raise HTTPException(status_code=400, detail=f"Database error: {str(e)}")

    except Exception as e:
        db.rollback()  # 🔹 Rollback for any other error
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")


@router.delete("/{id}")
def delete_item(id: int, user_id: int = Depends(auth_utils.get_current_user), db: Session = Depends(get_db)):
    qData = db.query(models.Callerinfos).filter(models.Callerinfos.id == id).first()
    if not qData:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Referrals with id {id} not found"
        )

    # check ownership
    # if db_post.user_id != user_id:
    #     raise HTTPException(
    #         status_code=status.HTTP_403_FORBIDDEN,
    #         detail="Not authorized to delete this post"
    #     )

    db.delete(qData)
    db.commit()

    return qData


@router.get("/download")
def export_callerinfos(
    start_date: str | None = None,
    end_date: str | None = None,
    nationality: str | None = None,
    db: Session = Depends(get_db),
    user_id: int = Depends(auth_utils.get_current_user)
):
    query = db.query(models.Callerinfos)

    # 🔹 Apply filters
    if start_date and end_date:
        query = query.filter(models.Callerinfos.created_at.between(start_date, end_date))

    if nationality:
        query = query.filter(models.Callerinfos.nationality == nationality)

    results = query.order_by(desc(models.Callerinfos.id)).all()

    # 🔹 Create CSV in memory
    output = io.StringIO()
    writer = csv.writer(output)

    if nationality == "Rohingya":
        # Write header row
        writer.writerow(["Sl", "Date", "Caller ID", "Telephone", "Name", "Called Helpline Before",	"Locality",	"Camp", "Sex",	"Age",	"Age Category",	"Medication",	"Medication Details",	"Therapeutics service",	"Therapeutics Details",	"Problem Description",	"Symptom",	"Action Taken",	"Risk Assessment",	"Issue of Counseling",	"Reffred service",	"Reason for Reffred",	"Service Center",	"Call duration",	"Marital status",	"Counseling service rating",	"How did you hear",	"Call types", "Data inputted by", "Data verified by",	"Data verified date",	"Created At"])
    else:
        writer.writerow(["Sl", "Date", "Caller ID", "Telephone", "Name", "Called Helpline Before",	"Locality",	"Thana", "Sex",	"Age",	"Age Category",	"Medication",	"Medication Details",	"Therapeutics service",	"Therapeutics Details",	"Problem Description",	"Symptom",	"Action Taken",	"Risk Assessment",	"Issue of Counseling",	"Reffred service",	"Reason for Reffred",	"Service Center",	"Call duration",	"Marital status",	"Counseling service rating",	"How did you hear",	"Call types", "Data inputted by", "Data verified by",	"Data verified date",	"Created At"])

    # Write data rows
    for row in results:
        writer.writerow([
            row.id,
            row.created_at.strftime("%Y-%m-%d"),
            row.caller_id,
            row.telephone,
            row.name,
            row.called_helpline_before,
            row.district,
            row.camp if row.nationality == "Rohingya" else row.thana,
            row.sex,
            row.age,
            row.age_category,
            row.medication,
            row.medication_details,
            row.therapeutics_service,
            row.therapeutics_service_details,
            row.problem_description,
            row.symptom,
            row.action_taken,
            row.risk_assessment,
            row.issue_of_counseling,
            row.reffred_service,
            row.reason_for_reffred,
            row.service_center_name,
            row.call_duration,
            row.marital_status,
            row.counseling_service_rating,
            row.how_did_you_hear,
            row.call_types,
            row.data_inputted_by,
            row.data_verified_by,
            row.data_verified_date,
            row.created_at.strftime("%Y-%m-%d %I:%M %p"),
        ])

    output.seek(0)
    headers = {
        'Content-Disposition': 'attachment; filename="callerinfos.csv"'
    }

    return StreamingResponse(output, media_type="text/csv", headers=headers)


@router.get("/download-summary")
def export_summary_csv(
    month: str | None = Query(None, description="Filter until this date (YYYY-MM)"),
    district: str | None = Query(None, description="Filter by district"),
    nationality: str | None = None,
    db: Session = Depends(get_db),
    user_id: int = Depends(auth_utils.get_current_user)
):
    query = db.query(models.Callerinfos)

    # 🔹 Apply filters
    if month:
        try:
            year, month_num = map(int, month.split('-'))
            start_month = datetime(year, month_num, 1)
            if month_num == 12:
                end_month = datetime(year + 1, 1, 1)
            else:
                end_month = datetime(year, month_num + 1, 1)
            query = query.filter(models.Callerinfos.created_at.between(start_month, end_month))
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid month format. Use YYYY-MM")
    if nationality:
        query = query.filter(models.Callerinfos.nationality == nationality)
    if district:
        query = query.filter(models.Callerinfos.district.ilike(f"%{district}%"))

    results = query.order_by(desc(models.Callerinfos.id)).all()

    # 🔹 Prepare categories
    categories = ["10-14", "15-19", "20-24", "25+"]

    # 🔹 Initialize counts
    male_counts = {cat: 0 for cat in categories}
    female_counts = {cat: 0 for cat in categories}

    # 🔹 Count data
    for row in results:
        if row.sex and row.age_category in categories:
            if row.sex.lower() == "male":
                male_counts[row.age_category] += 1
            elif row.sex.lower() == "female":
                female_counts[row.age_category] += 1

    # 🔹 Totals
    male_total = sum(male_counts.values())
    female_total = sum(female_counts.values())
    total_per_age = {cat: male_counts[cat] + female_counts[cat] for cat in categories}
    grand_total = male_total + female_total

    # 🔹 Create CSV in memory
    output = io.StringIO()
    writer = csv.writer(output)

    # Header row
    writer.writerow(["Sex"] + categories + ["Total"])

    # Data rows
    writer.writerow(["Male"] + [male_counts[cat] for cat in categories] + [male_total])
    writer.writerow(["Female"] + [female_counts[cat] for cat in categories] + [female_total])
    writer.writerow(["Total"] + [total_per_age[cat] for cat in categories] + [grand_total])

    output.seek(0)

    headers = {
        'Content-Disposition': 'attachment; filename="callerinfos_summary.csv"'
    }

    return StreamingResponse(output, media_type="text/csv", headers=headers)