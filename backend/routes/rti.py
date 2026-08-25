from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class RtiAnalyzeRequest(BaseModel):
    query: str

class RtiAnalyzeResponse(BaseModel):
    category: str
    suggestedDepartment: str
    publicAuthorityType: str
    subject: str
    period: str
    suggestedQuestions: List[str]
    confidence: str
    filingFee: str
    timeLimitDays: int
    pioDesignation: str

class ApplicantDetails(BaseModel):
    fullName: str
    address: str
    pinCode: str
    phoneNumber: str
    email: str
    isBpl: bool = False
    bplCardNumber: Optional[str] = ""
    state: str
    district: str

class RtiGenerateRequest(BaseModel):
    department: str
    authorityAddress: str
    subject: str
    questions: List[str]
    applicant: ApplicantDetails
    feePaymentMode: Optional[str] = "Postal Order / Court Fee Stamp / Online Portal"

class RtiGenerateResponse(BaseModel):
    document_text: str
    status: str

@router.post("/analyze", response_model=RtiAnalyzeResponse)
async def analyze_rti_query(request: RtiAnalyzeRequest):
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    
    text = request.query.lower()
    
    if any(k in text for k in ["road", "pothole", "drainage", "garbage", "ward", "municip"]):
        return RtiAnalyzeResponse(
            category="Municipal Governance & Civic Infrastructure",
            suggestedDepartment="Public Works Department (PWD) / Municipal Corporation Engineering Division",
            publicAuthorityType="Municipal",
            subject="Application under RTI Act, 2005 seeking certified records on road repair, contractor tenders, and expenditure in Ward/Locality",
            period="Last 3 Financial Years (2022-2025)",
            suggestedQuestions=[
                "Please provide certified copies of the sanctioned budget, estimated cost, and actual expenditure incurred on road repair/construction in the specified stretch during the last 3 financial years.",
                "Please provide the name of the contractor/agency awarded the road work, the work order copy, agreement number, and the contractual defect liability period (guarantee period).",
                "Please provide certified copies of the quality inspection reports, core test results, and final measurement book (MB) records submitted before releasing payments to the contractor.",
                "If the road has deteriorated within the defect liability period, please state what remedial action or penalty has been initiated against the responsible contractor or supervising engineer."
            ],
            confidence="High",
            filingFee="₹10 (Exempt for BPL Card Holders)",
            timeLimitDays=30,
            pioDesignation="The Public Information Officer (PIO), Office of the Municipal Commissioner / Executive Engineer"
        )
    
    return RtiAnalyzeResponse(
        category="General Public Administration & Project Oversight",
        suggestedDepartment="Concerned Public Information Officer / Ministry / Public Authority",
        publicAuthorityType="Central",
        subject="Application seeking information under Section 6(1) of the Right to Information Act, 2005",
        period="Recent 24 Months",
        suggestedQuestions=[
            f"Please provide certified copies of the file notings, administrative approvals, and sanction orders related to: {request.query[:80]}...",
            "Please provide details of total funds allocated, utilized, and balance remaining under this specific scheme/project.",
            "Please provide the names and designations of the public officials responsible for execution and supervisory oversight of the said project.",
            "Please provide the citizen grievance register extract and action-taken reports recorded regarding this matter till date."
        ],
        confidence="High",
        filingFee="₹10 (Exempt for BPL Card Holders)",
        timeLimitDays=30,
        pioDesignation="The Central / State Public Information Officer (CPIO / SPIO)"
    )

@router.post("/generate", response_model=RtiGenerateResponse)
async def generate_rti_document(request: RtiGenerateRequest):
    questions_formatted = "\n\n".join([f"{i+1}. {q}" for i, q in enumerate(request.questions)])
    
    doc = f"""
APPLICATION FOR SEEKING INFORMATION UNDER THE RIGHT TO INFORMATION ACT, 2005 (SECTION 6(1))
==========================================================================================

To,
{request.authorityAddress}
{request.department}
{request.applicant.district}, {request.applicant.state}

Subject: {request.subject}

Respected Sir/Madam,

I am a citizen of India. Please provide the following information under Section 6(1) of the Right to Information Act, 2005:

PARTICULARS OF INFORMATION REQUIRED:
-------------------------------------
{questions_formatted}

FEE DETAILS & DECLARATION:
--------------------------
1. {'The applicant is Below Poverty Line (BPL) and is exempt from fees under Section 7(5).' if request.applicant.isBpl else f'Application fee of Rs. 10/- is paid via {request.feePaymentMode}.'}
2. I hereby state that I am a citizen of India and the information sought does not fall within the exemptions contained in Section 8 or Section 9 of the RTI Act, 2005.

APPLICANT DETAILS:
------------------
Name: {request.applicant.fullName}
Address: {request.applicant.address}, {request.applicant.district}, {request.applicant.state} - {request.applicant.pinCode}
Phone: {request.applicant.phoneNumber} | Email: {request.applicant.email}

( Signature of the Applicant )
"""
    return RtiGenerateResponse(document_text=doc.strip(), status="success")
