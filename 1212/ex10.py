from langchain_tavily import TavilySearch
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

today = datetime.today().strftime("%Y-%m-%d")
print(today)  

query = f"""
오늘 날짜는 {today}다
오늘 서울의 현재 날씨를 웹 검색을 통해 말해
검색 결과의 날짜를 확인하고 출처 밝히기
확인되지 않은 정보는 추측 금지
"""
web_search = TavilySearch(max_results = 3)

llm = ChatAnthropic(
    model_name=os.getenv("LLM_MODEL"),
    temperature=0
)

llm_with_tools = llm.bind_tools(
    [web_search],
    tool_choice="any"
)

#messages = [{"role": "user", "content": query}]
messages = [{HumanMessage(content=query)}]
ai_msg = llm_with_tools.invoke(messages)
print(f"LLM응답 : {ai_msg.content}")
print(f"LLM응답 : {ai_msg.tool_calls}")

for tool_call in ai_msg.tool_calls:
    print(f"도구 이름: {tool_call["name"]}")
    if tool_call["name"] == 'tavily_search':
        tool_msg = web_search.invoke(tool_call)
        print(f"검색 결과 :{tool_msg.content}")
    messages.append(tool_msg)
    
res = llm.invoke(messages)

print("오늘 서울 날씨: ", res.content)