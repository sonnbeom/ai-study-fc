from textwrap import dedent
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
import os
from pydantic import BaseModel

load_dotenv() # .env 파일에서 ANTHROPIC_API_KEY 를 불러옵니다 .

llm = ChatAnthropic(
    model_name=os.getenv("LLM_MODEL"),
    temperature=0, # 비교 실습에서 생성 결과의 변동을 줄입니다 .
)

class Response(BaseModel):
    content: list =[]
    
def ask(prompt: str) -> str:
    """ 프롬프트를 보내고 응답에서 텍스트를 반환합니다 ."""

    # response = llm.invoke(dedent(prompt).strip()) # 삼중 따옴표 프롬프트의 들여쓰기와 앞뒤 빈 줄을 정리해 보낸다
    # 일반 텍스트 응답은 문자열로 전달됩니다 .
    # if isinstance(response.content, str):
    #     return response.content
    # 여러 블록으로 전달된 경우에는 텍스트 블록만 연결합니다 .
    
    response = Response()
    
    response.content = [
        "안녕하세요",
        {"type":"text", "text": "날씨 추움요 ㅋ"}
    ]
    return "\n".join(
        block if isinstance(block, str) else block.get("text", "")
        for block in response.content
        if isinstance(block, str) or block.get("type") == "text"
    )

res = ask("존재란 무엇이야?")
print(f"res = {res}")
print("-"*100)


