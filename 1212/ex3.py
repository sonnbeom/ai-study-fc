# from dotenv import load_dotenv
# import os, json
# from textwrap import dedent
# from pprint import pprint
# from langchain_tavily import TavilySearch
# from langchain_anthropic import ChatAnthropic

# load_dotenv()

# tavily_api_key = os.getenv("TAVILY_API_KEY")

# # 검색할 쿼리 설정
# query = "슈바인학센과 어울리는 와인을 추천해주세요."

# # Tavily 검색 도구 초기화 (최대 2개의 결과 반환)
# web_search = TavilySearch(tavily_api_key=tavily_api_key, max_results=2)

# anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
# llm = antropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'), model="claude-v1.3-100k")

# def chatbot(user_msg: str) -> str:
#     list.append({"role": "user", "content": user_msg})  # 대화내용을 list에 저장
#     response = llm.messages.create(
#         model= os.getenv('LLM_MODEL'),
#         max_tokens=1000,
#         messages=list
#         tools = [
#             {
#                 "name": "TavilySearch",
#                 "input_schema": {
#                     "type": "object",
#                     "properties": {
#                         "query": {
#                             "type": "string"
#                         }
#                     },
#                     "required": ["query"]
#                 }
#             }
#         ]
#     )
#     print(response.content[0].text)
#     return response.content[0].text
