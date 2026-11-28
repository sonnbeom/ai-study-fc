"""
LLM 대화 티키타카 3회
"""

import anthropic
from dotenv import load_dotenv
import os

load_dotenv() # .env파일 로드
client = anthropic.Anthropic()
conversation = [] # 대화기록을 저장할 곳

print("대화 시작~")
for _ in range(3):
    # 사용자 인풋 받기
    user_input = input("할 말을 입력해주세요 ")

    conversation.append({"role": "user", "content": user_input})
    
    response = client.messages.create(
        model='claude-haiku-4-5',
        max_tokens=1000,
        messages= conversation
    )

    answer = response.content[0].text
    print("ai의 대답", answer)
    print("-" * 50)
    conversation.append({"role": "assistant", "content": answer})
print("대화 끝~")


