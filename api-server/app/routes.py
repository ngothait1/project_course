import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from shared.db import SessionLocal
from shared.models import RequestStatus
from .kafka_producer import send_message

log = logging.getLogger("api")
router = APIRouter()

class UserRequest(BaseModel):
    text: str

class RequestResponse(BaseModel):
    request_id: int

class ResultResponse(BaseModel):
    status: str
    result: str = None

@router.post("/request", response_model=RequestResponse)
def send_user_request(request: UserRequest):
    with SessionLocal() as db:

        db_request = RequestStatus(status="in_progress")
        db.add(db_request)
        db.commit()
        db.refresh(db_request)

        send_message("user_requests", {
            "request_id": db_request.id,
            "text": request.text
        })

        return RequestResponse(request_id=db_request.id)

@router.get("/result/{request_id}", response_model=ResultResponse)
def get_request_result(request_id: int):
    with SessionLocal() as db:
        db_request = db.query(RequestStatus).filter(RequestStatus.id == request_id).first()

        if not db_request:
            raise HTTPException(status_code=404, detail="Request not found")

        if db_request.status == "done":
            result = db_request.result
            db.delete(db_request)
            db.commit()
            return ResultResponse(status="done", result=result)
        else:
            return ResultResponse(status="in_progress")