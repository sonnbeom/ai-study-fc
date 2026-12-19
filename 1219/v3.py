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
    response = llm.invoke(dedent(prompt).strip()) # 삼중 따옴표 프롬프트의 들여쓰기와 앞뒤 빈 줄을 정리해 보낸다
    # 일반 텍스트 응답은 문자열로 전달됩니다 .
    if isinstance(response.content, str):
        return response.content
    # 여러 블록으로 전달된 경우에는 텍스트 블록만 연결합니다 .
    return "\n".join(
        block if isinstance(block, str) else block.get("text", "")
        for block in response.content
        if isinstance(block, str) or block.get("type") == "text"
    )

personas = {
    "중학생에게 컴퓨터를 가르치는 정보 교사",
    "AI 서비스를 운영하는 백엔드 개발자에게 설명하는 AI 엔지니어"
}

for persona in personas:
    promt = f"""
    [Persona]
    당신은 {persona}입ㄴ다.
    
    [Task]
    LLM의 토큰이 무엇인지 설명하세요
    
    [Format]
    한국어 2문장으로 작성하세요
    첫 문장은 정의, 둘째 문장은 독자에게 맞는 예시로 작성하세요
    """
    print(f"역할 = {persona}")
    print(ask(promt))
    
# res = ask("존재란 무엇이야?")
# print(f"res = {res}")
# print("-"*100)




