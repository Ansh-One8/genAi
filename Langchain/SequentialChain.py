from langchain_google_genai import GoogleGenerativeAI 
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template = 'generate a detailed report of 300word maximum of the subject which is {topic}' , 
    input_variable = ['topic']

)

prompt2 = PromptTemplate(
    template= 'generate a very small mind map of 2-3 boxes from the following test \n {tesxt}  ' , 
    input_variables= ['text']
)




model =  GoogleGenerativeAI(model = "gemini-3.5-flash-lite")

parser = StrOutputParser()


# Ques-->what is the reason to use parser at evry f step 
# ans --> The reason we pass through a parser is to convert the model's
# output into a format that the next prompt can understand and use.


chain = prompt1 | model | parser | prompt2 | model | parser 

result =  chain.invoke({'topic': 'cricket'})
