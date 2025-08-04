import os
from fastapi import FastAPI
from dotenv import load_dotenv
from model import ChatRequest
from chat_engine import get_response
from crisis import contains_crisis_keywords,SAFETY_MESSAGE
from logger import log_chat
from doc_engine import query_documents
from fastapi.middleware.cors import CORSMiddleware
 

load_dotenv()
app=FastAPI(debug=True)
# allow cors for fortend to communicate to the backend
from pydantic import BaseModel

class ChatRequest(BaseModel):
    session_id: str
    query: str


from fastapi import Request
from fastapi.responses import JSONResponse
import traceback

@app.middleware("http")
async def catch_exceptions_middleware(request: Request, call_next):
    try:
        return await call_next(request)
    except Exception as e:
        traceback.print_exc()
        return JSONResponse(
            status_code=500,
            content={"detail": str(e)}
        )

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_headers=['*'],
    allow_origins=['*'],
    allow_methods=["*"],
)

@app.get("/")
def read_root():
    return{"message":"welcome to the ai powered mental heatlth chatbot"}

@app.post("/chat")
def chat_with_memory(request:ChatRequest):
    session_id=request.session_id
    user_query=request.query


# crisis keyword check
    if contains_crisis_keywords(user_query):
        log_chat(session_id,user_query,SAFETY_MESSAGE,is_crisis=True)
        return{"response":SAFETY_MESSAGE}
    

    #normal llm response
    response=get_response(session_id,user_query)
    log_chat(session_id,user_query,response,is_crisis=False)
    return{"response":response}




@app.post("/doc-chat")
def chat_with_documents(request:ChatRequest):
    response=query_documents(request.query)
    return {"response":response}