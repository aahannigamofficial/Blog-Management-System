from fastapi import FastAPI

app = FastAPI()

@app.get('/')  #This is the basic route. Something like a home page.
def index():
    return {'data': {'name' : 'Aahan'}}

@app.get('/about')  #This is a route, so basically it is a path.
def about():
    return {"data":"about page"}
