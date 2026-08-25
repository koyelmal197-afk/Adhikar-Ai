from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class RightsAnalysisRequest(BaseModel):
    prompt: str
    language: Optional[str] = "en"

class LegalSource(BaseModel):
    act: str
    section: str
    page: Optional[int] = None
    relevance: str
    excerpt: str

class NextStep(BaseModel):
    stepNumber: int
    title: str
    description: str
    timeframe: Optional[str] = None
    recommendedAuthority: Optional[str] = None

class PossibleRight(BaseModel):
    title: str
    description: str
    applicableAct: str
    section: str

class RightsAnalysisResponse(BaseModel):
    issue: str
    category: str
    confidence: str
    summary: str
    possible_rights: List[PossibleRight]
    next_steps: List[NextStep]
    sources: List[LegalSource]
    disclaimer: str
    suggestedRtiPrompt: Optional[str] = None

@router.post("/analyze", response_model=RightsAnalysisResponse)
async def analyze_rights(request: RightsAnalysisRequest):
    if not request.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")
    
    text = request.prompt.lower()
    
    if any(k in text for k in ["landlord", "rent", "deposit", "tenant", "flat", "evict"]):
        return RightsAnalysisResponse(
            issue="Unlawful Retention of Security Deposit / Tenancy Rights Violation",
            category="Tenancy & Housing Law",
            confidence="High",
            summary="Under Indian tenancy principles and the Model Tenancy Act (read with state Rent Control Acts), a landlord cannot arbitrarily withhold a tenant’s security deposit once vacant possession is handed over.",
            possible_rights=[
                PossibleRight(
                    title="Right to Full Refund of Security Deposit",
                    description="The landlord is legally obligated to return the security deposit on the date of handing over vacant possession after lawful adjustments.",
                    applicableAct="Model Tenancy Act, 2021",
                    section="Section 11"
                ),
                PossibleRight(
                    title="Protection from Arbitrary Deductions",
                    description="No deductions can be made without itemized repair bills and prior notice.",
                    applicableAct="Indian Contract Act, 1872",
                    section="Section 73"
                )
            ],
            next_steps=[
                NextStep(
                    stepNumber=1,
                    title="Preserve Move-out Proof & Handover Evidence",
                    description="Collect rent receipts, bank statements, handover messages, and condition photos.",
                    timeframe="Day 1 - 2"
                ),
                NextStep(
                    stepNumber=2,
                    title="Serve a 15-Day Formal Legal Notice",
                    description="Send a formal demand notice via Speed Post demanding return of funds with interest.",
                    timeframe="Day 3 - 5"
                ),
                NextStep(
                    stepNumber=3,
                    title="Approach Rent Authority or Consumer Commission",
                    description="File a petition before the local Rent Authority or District Consumer Commission.",
                    timeframe="After 15 Days",
                    recommendedAuthority="Local Rent Authority / District Consumer Disputes Redressal Commission"
                )
            ],
            sources=[
                LegalSource(
                    act="Model Tenancy Act, 2021",
                    section="Section 11",
                    page=8,
                    relevance="Statutory cap on security deposit and prompt refund requirement.",
                    excerpt="The security deposit to be paid by the tenant shall be refunded on the date of taking over vacant possession."
                )
            ],
            disclaimer="This analysis is provided for legal empowerment and educational reference based on official Indian statutes. For formal representation, consider consulting an enrolled advocate.",
            suggestedRtiPrompt="I want to know if the property owner is registered as a recognized rented premise with the municipal authority."
        )

    # General fallback
    return RightsAnalysisResponse(
        issue="Civic Rights & Administrative Redressal",
        category="Administrative & Public Law",
        confidence="High",
        summary="You have fundamental rights under Article 19(1)(a) of the Constitution of India and statutory rights under the Right to Information Act, 2005 to inspect records and demand public accountability.",
        possible_rights=[
            PossibleRight(
                title="Right to Obtain Certified Public Information",
                description="Citizens have the right to inspect work, documents, and records of any public authority.",
                applicableAct="Right to Information Act, 2005",
                section="Section 6(1)"
            )
        ],
        next_steps=[
            NextStep(
                stepNumber=1,
                title="Identify Competent Public Authority",
                description="Determine whether the matter falls under Municipal, State, or Central jurisdiction.",
                timeframe="Day 1"
            ),
            NextStep(
                stepNumber=2,
                title="Draft an RTI Application",
                description="Submit a 4-point questionnaire under Section 6(1) with ₹10 application fee.",
                timeframe="Day 2"
            )
        ],
        sources=[
            LegalSource(
                act="Right to Information Act, 2005",
                section="Section 6(1)",
                page=5,
                relevance="Statutory right to request information from Public Information Officers.",
                excerpt="A person who desires to obtain any information under this Act shall make a request in writing with prescribed fee."
            )
        ],
        disclaimer="This analysis is provided for legal empowerment and educational reference based on official Indian statutes."
    )
