from fastapi import FastAPI
from app.routes.recommendation_route import router as reco_router

app = FastAPI(title="Vector Recommendation (Astra + LangChain + OpenAI)")
app.include_router(reco_router)

@app.get("/")
def root():
    return {"message": "OK - Vector Recommendation API"}
