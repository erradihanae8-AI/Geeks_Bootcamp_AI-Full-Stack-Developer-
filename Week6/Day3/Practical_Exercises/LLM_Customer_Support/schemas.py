from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field

class SupportExtraction(BaseModel):

    
    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "order_status",
        "return_request",
        "refund_status",
        "payment_issue"
    ]

    
    order_id: Optional[str] = Field(...)
    issue_details: Optional[str] = Field(...)
    payment_method: Optional[str] = Field(...)