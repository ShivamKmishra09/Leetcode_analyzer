# app/models.py
from pydantic import BaseModel, Field
from typing import List, Optional, Any
import time
from datetime import datetime, timedelta

class LeetCodeSubmission(BaseModel):
    id: int
    title: str
    code: str
    lang: str
    lang_name: str
    timestamp: int
    status_display: str
    runtime: str
    url: str
    is_pending: str
    memory: str
    is_best_solution: bool = Field(..., alias="isBestSolution")
    best_time_complexity: str = Field(..., alias="bestTimeComplexity")
    current_time_complexity: str = Field(..., alias="currentTimeComplexity")
    best_space_complexity: str = Field(..., alias="bestSpaceComplexity")
    current_space_complexity: str = Field(..., alias="currentSpaceComplexity")

class RevisionProblem(LeetCodeSubmission):
    notes: str = "No notes available"
    last_revised: str = Field(default_factory=lambda: datetime.now().isoformat())
    next_revision: str = Field(default_factory=lambda: (datetime.now() + timedelta(days=7)).isoformat())
    difficulty: str = "Medium"
    confidence_level: int = 3
    revision_count: int = 0
    tags: List[str] = []

    def find_next_revision_date(self):
        days_to_add = {1: 1, 2: 3, 3: 7, 4: 14, 5: 30}.get(self.confidence_level, 7)
        self.next_revision = (datetime.now() + timedelta(days=days_to_add)).date().isoformat()

class HighLevelAnalysisResponse(BaseModel):
    is_best_solution: bool = Field(..., alias="isBestSolution")
    best_time_complexity: str = Field(..., alias="bestTimeComplexity")
    current_time_complexity: str = Field(..., alias="currentTimeComplexity")
    best_space_complexity: str = Field(..., alias="bestSpaceComplexity")
    current_space_complexity: str = Field(..., alias="currentSpaceComplexity")

class AnalyseSubmissionResponse(BaseModel):
    optimal_code: str = Field(..., alias="optimalCode")
    diff_view: str = Field(..., alias="diffView")
    algorithmic: str
    complexity: str
    patterns: str
    steps: List[dict]

class SubmissionFeedbackSummary(BaseModel):
    is_best_solution: bool = Field(..., alias="isBestSolution")
    best_time_complexity: str = Field(..., alias="bestTimeComplexity")
    current_time_complexity: str = Field(..., alias="currentTimeComplexity")
    best_space_complexity: str = Field(..., alias="bestSpaceComplexity")
    current_space_complexity: str = Field(..., alias="currentSpaceComplexity")

class SubmissionFeedbackResponse(BaseModel):
    correctness_and_logic: str = Field(..., alias="correctnessAndLogic")
    time_complexity_analysis: str = Field(..., alias="timeComplexityAnalysis")
    space_complexity_analysis: str = Field(..., alias="spaceComplexityAnalysis")
    code_style_and_readability: str = Field(..., alias="codeStyleAndReadability")
    alternative_approaches: str = Field(..., alias="alternativeApproaches")
    summary: SubmissionFeedbackSummary

class PatternInfoQuestion(BaseModel):
    id: str
    title: str
    difficulty: str
    url: str

class PatternInfo(BaseModel):
    name: str
    description: str
    category: str
    priority: str
    why_priority: str = Field(..., alias="whyPriority")
    key_points: List[str] = Field(..., alias="keyPoints")
    questions: List[PatternInfoQuestion]
    common_mistakes: List[str] = Field(..., alias="commonMistakes")
    template: str

class DSAPatternAnalysisResponse(BaseModel):
    strengths: List[str]
    weaknesses: List[str]
    learning_recommendations: List[str] = Field(..., alias="learningRecommendations")
    common_mistakes_summary: Optional[str] = Field(None, alias="commonMistakesSummary")

class APIResponse(BaseModel):
    status: str
    message: str
    data: Optional[Any] = None