from typing import List
from app.models.product import ProductIn, Recommendation
from app.repositories.product_repo import ProductRepository
from app.repositories.vector_store_repo import VectorStoreRepository

class RecommendationService:
    def __init__(self):
        self.products = ProductRepository()
        self.vectors = VectorStoreRepository()

    # ===== Ingest =====
    def ingest_products(self, items: List[ProductIn]) -> int:
        # 1) Lưu document gốc
        self.products.upsert_many([p.model_dump() for p in items])
        # 2) Sinh embedding + lưu vector
        self.vectors.add_products([p.model_dump() for p in items])
        return len(items)

    # ===== Recommend by free text =====
    def recommend_by_text(
        self, query: str, top_k: int = 5, category_filter: str | None = None
    ) -> List[Recommendation]:
        results = self.vectors.search_similar(
            text=query, k=top_k, category_filter=category_filter
        )
        out: List[Recommendation] = []
        for doc, score in results:
            meta = doc.metadata or {}
            out.append(
                Recommendation(
                    id=meta.get("id"),
                    title=meta.get("title"),
                    description=doc.page_content,
                    score=float(score) if score is not None else None,
                    category=meta.get("category"),
                    price=meta.get("price"),
                )
            )
        return out

    # ===== Recommend by product id =====
    def recommend_by_id(
        self, product_id: str, top_k: int = 5, category_filter: str | None = None
    ) -> List[Recommendation]:
        # lấy mô tả từ collection gốc
        prod = self.products.get_by_id(product_id)
        if not prod:
            return []
        query = prod.get("description") or prod.get("title") or product_id
        return self.recommend_by_text(query, top_k, category_filter)
