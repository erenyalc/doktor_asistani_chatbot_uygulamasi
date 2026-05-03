"""
Akıllı doktor asistanı -- Promp Engineering
Chatbot
Google-gemini API
Kişiselleştirme: Kullanıcı adı, yaşı bilinecek

Çalışma ortamı:
Terminal.py, fastapi ile web servisi oluşturma
client.py ile test dosyası belirle, swagger ile test et.

Lib:
langchain, fastapi, uvicorn

pip install langchain-google-genai python-dotenv langchain fastapi uvicorn
"""



import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains.conversation.base import ConversationChain

import warnings
warnings.filterwarnings("ignore")

load_dotenv()
api_key = os.getenv("Google_API_KEY")
if not api_key:
    raise ValueError('API Key BULUNAMADI.')


llm = ChatGoogleGenerativeAI(
    model = 'gemini-2.5-flash', 
    temperature = 0.7, #0 kararlı, 1 yaratıcı
    google_api_key = api_key
)

memory = ConversationBufferMemory(return_messages= True)

conversation = ConversationChain(
    llm = llm,
    memory = memory,
    verbose = True
)

name = input('Adınız:')
age = input('Yaşınız:')
history = input('Hasta geçmişi:')

intro = (
    f"Sen bir doktor asistanısın. Hasta {name}, {age} yaşında. Hastanın sağlık geçmişi {history} şeklindedir."
    "Sağlık sorunları hakkında konuşmak istiyor."
    "Yaşına uygun, dikkatli ve nazik tavsiyeler ver. İsmi ile hitap et. 5-7 cümle ile cevap ver."
)

memory.chat_memory.add_user_message(intro)
print('Merhaba ben bir doktor asistanıyım, size nasıl yardımcı olabilirim.')

while True:
    user_msg = input(f"{name}:")

    if user_msg.lower() in ["quit", "q"]:
        print("Yardımcı olduysam ne mutlu. Görüşmek üzere.")
        break

reply = conversation.predict(input= user_msg)

print(f"Doktor asistanı:{reply}")

