from pydantic import BaseModel
from typing import Optional


class IndustryBase(BaseModel):
    name: str
    description: Optional[str] = None


class IndustryCreate(IndustryBase):
    pass


class IndustryResponse(IndustryBase):
    id: int

    class Config:
        from_attributes = True


class ProcessBase(BaseModel):
    industry_id: int
    name: str
    description: Optional[str] = None
    status: Optional[str] = "active"


class ProcessCreate(ProcessBase):
    pass


class ProcessResponse(ProcessBase):
    id: int

    class Config:
        from_attributes = True

class ActivityBase(BaseModel):
    process_id: int
    name: str
    description: Optional[str] = None
    sequence_order: Optional[int] = None
    role: Optional[str] = None
    system: Optional[str] = None


class ActivityCreate(ActivityBase):
    pass


class ActivityResponse(ActivityBase):
    id: int

    class Config:
        from_attributes = True      

class ProblemBase(BaseModel):
    activity_id: int
    description: str
    severity: Optional[str] = None


class ProblemCreate(ProblemBase):
    pass


class ProblemResponse(ProblemBase):
    id: int

    class Config:
        from_attributes = True

class AIOpportunityBase(BaseModel):
    activity_id: int
    name: str
    description: Optional[str] = None
    technology: Optional[str] = None
    automation_level: Optional[str] = None


class AIOpportunityCreate(AIOpportunityBase):
    pass


class AIOpportunityResponse(AIOpportunityBase):
    id: int

    class Config:
        from_attributes = True

class FutureActivityBase(BaseModel):
    activity_id: int
    name: str
    description: Optional[str] = None
    ai_responsibility: Optional[str] = None
    human_responsibility: Optional[str] = None


class FutureActivityCreate(FutureActivityBase):
    pass


class FutureActivityResponse(FutureActivityBase):
    id: int

    class Config:
        from_attributes = True

class ResearchSourceBase(BaseModel):
    activity_id: int
    title: str
    url: Optional[str] = None
    source_type: Optional[str] = None
    summary: Optional[str] = None


class ResearchSourceCreate(ResearchSourceBase):
    pass


class ResearchSourceResponse(ResearchSourceBase):
    id: int

    class Config:
        from_attributes = True

class BenefitBase(BaseModel):
    future_activity_id: int
    name: str
    description: Optional[str] = None
    expected_impact: Optional[str] = None


class BenefitCreate(BenefitBase):
    pass


class BenefitResponse(BenefitBase):
    id: int

    class Config:
        from_attributes = True