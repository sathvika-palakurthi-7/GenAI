from dotenv import load_dotenv
load_dotenv()
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Define the components
prompt = ChatPromptTemplate.from_template(
    "Translate the following text to French: {text}"
)
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
parser = StrOutputParser()
# 2. Compose the chain using the | (pipe) operator
chain = prompt | model | parser

# 3. Invoke the chain
result = chain.invoke({"text": "Good Morning"})
print(f"Translation: {result}")
