---
title: AI 공부 처음 30일 로드맵 — 이 교재와 무료 강좌로
description: 하루 30분~1시간씩, NEUROVERSE 교재와 자료실의 무료 강좌를 섞어 한 달 동안 AI의 기초를 잡는 순서표입니다.
authors: [sihyeon]
resource: { kind: 정리 노트, level: 입문, lang: [한국어], cost: 무료, topics: [공부, 기초 이론] }
aiAssisted: "초안 작성 보조"
---

## 어떤 자료인가요?

"AI 공부를 시작하고 싶은데 어디서부터 봐야 할지 모르겠다"는 분을 위한 한 달 순서표입니다. NEUROVERSE 교재를 뼈대로 삼고, 자료실의 무료 강좌를 필요한 곳에 끼워 넣었습니다.

기준은 이렇게 잡았습니다.

- **하루 30분~1시간.** 바쁜 날은 건너뛰어도 됩니다. 30일은 "날짜"가 아니라 "칸"입니다.
- **코딩 없이 끝까지 갈 수 있게.** 코딩은 마지막 주에 원하는 사람만 고르는 선택지로 뒀습니다.
- **원리 → 사용법 순서.** 먼저 AI가 무엇인지 알고, 그다음에 잘 쓰는 법을 봅니다.

이 순서는 제가 교재 목차를 바탕으로 짠 제안입니다. "30일이면 충분하다"는 연구 근거가 있는 건 아닙니다. 자기 속도에 맞게 늘리거나 줄이세요.

## 1주차 · AI를 바로 보기 (1~7일)

[AI 바로 알기 편](/clear/)으로 "AI가 무엇이고 무엇을 못 하는지"부터 잡습니다. 코딩도 수식도 없습니다.

| 날 | 읽을 것 |
| --- | --- |
| 1 | [1.1 왜 공부해야 해요?](/clear/why-learn/), [1.2 "무엇인지"를 알아야 하는 이유](/clear/what-not-how/) |
| 2 | [1.3 맡겨도 되는 일, 안 되는 일](/clear/delegate/) |
| 3 | [2.1 의지와 도구](/clear/tool-not-crutch/), [2.2 답을 받아들이기 전에](/clear/check-answers/) |
| 4 | [2.3 AI로 공부하면 실력이 늘까](/clear/study-with-ai/), [2.4 내 정보, 넣어도 될까?](/clear/privacy/) |
| 5 | [2.5 왜 맞장구칠까](/clear/agreeable-ai/), [3.1 일자리](/clear/jobs/), [3.2 뭘 준비할까](/clear/prepare/) |
| 6 | [5.1 자동화의 환상](/clear/automation-myth/) ~ [5.4 믿기 전에 물어볼 질문](/clear/before-you-trust/) |
| 7 | [6.1 오해 퀴즈](/clear/myths/)로 1주차 점검 |

4부(AI 탑재 제품, LLM이 꼭 필요한지)는 관심 있으면 7일차에 함께 보세요.

## 2주차 · 신경망은 어떻게 배우나 (8~14일)

[기초 이론 편](/basics/) 1~2부와 [3Blue1Brown 신경망 시리즈](/library/3blue1brown-neural-networks/) 1~2장을 짝지어 봅니다. 영상은 한국어 자막을 켜고 보면 됩니다.

| 날 | 읽을 것 | 볼 것 |
| --- | --- | --- |
| 8 | [1.1 AI, 머신러닝, 딥러닝, LLM](/basics/ai-ml-dl-llm/), [1.2 규칙 대신 예시](/basics/rules-vs-examples/) | |
| 9 | [2.1 뉴런과 가중치](/basics/one-neuron/) | 3Blue1Brown 1장 |
| 10 | [2.2 학습](/basics/learning/) | |
| 11 | [2.3 경사하강법](/basics/gradient-descent/) | 3Blue1Brown 2장 |
| 12 | [2.4 층 쌓기](/basics/layers/) | |
| 13 | [2.5 과적합](/basics/overfitting/) | |
| 14 | 쉬거나, 막혔던 장 다시 보기 | (선택) 3Blue1Brown 3장 |

## 3주차 · 챗봇은 어떻게 대답하나 (15~21일)

기초 이론 편 3~4부와 6부로 LLM의 원리와 한계를 봅니다.

| 날 | 읽을 것 | 볼 것 |
| --- | --- | --- |
| 15 | [3.1 다음 말 맞히기](/basics/next-token/), [3.2 토큰](/basics/tokens/) | 3Blue1Brown 5장 |
| 16 | [3.3 왜 매번 답이 다를까](/basics/temperature/), [3.4 임베딩](/basics/embeddings/) | |
| 17 | [3.5 어텐션](/basics/attention/) | 3Blue1Brown 6장 |
| 18 | [3.6 채팅봇이 되기까지](/basics/chatbot/), [4.1 컨텍스트 윈도우](/basics/context-window/) | |
| 19 | [4.2 RAG](/basics/rag/), [4.3 도구 호출과 MCP](/basics/tools-mcp/), [4.4 에이전트](/basics/agents/) | |
| 20 | [6.1 환각](/basics/hallucination/), [6.2 편향](/basics/bias/) | |
| 21 | [6.3 프롬프트 인젝션](/basics/prompt-injection/), [6.4 AI 점수와 전기](/basics/cost-evaluation/) | |

## 4주차 · 제대로 써 보기 (22~30일)

[활용 가이드](/guide/)로 넘어가 실제로 써 봅니다. 읽기만 하지 말고, 매일 한 번은 직접 AI에게 시켜 보세요.

| 날 | 읽을 것 | 해 볼 것 |
| --- | --- | --- |
| 22 | [1.1 무엇을 보고 고를까](/guide/tools/criteria/), [1.4 내 대화는 학습에 쓰일까](/guide/tools/training-data/) | 쓰는 서비스의 학습 설정 확인하기 |
| 23 | [1.5 학교·회사에서 써도 될까](/guide/tools/school-work/) | 내 학교·회사 규칙 찾아보기 |
| 24 | [2.1 효과가 확인된 네 가지](/guide/prompting/what-works/) | 평소 질문 하나를 네 가지 기준으로 고쳐 보기 |
| 25 | [2.2 역할](/guide/prompting/roles/), [2.5 예시](/guide/prompting/examples/) | [Anthropic 프롬프트 가이드](/library/claude-prompting-guide/)의 "일반 원칙"과 비교하기 |
| 26 | [3.1 내 편을 들 때](/guide/results/sycophancy/), [3.2 출처는 직접 열어 보기](/guide/results/open-sources/) | AI가 단 출처 하나를 직접 열어 보기 |
| 27 | [3.3 다시 돌려 보기](/guide/results/rerun/), [3.4 숫자·인용 대조](/guide/results/numbers-quotes/) | 같은 질문을 새 대화에서 다시 묻기 |
| 28 | [4부 상황별로 쓰기](/guide/situations/study/) 중 나에게 맞는 장 하나 | |
| 29 | [6.6 AI 팁 감별 체크리스트](/guide/tips/checklist/) | 최근 본 "AI 꿀팁" 하나를 체크리스트로 점검 |
| 30 | 한 달 돌아보기 | 아래 "다음에 볼 것"에서 하나 고르기 |

## 다음에 볼 것

30일을 마쳤다면 관심에 따라 하나를 골라 보세요.

- **코딩 없이 더 넓게**: [Elements of AI](/library/elements-of-ai/) (영어, 무료)
- **한국어 강의로 코드 실습**: [모두를 위한 딥러닝 시즌 2](/library/deep-learning-zero-to-all/)
- **머신러닝을 체계적으로**: [Google 머신러닝 단기집중과정](/library/google-ml-course/)
- **GPT를 직접 만들어 보기**: [Neural Networks: Zero to Hero](/library/karpathy-zero-to-hero/) (영어, Python 필요)
- **언어 모델 도구 실습**: [Hugging Face LLM Course](/library/huggingface-llm-course/)

공부하다 낯선 용어가 나오면 [머신러닝 용어집](/library/google-ml-glossary/)을 찾아보세요.

## 원문

이 순서표는 NEUROVERSE 교재와 자료실 글을 엮은 것입니다. 각 강좌의 언어, 비용, 분량은 위에 링크한 자료실 글과 제공자 사이트에서 확인하세요. (2026-12-31 기준 목차)
