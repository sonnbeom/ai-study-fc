from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    input_variables= {'article', 'style'},
    template= "다음 기사를  {style} 스타일로 요약해줘 \n {article}"
)

print(template.format(
    article = "금리가 오르는 중입니다. 주가는 대부분 떨어지는 중입니다.",
    style = "반말"
))