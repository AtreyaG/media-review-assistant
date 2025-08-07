from typing import Optional, Literal, List
from pydantic import BaseModel, Field






class ReviewAnalysis(BaseModel):
    title: Optional[str] = Field(..., description="Title of the media being reviewed")
    platform: Optional[str] = Field(..., description="Platform or format mentioned in the review (e.g., Netflix, PS5, PC)")
    average_rating: Optional[float] = Field(..., description="Normalized rating on a 0–10 scale")
    original_rating: Optional[str] = Field(..., description="Original rating format found in the review (e.g., 4/5, 85%)")
    summary: Optional[str] = Field(..., description="4–5 sentence summary of the reviewer's opinion")
    sentiment: Literal["Positive", "Mixed", "Negative"] = Field(..., description="Overall tone of the review")
    pros: Optional[str] = Field(..., description="Key strengths or highlights mentioned in the review")
    cons: Optional[str] = Field(..., description="Key weaknesses or criticisms mentioned in the review")
    website: Optional[str] = Field(..., description="Name of the website where the review came from (e.g., Rotton Tomatos, IMDB, Metacritic) ")






class State(BaseModel):
    title: str
    summary: Optional[str] = None
    reviews: List[ReviewAnalysis] = []
    analysis: Optional[str] = None
    next: str = None
