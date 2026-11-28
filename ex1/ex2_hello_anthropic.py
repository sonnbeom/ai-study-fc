import anthropic
from dotenv import load_dotenv
import os

load_dotenv() # .env파일 로드
my_key = os.getenv('ANTHROPIC_API_KEY')

# Anthropic객체 생성
client = anthropic.Anthropic(api_key=my_key)
conversation = [] # 대화기록을 저장할 곳

# 사용자가 입력하는 메시지(프롬프트)
conversation.append(
    {"role": "user", "content": "안녕! 나는 Michael이야"}
)
conversation.append({"role": "user", "content": "내 이름이 뭐라고 했지"})
response = client.messages.create(
    model='claude-haiku-4-5',
    max_tokens=1000,
    messages= conversation
)

print(response.content[0].text)

print("-" * 50)


