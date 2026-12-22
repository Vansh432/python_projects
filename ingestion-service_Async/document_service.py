from fastapi import FastAPI,HTTPException
import asyncio
import random


app=FastAPI()

@app.get("/document_service/{doc_id}")
async def document_service(doc_id:int,number:int ):
    
    if doc_id < 1 or doc_id >500:
        raise HTTPException(status_code=404,detail="Document not fount")
    
    await asyncio.sleep(0.4)
    random_val=random.random()
    if random_val<0.2:
        raise HTTPException(status_code=403,detail="Wrong details")
    
    return {
        "id":doc_id,
        "title":f"Document {doc_id}",
        "text":f"Document has 50% of duplication that fractional value is {random_val}"
    }
    
    