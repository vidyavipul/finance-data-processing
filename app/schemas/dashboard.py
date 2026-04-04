from pydantic import BaseModel


class TotalsSummary(BaseModel):
    total_income: float
    total_expenses: float
    net_balance: float


class CategoryTotal(BaseModel):
    category: str
    total: float


class TrendPoint(BaseModel):
    period: str
    income: float
    expense: float


class DashboardSummary(BaseModel):
    totals: TotalsSummary
    category_totals: list[CategoryTotal]
    recent_activity_count: int
    trend: list[TrendPoint]
