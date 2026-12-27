# task is user se input lo and gener. two things notes and quiz and dono ko mila kr do uSER ko
from langchain_google_genai import GoogleGenerativeAI 
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# this is diff iski madad se multiple chain execute krskte hai!

from langchain_core.runnables import RunnableParallel

load_dotenv()

model =  GoogleGenerativeAI(model = "gemini-3.5-flash-lite")

parser = StrOutputParser()
prompt1 = PromptTemplate(
    template='Generate detailed notes on the following text:\n{text}',
    input_variables=['text']
)

prompt2 = PromptTemplate(
    template='Make a 5-question quiz with answers based on this text:\n{text}',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='Merge the provided notes and quiz into a single document \n notes -> {notes} and quiz -> {quiz}',
    input_variables=['notes', 'quiz']
)

parser = StrOutputParser()


#damn learn this! imp
parallel_chain = RunnableParallel({
    'notes': prompt1 | model| parser,
    'quiz': prompt2 | model | parser
})

merge_chain = prompt3 | model | parser

chain = parallel_chain | merge_chain

text = """
Build strong fundamentals: Learn problem-solving and core CS concepts.

Develop practical engineering skills: Projects, internships, and experience
with systems, databases, cloud, or deployment can help you stand out.

Learn to use AI as a tool: Use AI to speed up routine work while relying
on software engineering knowledge to guide it and check results.

Choose a career path based on genuine interest, not just salary.
No specialty is guaranteed to be safe from AI disruption.
"""

result = chain.invoke({'text':text})

print(result)

chain.get_graph().print_ascii()
