from dotenv import load_dotenv
import os, json
from anthropic import Anthropic
from langchain_tavily import TavilySearch

load_dotenv()

tavily_api_key = os.getenv("TAVILY_API_KEY")
anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")

# 검색할 쿼리 설정
query = "슈바인학센과 어울리는 와인을 추천해주세요."

# Tavily 검색 도구 초기화 (최대 2개의 결과 반환)
web_search = TavilySearch(tavily_api_key=tavily_api_key, max_results=2)

tools = [
    {
        "name": "web_search",
        "description": "웹에서 검색할 수 있는 도구",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "웹에서 검색할 검색어",
                }
            },
            "required": ["query"],
        },
    }
]

msg_list = [{"role": "user", "content": query}]

llm = Anthropic(api_key=anthropic_api_key)


def call_llm():
    return llm.messages.create(
        model=os.getenv("LLM_MODEL"),
        max_tokens=1000,
        messages=msg_list,
        tools=tools,
        tool_choice={"type": "auto"},
    )


res = call_llm()

# 모델이 도구를 쓰겠다고 하는 동안 반복
while res.stop_reason == "tool_use":
    msg_list.append({"role": "assistant", "content": res.content})

    tool_results = []

    for block in res.content:
        if block.type == "tool_use" and block.name == "web_search":
            search_query = block.input.get("query")
            print(f"웹 검색 도구 호출: {block.name}, 검색어: {search_query}")

            search_result = web_search.invoke({"query": search_query})
            print("검색 결과:", search_result)

            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(search_result, ensure_ascii=False),
            })

    # 도구 실행 결과를 user 메시지로 돌려주고 다시 호출
    msg_list.append({"role": "user", "content": tool_results})
    res = call_llm()

# 최종 답변 출력
final_text = "".join(block.text for block in res.content if block.type == "text")
print(final_text)