from fastapi import APIRouter
from pydantic import BaseModel
from memory.redis_store import set_approval

router = APIRouter()

class ApprovalRequest(BaseModel):
    lead_id: str
    type: str    # "email" or "meeting"
    decision: str    # "approved" or "rejected"

@router.post("/decide")
def decide(req: ApprovalRequest):
    set_approval(
        key=f"approval:{req.type}:{req.lead_id}",
        value=req.decision
    )
    return {"status": "recorded", "lead_id": req.lead_id, "decision": req.decision}