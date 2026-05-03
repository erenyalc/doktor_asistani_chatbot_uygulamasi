"""
FastAPI ve Gemini 2.5 flash ile doktor asistanı uyguaması
Her kullanıcı için ayrı bir memory tutacak. Kullanıcı geçmişini hasta adına göre seçecek.
127.0.0.1:8000 portunda çaışacak.
"""

import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.memory import ConversationBufferMemory

from langchain_classic.chains.conversation.base import ConversationChain

load_dotenv()
api_key = os.getenv("Google_API_KEY")
if not api_key:
    raise ValueError('API Key BULUNAMADI.')

app = FastAPI(title = "Gemini 2.5 Doktor Asistanı API")

llm = ChatGoogleGenerativeAI(
    model = 'gemini-2.5-flash', 
    temperature = 0.7, #0 kararlı, 1 yaratıcı
    google_api_key = api_key
)


user_memories: dict[str, ConversationBufferMemory] = {}

class ChatRequest(BaseModel):
    name: str
    age: int
    history: str
    message: str

class ChatResponse(BaseModel):
    response: str


@app.post("/chat", response_model = ChatResponse)
async def chat_with_doctor(request: ChatRequest):
    try:
        if request.name not in user_memories:
            user_memories[request.name] = ConversationBufferMemory(return_messages= True)
        
        memory = user_memories[request.name]

        #if memory is empty
        if len(memory.chat_memory.messages) == 0:
            intro = (
                f"Sen bir doktor asistanısın. Hasta {request.name}, {request.age} yaşında. Hastanın sağlık geçmişi {request.history} şeklindedir."
                "Sağlık sorunları hakkında konuşmak istiyor."
                "Yaşına uygun, dikkatli ve nazik tavsiyeler ver. İsmi ile hitap et. 5-7 cümle ile cevap ver.")

            memory.chat_memory.add_user_message(intro)

        conversation = ConversationChain(
            llm = llm,
            memory = memory,
            verbose= True
        )    
        
        reply=conversation.predict(input = request.message)
        

        #check the memory from terminal
        print(f'memory for {request.name}')
        for idx, m in enumerate(memory.chat_memory.messages, start= 1):
            print(f"{idx:02d}. {m.type.upper()}: {m.content}")
        print("--------------------------------------")


        return ChatResponse(response=reply)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

