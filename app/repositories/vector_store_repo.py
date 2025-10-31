from typing import List, Dict, Any, Optional, Tuple
from langchain.schema import Document
from app.config import vector_store

class VectorStoreRepository:
    def add_products(self, items: List[Dict[str, Any]]):
        """
        Lưu vector cho mỗi sản phẩm: page_content = description,
        metadata chứa id, title, category, price.
        """
        docs = [
            Document(
                page_content=item["description"],
                metadata={
                    "id": item["id"],
                    "title": item["title"],
                    "category": item.get("category"),
                    "price": item.get("price"),
                    "raw": item
                },
            )
            for item in items
        ]
        vector_store.add_documents(docs)

    def search_similar(
        self,
        text: str,
        k: int = 5,
        category_filter: Optional[str] = None,
    ) -> List[Tuple[Document, float]]:
        """
        Trả về (Document, score). Dùng similarity_search_with_score để có điểm.
        """
        search_kwargs = {}
        if category_filter:
            search_kwargs["filter"] = {"category": category_filter}

        results = vector_store.similarity_search_with_score(
            text, k=k, **search_kwargs
        )
        return results
