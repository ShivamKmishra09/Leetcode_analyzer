# app/services/leetcode_service.py
import httpx
from typing import List
from ..models import LeetCodeSubmission

LEETCODE_API_URL = "https://leetcode.com/api/submissions/"
PAGE_SIZE = 20

async def fetch_leetcode_submissions(cookie: str, limit: int) -> List[dict]:
    submissions = []
    async with httpx.AsyncClient() as client:
        for offset in range(0, limit, PAGE_SIZE):
            params = {"offset": offset, "limit": min(PAGE_SIZE, limit - offset)}
            headers = {"Cookie": cookie}
            response = await client.get(LEETCODE_API_URL, params=params, headers=headers)
            response.raise_for_status()
            data = response.json()
            submissions.extend(data.get("submissions_dump", []))
    return submissions
