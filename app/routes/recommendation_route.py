from fastapi import APIRouter, HTTPException
from app.models.product import (
    IngestRequest, ProductOut,
    RecommendByTextRequest, RecommendByIdRequest, Recommendation
)
from app.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/api", tags=["Recommendation"])
svc = RecommendationService()

@router.post("/ingest")
def ingest(req: IngestRequest):
    try:
        n = svc.ingest_products(req.products)
        return {"ingested": n}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/recommend/text", response_model=list[Recommendation])
def recommend_by_text(req: RecommendByTextRequest):
    try:
        return svc.recommend_by_text(req.query, req.top_k, req.category_filter)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/recommend/id", response_model=list[Recommendation])
def recommend_by_id(req: RecommendByIdRequest):
    try:
        return svc.recommend_by_id(req.product_id, req.top_k, req.category_filter)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

