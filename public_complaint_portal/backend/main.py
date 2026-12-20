from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from auth import router as auth_router
from complaint import router as complaint_router

app = FastAPI(title="Smart Public Complaint Portal")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(auth_router)
app.include_router(complaint_router)


@app.get("/")
def home():
    return {"message": "Smart Public Complaint Portal API Running"}
