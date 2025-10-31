from pydantic import BaseModel, Field
from typing import Optional

class ProductIn(BaseModel):
    id: str = Field(..., description="Product ID duy nhất")
    title: str
    description: str
    category: Optional[str] = None
    price: Optional[float] = None

class ProductOut(ProductIn):
    pass

class IngestRequest(BaseModel):
    products: list[ProductIn]

class RecommendByTextRequest(BaseModel):
    query: str
    top_k: int = 5
    category_filter: Optional[str] = None

class RecommendByIdRequest(BaseModel):
    product_id: str
    top_k: int = 5
    category_filter: Optional[str] = None

class Recommendation(BaseModel):
    id: str
    title: str
    description: str
    score: float | None = None
    category: Optional[str] = None
    price: Optional[float] = None
