from typing import Optional, List, Dict, Any
from app.config import products_col 

class ProductRepository:
    def upsert_many(self, docs: List[Dict[str, Any]]) -> None:
        """Thêm hoặc cập nhật nhiều sản phẩm"""
        if not docs:
            return
        for d in docs:
            # upsert theo id
            products_col.update_one(
                {"id": d["id"]},
                {"$set": d},
                upsert=True
            )

    def get_by_id(self, product_id: str) -> Optional[Dict[str, Any]]:
        """Lấy sản phẩm theo id"""
        return products_col.find_one({"id": product_id})

    def get_all(self) -> List[Dict[str, Any]]:
        """Lấy tất cả sản phẩm"""
        return list(products_col.find({}))
