from dotenv import load_dotenv
import os
from langchain_tavily import TavilySearch
load_dotenv()
llm = antropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'), model="claude-v1.3-100k")

list = [] # 대화내용을 저장하기 위한 공간

def chatbot(user_msg: str) -> str:
    list.append({"role": "user", "content": user_msg})  # 대화내용을 list에 저장
    response = llm.messages.create(
        model= os.getenv('LLM_MODEL'),
        max_tokens=1000,
        messages=list
    )
    return response.content[0].text

if __name__ == "__main__":
    while True:
        user_msg = input("질문: ")
        if user_msg.lower() == 'q':
            print("대화 종료")
            break  # 무한반복 탈출(종료)
        result = chatbot(user_msg)
        print(f"챗봇: {result}")
tavily_api_key = os.getenv('TRAVILY _A PI_KEY')
# 검색할 쿼리 설정
query = "슈바인학센과 어울리는 와인을 추천해주세요."
# Tavily 검색 도구 초기화 (최대 2개의 결과 반환)
web_search = TavilySearch(tavily_api_key= tavily_api_key, max_results= 2)