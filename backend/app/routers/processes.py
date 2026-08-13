from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from ..ai.analyzer import analyze_process

from ..database import get_db
from ..models import (
    Industry,
    Process,
    Activity,
    Problem,
    AIOpportunity,
    FutureActivity,
    ResearchSource,
    Benefit
)

from ..schemas import (
    IndustryCreate,
    IndustryResponse,
    ProcessCreate,
    ProcessResponse,
    ActivityCreate,
    ActivityResponse,
    ProblemCreate,
    ProblemResponse,
    AIOpportunityCreate,
    AIOpportunityResponse,
    FutureActivityCreate,
    FutureActivityResponse,
    ResearchSourceCreate,
    ResearchSourceResponse,
    BenefitCreate,
    BenefitResponse,
)


class AIProcessRequest(BaseModel):
    process_name: str
    process_description: str

router = APIRouter(
    prefix="/api",
    tags=["Pharmacy Processes"]
)


@router.post("/industries", response_model=IndustryResponse)
def create_industry(
    industry: IndustryCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Industry).filter(
        Industry.name == industry.name
    ).first()

    if existing:
        return existing

    new_industry = Industry(
        name=industry.name,
        description=industry.description
    )

    db.add(new_industry)
    db.commit()
    db.refresh(new_industry)

    return new_industry


@router.get("/industries", response_model=list[IndustryResponse])
def get_industries(db: Session = Depends(get_db)):
    return db.query(Industry).all()


@router.post("/processes", response_model=ProcessResponse)
def create_process(
    process: ProcessCreate,
    db: Session = Depends(get_db)
):
    industry = db.query(Industry).filter(
        Industry.id == process.industry_id
    ).first()

    if not industry:
        raise HTTPException(
            status_code=404,
            detail="Industry not found"
        )

    new_process = Process(
        industry_id=process.industry_id,
        name=process.name,
        description=process.description,
        status=process.status
    )

    db.add(new_process)
    db.commit()
    db.refresh(new_process)

    return new_process


@router.get("/processes", response_model=list[ProcessResponse])
def get_processes(db: Session = Depends(get_db)):
    return db.query(Process).all()


@router.get("/processes/{process_id}", response_model=ProcessResponse)
def get_process(
    process_id: int,
    db: Session = Depends(get_db)
):
    process = db.query(Process).filter(
        Process.id == process_id
    ).first()

    if not process:
        raise HTTPException(
            status_code=404,
            detail="Process not found"
        )

    return process


@router.post("/activities", response_model=ActivityResponse)
def create_activity(
    activity: ActivityCreate,
    db: Session = Depends(get_db)
):
    process = db.query(Process).filter(
        Process.id == activity.process_id
    ).first()

    if not process:
        raise HTTPException(
            status_code=404,
            detail="Process not found"
        )

    new_activity = Activity(
        process_id=activity.process_id,
        name=activity.name,
        description=activity.description,
        sequence_order=activity.sequence_order,
        role=activity.role,
        system=activity.system
    )

    db.add(new_activity)
    db.commit()
    db.refresh(new_activity)

    return new_activity


@router.get("/activities", response_model=list[ActivityResponse])
def get_activities(db: Session = Depends(get_db)):
    return db.query(Activity).all()


@router.post("/problems", response_model=ProblemResponse)
def create_problem(
    problem: ProblemCreate,
    db: Session = Depends(get_db)
):
    activity = db.query(Activity).filter(
        Activity.id == problem.activity_id
    ).first()

    if not activity:
        raise HTTPException(
            status_code=404,
            detail="Activity not found"
        )

    new_problem = Problem(
        activity_id=problem.activity_id,
        description=problem.description,
        severity=problem.severity
    )

    db.add(new_problem)
    db.commit()
    db.refresh(new_problem)

    return new_problem


@router.get("/problems", response_model=list[ProblemResponse])
def get_problems(db: Session = Depends(get_db)):
    return db.query(Problem).all()

@router.post("/ai-opportunities", response_model=AIOpportunityResponse)
def create_ai_opportunity(
    opportunity: AIOpportunityCreate,
    db: Session = Depends(get_db)
):
    activity = db.query(Activity).filter(
        Activity.id == opportunity.activity_id
    ).first()

    if not activity:
        raise HTTPException(
            status_code=404,
            detail="Activity not found"
        )

    new_opportunity = AIOpportunity(
        activity_id=opportunity.activity_id,
        name=opportunity.name,
        description=opportunity.description,
        technology=opportunity.technology,
        automation_level=opportunity.automation_level
    )

    db.add(new_opportunity)
    db.commit()
    db.refresh(new_opportunity)

    return new_opportunity


@router.get("/ai-opportunities", response_model=list[AIOpportunityResponse])
def get_ai_opportunities(db: Session = Depends(get_db)):
    return db.query(AIOpportunity).all()

@router.post("/future-activities", response_model=FutureActivityResponse)
def create_future_activity(
    future_activity: FutureActivityCreate,
    db: Session = Depends(get_db)
):
    activity = db.query(Activity).filter(
        Activity.id == future_activity.activity_id
    ).first()

    if not activity:
        raise HTTPException(
            status_code=404,
            detail="Activity not found"
        )

    new_future_activity = FutureActivity(
        activity_id=future_activity.activity_id,
        name=future_activity.name,
        description=future_activity.description,
        ai_responsibility=future_activity.ai_responsibility,
        human_responsibility=future_activity.human_responsibility
    )

    db.add(new_future_activity)
    db.commit()
    db.refresh(new_future_activity)

    return new_future_activity


@router.get("/future-activities", response_model=list[FutureActivityResponse])
def get_future_activities(db: Session = Depends(get_db)):
    return db.query(FutureActivity).all()

@router.post("/research-sources", response_model=ResearchSourceResponse)
def create_research_source(
    source: ResearchSourceCreate,
    db: Session = Depends(get_db)
):
    activity = db.query(Activity).filter(
        Activity.id == source.activity_id
    ).first()

    if not activity:
        raise HTTPException(
            status_code=404,
            detail="Activity not found"
        )

    new_source = ResearchSource(
        activity_id=source.activity_id,
        title=source.title,
        url=source.url,
        source_type=source.source_type,
        summary=source.summary
    )

    db.add(new_source)
    db.commit()
    db.refresh(new_source)

    return new_source


@router.get(
    "/research-sources",
    response_model=list[ResearchSourceResponse]
)
def get_research_sources(db: Session = Depends(get_db)):
    return db.query(ResearchSource).all()

@router.post("/benefits", response_model=BenefitResponse)
def create_benefit(
    benefit: BenefitCreate,
    db: Session = Depends(get_db)
):
    future_activity = db.query(FutureActivity).filter(
        FutureActivity.id == benefit.future_activity_id
    ).first()

    if not future_activity:
        raise HTTPException(
            status_code=404,
            detail="Future activity not found"
        )

    new_benefit = Benefit(
        future_activity_id=benefit.future_activity_id,
        name=benefit.name,
        description=benefit.description,
        expected_impact=benefit.expected_impact
    )

    db.add(new_benefit)
    db.commit()
    db.refresh(new_benefit)

    return new_benefit


@router.get("/benefits", response_model=list[BenefitResponse])
def get_benefits(db: Session = Depends(get_db)):
    return db.query(Benefit).all()
@router.get("/processes/{process_id}/transformation")
def get_process_transformation(
    process_id: int,
    db: Session = Depends(get_db)
):
    process = db.query(Process).filter(
        Process.id == process_id
    ).first()

    if not process:
        raise HTTPException(
            status_code=404,
            detail="Process not found"
        )

    activities = db.query(Activity).filter(
        Activity.process_id == process_id
    ).all()

    result = {
        "industry": {
            "id": process.industry.id,
            "name": process.industry.name,
            "description": process.industry.description
        },
        "process": {
            "id": process.id,
            "name": process.name,
            "description": process.description,
            "status": process.status
        },
        "activities": []
    }

    for activity in activities:

        problems = db.query(Problem).filter(
            Problem.activity_id == activity.id
        ).all()

        opportunities = db.query(AIOpportunity).filter(
            AIOpportunity.activity_id == activity.id
        ).all()

        future_activities = db.query(FutureActivity).filter(
            FutureActivity.activity_id == activity.id
        ).all()

        research_sources = db.query(ResearchSource).filter(
            ResearchSource.activity_id == activity.id
        ).all()

        future_activity_data = []

        for future in future_activities:

            benefits = db.query(Benefit).filter(
                Benefit.future_activity_id == future.id
            ).all()

            future_activity_data.append({
                "id": future.id,
                "name": future.name,
                "description": future.description,
                "ai_responsibility": future.ai_responsibility,
                "human_responsibility": future.human_responsibility,
                "benefits": [
                    {
                        "id": b.id,
                        "name": b.name,
                        "description": b.description,
                        "expected_impact": b.expected_impact
                    }
                    for b in benefits
                ]
            })

        activity_data = {
            "activity": {
                "id": activity.id,
                "name": activity.name,
                "description": activity.description,
                "sequence_order": activity.sequence_order,
                "role": activity.role,
                "system": activity.system
            },
            "problems": [
                {
                    "id": p.id,
                    "description": p.description,
                    "severity": p.severity
                }
                for p in problems
            ],
            "ai_opportunities": [
                {
                    "id": a.id,
                    "name": a.name,
                    "description": a.description,
                    "technology": a.technology,
                    "automation_level": a.automation_level
                }
                for a in opportunities
            ],
            "future_activities": future_activity_data,
            "research_sources": [
                {
                    "id": r.id,
                    "title": r.title,
                    "url": r.url,
                    "source_type": r.source_type,
                    "summary": r.summary
                }
                for r in research_sources
            ]
        }

        result["activities"].append(activity_data)

    return result

@router.post("/ai/analyze-process")
def ai_analyze_process(
    request: AIProcessRequest
):
    try:
        result = analyze_process(
            request.process_name,
            request.process_description
        )

        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"AI analysis failed: {str(e)}"
        )