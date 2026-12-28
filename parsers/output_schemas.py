
from pydantic import BaseModel, Field
from typing import List, Literal


# ==========================================
# BUSINESS ANALYSIS
# ==========================================

class BusinessAnalysis(BaseModel):

    business_summary: str = Field(
        description="A brief summary of the business and its current digital practices"
    )

    digital_maturity_level: str = Field(
        description="An indicative digital maturity level: Beginner, Developing, or Advanced"
    )

    identified_problems: List[str] = Field(
        description="List of major operational and digital challenges"
    )

    improvement_areas: List[str] = Field(
        description="Areas where the business needs digital improvement"
    )

    recommended_actions: List[str] = Field(
        description="Practical and affordable digital improvement suggestions"
    )


# ==========================================
# INDIVIDUAL RECOMMENDATION
# ==========================================

class Recommendation(BaseModel):

    recommendation_title: str = Field(
        description="Short title of the digital recommendation"
    )

    problem_addressed: str = Field(
        description="Business problem addressed by this recommendation"
    )

    suggested_solution: str = Field(
        description="Recommended digital tool or approach"
    )

    reason: str = Field(
        description="Why this solution is useful for the business"
    )

    implementation_steps: List[str] = Field(
        description="Simple steps to implement the recommendation"
    )

    implementation_status: Literal[
        "Ready to implement",
        "Requires configuration",
        "Requires verification"
    ] = Field(
        description="Whether the recommendation can be started directly, needs setup, or requires checking features, pricing or integrations"
    )

    verification_required: bool = Field(
        description="True if the business owner must verify anything before adopting the recommendation; otherwise False"
    )

    verification_note: str = Field(
        description="Explain what needs to be configured or verified. Write 'Not required' if no additional checks are needed."
    )


# ==========================================
# RECOMMENDATION REPORT
# ==========================================

class RecommendationReport(BaseModel):

    recommendations: List[Recommendation] = Field(
        description="List of practical digital transformation recommendations"
    )

    expected_benefits: List[str] = Field(
        description="Potential benefits of implementing these recommendations"
    )


# ==========================================
# ROADMAP TASK
# ==========================================

class RoadmapTask(BaseModel):

    task_description: str = Field(
        description="A short, practical and actionable implementation task"
    )

    source_recommendation: str = Field(
        description="Exact recommendation_title from the original recommendation report"
    )

    implementation_status: Literal[
        "Ready to implement",
        "Requires configuration",
        "Requires verification"
    ] = Field(
        description="Implementation readiness of the task"
    )

    verification_required: bool = Field(
        description="True if external verification is required; otherwise False"
    )

    verification_note: str = Field(
        description="Brief setup or verification details, or Not required"
    )


# ==========================================
# ROADMAP PHASE
# ==========================================

class RoadmapPhase(BaseModel):

    phase_name: Literal[
        "Phase 1: Immediate Priorities",
        "Phase 2: Next Improvements",
        "Phase 3: Future Improvements"
    ] = Field(
        description="Name of the roadmap phase"
    )

    objectives: List[str] = Field(
        description="Two or three concise objectives for this phase"
    )

    tasks: List[RoadmapTask] = Field(
        description="Two or three practical tasks linked to original recommendations"
    )

    expected_outcomes: List[str] = Field(
        description="Two or three realistic potential outcomes"
    )


# ==========================================
# COMPLETE DIGITAL ROADMAP
# ==========================================

class DigitalRoadmap(BaseModel):

    roadmap_summary: str = Field(
        description="A concise overview of the digital transformation roadmap"
    )

    phases: List[RoadmapPhase] = Field(
        min_length=3,
        max_length=3,
        description="Exactly three ordered transformation phases"
    )
