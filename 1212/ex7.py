from langchain_tavily import TavilySearch
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()

# 오늘 서울 날씨가 어때?
# 먼저 오늘 날짜 구하기
today = datetime.today().strftime("%Y-%m-%d")
print(today)  

web_reseach = TavilySearch(max_results = 2)

llm = ChatAnthropic(model_name=os.getenv("LLM_MODEL"))
# LLM에 사용할 도구를 바인딩 시킨다. VERY 중요!
llm_with_tools = llm.bind_tools(tools=[web_reseach])


query = today + "의 서울 날씨 알려줘"
ai_msg = llm_with_tools.invoke(query)

print("LLM 딥변: ", ai_msg)

if ai_msg.tool_calls:
    tool_call = ai_msg.tool_calls[-1]
    tool_output = web_reseach.invoke(tool_call)
    print(tool_output.content)
else:
    print("도구 호출 안 함:", ai_msg.content)
    
