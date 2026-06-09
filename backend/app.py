from fastapi import FastAPI
from backend.api.routes import router

app = FastAPI(title="Parental AI")

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Parental AI Running"}