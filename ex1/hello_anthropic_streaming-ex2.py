import anthropic
import rich
import os
from dotenv import load_dotenv
load_dotenv() # .env파일 로드

# 클로드 API키 얻어오기
a_key = os.getenv("ANTHROPIC_API_KEY")
client = anthropic.Anthropic(api_key=a_key)

prompt = "대한민국의 수도는 서울이 맞나요? 인천이 맞나요?"
with client.messages.stream( # 컨텍스트 매니저를 사용한 스트리밍 세션 생성
    messages=[{"role":"user", "content":prompt}],
    model="claude-haiku-4-5-20251001",
    max_tokens=1000
) as stream:
    for str in stream:
        if str.type == "text": # 받은 이벤트가 텍스트일 때만 처리
            print(str.text, end="") # end=""을 주지 않으면 기본값이 enter이기 때문에 밑으로 줄 바꿈이 계속