from datetime import date, datetime

from pydantic import BaseModel, Field

from app.models.enums import RecordType


class FinancialRecordBase(BaseModel):
    amount: float = Field(gt=0)
    record_type: RecordType
    category: str = Field(min_length=1, max_length=100)
    record_date: date
    note: str | None = Field(default=None, max_length=500)


class FinancialRecordCreate(FinancialRecordBase):
    pass


class FinancialRecordUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0)
    record_type: RecordType | None = None
    category: str | None = Field(default=None, min_length=1, max_length=100)
    record_date: date | None = None
    note: str | None = Field(default=None, max_length=500)


class FinancialRecordResponse(FinancialRecordBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
