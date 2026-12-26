from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model =  ChatGoogleGenerativeAI(model = "gemini-3.5-flash-lite")

chat_history = []
while True:
    user_input = input('you:  ' )
    chat_history.append(user_input)
    if user_input == 'exit' :
        break
    result = model.invoke(chat_history)
    #to have chat history
    chat_history.append(result.content) #joh naya msg aaya usko bhi append kro to chat history to get better understanding
    print(chat_history)
#see message after this
    