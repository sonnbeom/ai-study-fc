from langchain_tavily import TavilySearch
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os

load_dotenv()

web_reseach = TavilySearch(max_results = 2)

llm = ChatAnthropic(model_name=os.getenv("LLM_MODEL"))

# LLM에 사용할 도구를 바인딩 시킨다. VERY 중요!
llm_with_tools = llm.bind_tools(tools=[web_reseach])

query = '봄에 어울리는 향수를 추천해줘'
ai_msg = llm_with_tools.invoke(query)
print("결과", ai_msg)
print("-"*100)
print("tool_calls : ", ai_msg.tool_calls)
print("-"*100)

tool_message = web_reseach.batch(ai_msg.tool_calls)
print(tool_message)
print("-"*100)
print(tool_message[0].content)