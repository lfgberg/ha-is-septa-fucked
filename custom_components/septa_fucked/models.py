from pydantic import BaseModel

# Pydantic model for the FUCKED status response
class TransitStatus(BaseModel):
    status: str
    summary: str

class Modes(BaseModels):
    rr: TransitStatus
    bus: TransitStatus


class StatusResponse(BaseModel):
    status: Modes
    summary: str
    summary_bus: str
    summary_rr: str