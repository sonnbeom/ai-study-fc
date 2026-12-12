from dotenv import load_dotenv
from anthropic import Anthropic
from langchain_tavily import TavilySearch
from langchain_anthropic import ChatAnthropic
import os

load_dotenv()

web_search = TavilySearch(max_results = 2)
llm = ChatAnthropic(
    model_name=os.getenv("LLM_MODEL")
)

## LLM에 사용할 도구들을 바인딩시킨다. 바인딩을 하게 되면 객체를 리턴하게되는데 이를 받아서 써야 한다.
llm_with_tools = llm.bind_tools(tools=[web_search])

query = "2026년 12월 12일 서울의 날씨 알려줘"

msg_with_tools = llm_with_tools.invoke(query)
print("LLM 딥변: ", msg_with_tools)
print("-"*100)
print(msg_with_tools.tool_calls)

## tool_cells 속성을 가져와보자
tool_call = msg_with_tools.tool_calls[-1]
print(tool_call)

#직접 도구 호출
# 이 방법은 ai 메시지에서 첫번째 도구 호출을 가져와 직접 처리한다
# args를 사용, 도구를 호출하고 결과를 얻는다.
tool_output = web_search.invoke(tool_call["args"])
print(tool_output)

from langchain_core.messages import ToolMessage

tool_message = ToolMessage(
    content= tool_output,
    tool_call_id = tool_call['id'],
    name = tool_call['name']
)
print(tool_message)