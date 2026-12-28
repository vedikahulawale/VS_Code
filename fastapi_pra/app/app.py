from fastapi import FastAPI,HTTPException

app=FastAPI()

p={1:{"name":"xyz","age":"1"},2:{"name":"ff","age":"2"},3:{"name":"ff","age":"2"},2:{"name":"ffx","age":"2"}}

@app.get('/p')
def all_posts():
    return p

@app.get('/p/{id}')
def get_one_posts(id:int):
    if id not in p:
        raise HTTPException(status_code=404,detail="Posts is not found *")
    return p.get(id)

# Query Parameter 
@app.get('/g')
def using_limit(limit:int=None):
    if limit:
        return list(p.values())[:limit]
    return p
