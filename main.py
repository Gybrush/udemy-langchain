import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


def main():
    print("Hello from langchain-course!")
    information = """
    일론 리브 머스크 ( Elon Reeve Musk , 1971 년 6 월 28 일 ~ ) 는 테슬라 , 스페이스X , X (구 트위터) , xAI 를 이끈 것으로 유명한 사업가이자 기업가입니다 . 머스크는 2021년부터 세계 최고 부자 자리 에 올랐으며 , 2025년 10월 기준 포브스는 그의 순자산을 5,000억 달러 로 추산합니다 .
남아프리카공화국 프리토리아의 부유한 가정 에서 태어난 머스크는 1989년 캐나다로 이주했습니다. 그는 캐나다 출신 어머니를 통해 태어날 때 캐나다 시민권을 취득했습니다. 그는 1997년 미국 필라델피아 에 있는 펜실베이니아 대학교 에서 학사 학위를 받은 후 캘리포니아 로 이주하여 사업을 시작했습니다. 1995년 머스크는 소프트웨어 회사 Zip2를 공동 설립했습니다. 1999년 회사를 매각한 후 온라인 결제 회사인 X.com을 공동 설립했고 , 이후 이 회사와 합병하여 PayPal이 되었으며, PayPal은 2002년 eBay 에 인수되었습니다 . 같은 해에 머스크는 미국 시민권도 취득했습니다.
2002년 머스크는 우주 기술 회사 SpaceX를 설립하여 CEO 겸 수석 엔지니어가 되었습니다 . 이 회사는 그 이후로 재사용 가능한 로켓 과 상업용 우주 비행 의 혁신을 주도했습니다 . 머스크는 2004년 자동차 제조업체 Tesla에 초기 투자자로 합류했고 2008년 CEO 겸 제품 설계자가 되었습니다. 그 이후로 전기 자동차 의 선두주자가 되었습니다 . 2015년 그는 인공지능 (AI) 연구를 발전시키기 위해 OpenAI를 공동 설립했지만 나중에 떠났고, 2020년대 AI 붐 에서 조직의 방향과 리더십에 대한 불만이 커지면서 xAI를 설립하게 되었습니다 . 2022년 그는 소셜 네트워크 Twitter를 인수하여 상당한 변화를 구현 하고 2023년에 X로 리브랜딩했습니다. 그의 다른 사업으로는 2016년 공동 설립한 신경 기술 회사 Neuralink 와 2017년 설립한 터널링 회사 Boring Company가 있습니다.
머스크는 2024년 미국 대선 에서 가장 많은 기부금을 낸 인물 이며, 전 세계 극우 인사, 사회운동, 정당을 지지하고 있습니다 . 2025년 초, 그는 도널드 트럼프 미국 대통령의 수석 고문이자 DOGE(미국의 극우단체)의 사실상 수장을 역임 했습니다 . 트럼프 대통령과 공개적인 불화 이후 , 머스크는 트럼프 행정부를 떠나 자신의 기술 회사로 돌아갔습니다.
머스크의 정치 활동 , 견해 , 그리고 발언들은 특히 코로나19 팬데믹 이후 그를 양극화시키는 인물로 만들었습니다 . 그는 코로나19에 대한 허위 정보 유포 , 음모론 조장, 반유대 주의 , 인종 차별주의, 트랜스젠더 혐오 발언 등 비과학적이고 오해의 소지가 있는 발언을 한 것으로 비판받아 왔습니다. 그의 트위터 인수는 이후 증오 표현 증가 와 잘못된 정보 확산 으로 논란을 불러일으켰습니다 . 트럼프 2기 행정부 에서 그의 역할은 특히 DOGE(도널드 트럼프 대통령의 트위터 계정 삭제)에 대한 반발 로 여론의 반발을 불러일으켰습니다 .
    """

    summary_template = f"""
    given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    llm = ChatOpenAI(temperature=0, model="gpt-5")
    #llm = ChatOllama(temperature=0, model="gemma3:270m")

    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})
    print(response.content)

if __name__ == "__main__":
    main()
