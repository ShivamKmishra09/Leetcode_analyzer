# app/routers/submissions.py
from fastapi import APIRouter, Header, Query, Depends, HTTPException
from typing import List
from ..models import LeetCodeSubmission, APIResponse
from ..services import leetcode_service, ai_service
from ..middleware import get_current_user

router = APIRouter()

@router.get("/get-submissions", response_model=APIResponse)
async def get_submissions(
    limit: int = Query(20, ge=1, le=100),
    x_leetcode_cookie: str = Header(...),
    user: dict = Depends(get_current_user)
):
    try:
        submissions_data = await leetcode_service.fetch_leetcode_submissions(x_leetcode_cookie, limit)
        
        # This part would call the AI service to enrich the data
        # submissions_with_analysis = await ai_service.get_high_level_analysis(submissions_data)

        # For now, let's assume a placeholder for the analysis part
        submissions = [LeetCodeSubmission(**sub) for sub in submissions_data]

        return APIResponse(
            status="success",
            message=f"Fetched {len(submissions)} submissions successfully",
            data=submissions
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))