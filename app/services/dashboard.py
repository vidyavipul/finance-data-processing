from sqlalchemy import case, func
from sqlalchemy.orm import Session

from app.models.enums import RecordType
from app.models.financial_record import FinancialRecord
from app.schemas.dashboard import CategoryTotal, DashboardSummary, TotalsSummary, TrendPoint


def get_dashboard_summary(db: Session) -> DashboardSummary:
    income_sum = (
        db.query(func.coalesce(func.sum(FinancialRecord.amount), 0.0))
        .filter(FinancialRecord.record_type == RecordType.INCOME)
        .scalar()
    )
    expense_sum = (
        db.query(func.coalesce(func.sum(FinancialRecord.amount), 0.0))
        .filter(FinancialRecord.record_type == RecordType.EXPENSE)
        .scalar()
    )

    category_rows = (
        db.query(
            FinancialRecord.category,
            func.sum(FinancialRecord.amount).label("total"),
        )
        .group_by(FinancialRecord.category)
        .order_by(func.sum(FinancialRecord.amount).desc())
        .all()
    )

    recent_count = db.query(FinancialRecord).order_by(FinancialRecord.record_date.desc()).limit(5).count()

    month_key = func.strftime("%Y-%m", FinancialRecord.record_date)
    trend_rows = (
        db.query(
            month_key.label("period"),
            func.coalesce(
                func.sum(case((FinancialRecord.record_type == RecordType.INCOME, FinancialRecord.amount), else_=0)),
                0,
            ).label("income"),
            func.coalesce(
                func.sum(case((FinancialRecord.record_type == RecordType.EXPENSE, FinancialRecord.amount), else_=0)),
                0,
            ).label("expense"),
        )
        .group_by(month_key)
        .order_by(month_key)
        .all()
    )

    return DashboardSummary(
        totals=TotalsSummary(
            total_income=float(income_sum),
            total_expenses=float(expense_sum),
            net_balance=float(income_sum - expense_sum),
        ),
        category_totals=[CategoryTotal(category=row.category, total=float(row.total)) for row in category_rows],
        recent_activity_count=recent_count,
        trend=[
            TrendPoint(period=row.period, income=float(row.income), expense=float(row.expense))
            for row in trend_rows
        ],
    )
