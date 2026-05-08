from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from ..database import get_db
from ..models.case import Case
from ..schemas.case import CaseCreate, CaseUpdate, CaseResponse, CaseListResponse

router = APIRouter(prefix="/cases", tags=["cases"])


@router.get("", response_model=CaseListResponse)
def get_cases(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    industry: Optional[str] = None,
    category: Optional[str] = None,
    product: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """获取案例列表"""
    query = db.query(Case)

    if industry:
        query = query.filter(Case.industry == industry)
    if category:
        query = query.filter(Case.category == category)
    if product:
        query = query.filter(Case.product == product)

    total = query.count()

    offset = (page - 1) * page_size
    items = query.order_by(Case.created_at.desc()).offset(offset).limit(page_size).all()

    return CaseListResponse(total=total, items=items)


@router.get("/{case_id}", response_model=CaseResponse)
def get_case(case_id: int, db: Session = Depends(get_db)):
    """获取案例详情"""
    case = db.query(Case).filter(Case.id == case_id).first()
    if not case:
        raise HTTPException(status_code=404, detail="案例不存在")

    # 增加浏览次数
    case.views += 1
    db.commit()

    return case


@router.post("", response_model=CaseResponse, status_code=201)
def create_case(case: CaseCreate, db: Session = Depends(get_db)):
    """创建案例"""
    db_case = Case(**case.model_dump())
    db.add(db_case)
    db.commit()
    db.refresh(db_case)
    return db_case
