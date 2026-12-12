import time
from rich.live import Live
from rich.text import Text
msg = "안녕하세요. 저는 AI Asistant입니다." # LLM으로부터 받은 결과 값이라고 생각하자!
for ch in msg:
    print(ch, end="", flush=True)
    time.sleep(0.2)
print() # 줄바꿈
print('-'*50)
display_text = Text()
# rich에서 실시간으로 화면의 특정 요소를 갱신할 때 사용하는 with문을 구현하자!
# 컨텍스트 매니저(Context Manager)라고 부르며,
# - "특정 작업의 시작과 끝을 자동으로 관리해 주는 안전장치" 역할을 함
# 지정된 텍스트나 위젯을 같은 자리에서 매끄럽게 새로고침할 때 사용함
with Live(display_text, refresh_per_second=10) as live:
    for ch in msg:
     display_text.append(ch, style="bold green")
time.sleep(0.2)#



