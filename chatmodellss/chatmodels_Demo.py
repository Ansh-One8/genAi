from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

chatmodel =  ChatGoogleGenerativeAI(model = "gemini-3.5-flash-lite")
result = chatmodel.invoke("are you a chatmodel or a llm ?")
print(result)