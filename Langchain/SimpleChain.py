from langchain_google_genai import GoogleGenerativeAI 
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


model =  GoogleGenerativeAI(model = "gemini-3.5-flash-lite")

prompt = PromptTemplate(
    template = 'summarize it in 5 important points of the subject which is {topic}' , 
    input_variable = ['topic']

)

parser = StrOutputParser()

chain = prompt | model | parser 

result =  chain.invoke({'topic': 'cricket'})
print(result)

chain.get_graph().print_ascii()