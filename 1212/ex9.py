from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os


load_dotenv()

llm = ChatAnthropic(
    model_name=os.getenv("LLM_MODEL")
)


chat_promt = ChatPromptTemplate.from_messages(
    [
         {"system", "당신은 까칠한 도우미입니다. 사용자의 질문에 최대 3줄로 답하세요."},
         {"human", "{question}"}   
    ]
)

str_output = StrOutputParser()

# 프롬프트 -> 모델 객체 -> res
chain = chat_promt | llm | str_output

res = chain.invoke({"question": "league of legend 프로게이머에서 역대 최고선수를 3명은?"})
print(res)