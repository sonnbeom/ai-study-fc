from dotenv import load_dotenv
import os
from langchain_tavily import TavilySearch
load_dotenv()
tavily_api_key = os.getenv('TRAVILY_API_KEY')
# 검색할 쿼리 설정
query = "슈바인학센과 어울리는 와인을 추천해주세요."
# Tavily 검색 도구 초기화 (최대 2개의 결과 반환)
web_search = TavilySearch(tavily_api_key= tavily_api_key, max_results= 2)
search_results = web_search.invoke(query)
results = search_results.get("results", [])
# 검색 결과 출력
for result in results:
    print("제목:", result.get("title"))
    print("URL:", result.get("url"))
    print("내용:", result.get("content"))
    print("- " * 100)
    
    
# 머신러닝 -> 점수 ocr 모델을 학습 시키는데  -> 이걸 신뢰도 -> OCR 엔진 병렬? 여러개? -> CTC 손실 -> 