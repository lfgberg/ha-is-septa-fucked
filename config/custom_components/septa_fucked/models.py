from pydantic import BaseModel

# Pydantic model for the FUCKED status response
class TransitStatus(BaseModel):
    status: str
    summary: str

class StatusResponse(BaseModel):
    status: {
        rr: TransitStatus
        bus: TransitStatus
    }
    summary: str
    summary_bus: str
    summary_rr: str