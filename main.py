from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

@app.get('/blog')  #This is the basic path. Something like a home page.
def index(limit=10,published: bool = True, sort: Optional[str] = None): #Path operation function.
    if published:
        return {'data': f'{limit} published blogs from the database'}
    else:
        return {'data': f'{limit} unpublished blogs from the database'}

@app.get('/blog/unpublished')
def unpublished():
    return {'data': 'all unpublished blogs'}

@app.get('/blog/{id}')  #This is a path. Decorator is used to define a route.
def show(id: int):
    return {'data':id}


@app.get('/blog/{id}/comments')
def comments(id):
    return {'data': ['comment1', 'comment2']}
#To run the server, we use the following command:
#uvicorn main:app --reload
#This will start the server and reload the app when we make changes to the code.
#We can also use the following command to start the server:
#uvicorn main:app --port 8000
#This will start the server on port 8000.

#To run the server on a different port, we can use the following command:
#uvicorn main:app --port 8000 --reload

#@app is called the path operation decorator.

class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool]  

@app.post('/blog')
def create_blog(request: Blog):
    return request
    return {'data' : f"Blog created with {blog.title}"}