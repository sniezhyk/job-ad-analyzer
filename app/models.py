from pydantic import BaseModel, Field
from typing import Literal


class JobAd(BaseModel):
    title: str
    location: str
    salary_min: int | None = None
    salary_max: int | None = None
    remote: bool | None = None
    remote_max_days_in_the_week: int | None = Field(None, ge=0, le=5)
    skills: list[str] = []
    topics: list[str]
    level: Literal["junior", "mid", "senior", "lead", "manager", "director", "executive"] | None = None