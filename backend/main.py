from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings


app = FastAPI(
    title="choose your own adventure game",
    version="0.1.0",

)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"] #additional infor we can send with our request
)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Choose Your Own Adventure Game API!"}

def new_func(__name__, app): #“Run this code only if this file is executed directly, not when imported”
    if __name__ == "__main__":
        import uvicorn
        uvicorn.run("main:app",host= "0.0.0.0",port=8000,reload=True) #uvicor- webserver



