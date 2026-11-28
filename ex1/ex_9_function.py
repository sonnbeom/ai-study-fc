import anthropic
import os
from dotenv import load_dotenv
load_dotenv() # .env파일 로드
a_key = os.getenv("ANTHROPIC_API_KEY")
if not a_key:
    raise ValueError("ANTHROPIC_API_KEY가 준비되지 않았습니다.")
# 클로드 클라이언트객체 생성
client = anthropic.Anthropic(api_key=a_key)
list = [] #대화내용을 저장하기 위한 공간

def chatBot_response(msg:str, model:str = "claude-haiku-4-5-20251001") -> str:
    list.append({"role":"user", "content":msg}) # 대화내용을 list에 저장!!!!!!
    response = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=list
    )
    return response.content[0].text
if __name__ == "__main__":
    while True:
        user_msg = input("질문:")
        if user_msg.lower() == 'q':
            print("대화종료")
            break #무한반복 탈출(종료)
        result = chatBot_response(user_msg)
        print(f"챗봇: {result}")