import uuid
from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from database import complaints
from models import Complaint, ComplaintStatus

router = APIRouter()


@router.post("/complaints")
def submit_complaint(complaint: Complaint):
    complaint_id = f"CMP-{uuid.uuid4().hex[:8].upper()}"
    complaint_data = {
        "complaint_id": complaint_id,
        "title": complaint.title,
        "category": complaint.category,
        "location": complaint.location,
        "description": complaint.description,
        "priority": complaint.priority,
        "image": complaint.image,
        "status": "Pending",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    complaints.insert_one(complaint_data)
    return {
        "message": "Complaint submitted successfully.",
        "complaint_id": complaint_id,
        "status": "Pending",
    }


@router.get("/complaints")
def get_all_complaints():
    results = list(complaints.find({}, {"_id": 0}))
    return {"complaints": results}


@router.get("/complaints/{complaint_id}")
def get_complaint(complaint_id: str):
    record = complaints.find_one({"complaint_id": complaint_id}, {"_id": 0})
    if not record:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return record


@router.put("/complaints/status")
def update_complaint_status(update: ComplaintStatus):
    result = complaints.update_one(
        {"complaint_id": update.complaint_id},
        {"$set": {"status": update.status}},
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return {
        "message": "Complaint status updated successfully.",
        "complaint_id": update.complaint_id,
        "status": update.status,
    }
