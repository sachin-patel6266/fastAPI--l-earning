from fastapi import FastAPI


app = FastAPI()

#hom Route 
@app.get("/")
def home ():
    return {"message": "Welcome to my API"}