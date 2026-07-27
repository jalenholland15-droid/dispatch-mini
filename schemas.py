"""
schemas.py

Defines the exact structure we force the LLM to return.
This is the core idea behind "structured extraction" instead of
asking the model to "summarize the call" and hoping for the best.
"""

from pydantic import BaseModel, Field
from typing import Optional


class IncidentReport(BaseModel):
    incident_type: str = Field(
        description="One of: vehicle_collision, house_fire, missing_person, "
        "suspicious_activity, injured_person, welfare_check, "
        "power_line_hazard, flooding, other"
    )
    summary: str = Field(description="One or two sentence plain-language summary")
    location_mentioned: Optional[str] = Field(
        description="Address or location text mentioned in the call, if any"
    )
    location_confirmed: bool = Field(
        description=(
            "True only if the caller was asked to verify the location "
            "(e.g. by a dispatcher reading it back) and explicitly agreed "
            "it was correct. False if the caller simply stated a location "
            "one time without any back-and-forth verification, even if the "
            "location sounds specific and unambiguous."
        )
    )
    people_involved: Optional[int] = Field(
        description="Number of people involved, if stated or clearly implied"
    )
    injuries_reported: bool = Field(
        description="True if the caller mentions any injury"
    )
    hazards: list[str] = Field(
        default_factory=list,
        description="Physical hazards mentioned (fire, gas leak, blocked road, etc.)",
    )
    missing_information: list[str] = Field(
        default_factory=list,
        description="Important fields the caller never provided (e.g. 'exact address')",
    )
    uncertain_information: list[str] = Field(
        default_factory=list,
        description="Details the caller was unsure about or contradicted",
    )
