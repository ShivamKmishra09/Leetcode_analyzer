# app/routers/revisions.py
from fastapi import APIRouter, Depends
from ..models import RevisionProblem, APIResponse
from ..services.firestore_service import FirestoreService
from ..middleware import get_current_user
from typing import List

router = APIRouter()

@router.post("/revisions", response_model=APIResponse)
async def add_revisions(revisions: List[RevisionProblem], user: dict = Depends(get_current_user)):
    user_id = user["uid"]
    FirestoreService.add_revision_problems(user_id, revisions)
    return APIResponse(status="success", message="Revision problems added successfully")

# ... other revision routes (get, update, delete) ...
