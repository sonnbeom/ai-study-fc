from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os


load_dotenv()

llm = ChatAnthropic(
    model_name=os.getenv("LLM_MODEL")
)
