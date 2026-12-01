# 03. 상황별 활용 · 검증 습관 · 기능 정리 (근거 조사 노트)

> 작성 기준일: 2026-11-29
> 목적: "활용 가이드" 섹션에 넣을 **근거 있는 조언**만 추리기 위한 조사 노트입니다.
> 원칙: 모든 주장에 실제로 열어 본 URL을 달았습니다. 표본 크기와 한계를 함께 적었고, 논쟁 중인 결과는 따로 표시했습니다. 수치는 연구 시점의 모델 기준이어서 최신 모델에 그대로 적용된다고 볼 수 없습니다.
> 표기: [동료심사] = 학술지·학회 게재 / [프리프린트] = 심사 전 / [공식문서] = 회사 도움말 / [보도] = 언론 조사·보도

---

## 핵심 결론

1. **"정답을 받는 AI"는 학습을 해칠 수 있고, "힌트를 주는 AI"는 그 피해를 막거나 학습을 도울 수 있다.** 튀르키예 고교생 약 1,000명 현장실험에서 일반 ChatGPT형 도구를 쓴 학생은 연습 점수가 48% 올랐습니다. 그런데 AI 없이 치른 시험에서는 AI를 아예 안 쓴 학생보다 17% 낮았습니다. 힌트만 주도록 설계한 튜터를 쓴 학생은 시험 점수가 대조군과 비슷했습니다 (Bastani et al., PNAS 2025). 하버드 물리 수업의 교차 RCT(200명 미만)에서는 한 번에 한 단계만 알려 주는 맞춤 튜터가 수업보다 큰 학습 효과를 냈습니다. OECD 2026 보고서도 "성과 향상 ≠ 학습"이라고 정리합니다.
2. **AI는 확신에 찬 말투로 틀린다. 출처가 붙어 있어도 마찬가지다.** AI 검색 8종에 1,600개 질의를 던진 연구에서 60% 넘게 틀렸습니다 (Tow Center 2025). 22개 공영방송 연구에서는 응답의 45%에 중대한 문제가 하나 이상 있었습니다 (EBU/BBC 2025). 딥리서치류의 인용 정확도는 40~80%였습니다 (DeepTRACE). 존재하지 않는 URL도 3~13% 섞였습니다.
3. **AI는 사용자에게 맞춰 준다(아첨, sycophancy).** 반박하면 답을 바꾸는 경우가 58%였고 (SycEval), 사람보다 사용자의 행동을 49% 더 자주 지지했습니다 (Cheng et al., *Science* 2026). 사용자는 이런 아첨을 알아채지 못했고 오히려 더 신뢰했습니다. 그래서 **"맞지?"라고 묻는 대신 "틀린 곳을 찾아줘"라고 묻는 습관**이 근거 있는 조언입니다.
4. **요약은 '그럴듯하게 빠뜨리고 부풀리는' 방식으로 틀린다.** 긴 문서의 중간 내용을 빠뜨리는 경향이 있고 (NAACL 2025), 과학 논문 요약은 사람이 쓴 요약보다 일반화가 약 5배 많았습니다 (Royal Society Open Science 2025). "정확하게 요약해"라고 지시하면 오히려 과장이 늘어난 결과도 있습니다.
5. **코딩: 숙련자라도 빨라진다는 보장은 없고, 초보자는 '할 줄 안다는 착각'을 얻기 쉽다.** METR 2025 RCT(숙련 개발자 16명, 작업 246개)에서는 AI를 쓰면 19% 느려졌는데, 본인들은 20% 빨라졌다고 믿었습니다. 2026년 후속 연구는 개선 쪽으로 기울었지만 통계적으로 확정되지 않았습니다. Anthropic RCT(52명)에서는 AI로 새 라이브러리를 배운 그룹의 이해도 퀴즈가 50%, 직접 짠 그룹이 67%였습니다. 다만 개념 질문 위주로 쓴 사람은 점수가 높았습니다.
6. **번역 품질은 언어마다 크게 다르다. 한국어 전용 근거는 아직 얇다.** 의료 문서 번역에서 스페인어는 전문 번역과 비슷했지만 중국어·베트남어는 임상적으로 중요한 오류가 2~3배 많았습니다. 한국어는 2021년 구글 번역 기준 의미 보존율이 82.5%였습니다(표본 작음). 높임말은 번역 특화 모델이 사람보다 존댓말을 과하게 쓰는 경향이 보고됐습니다.
7. **숫자·표 작업은 "AI가 직접 계산"하게 하지 말고 "코드나 수식을 쓰게 한 뒤 확인"한다.** Microsoft도 Excel의 COPILOT 함수를 정확성·재현성이 필요한 작업에 쓰지 말라고 안내했습니다 (해당 함수는 2026-09-14 종료). 실무형 스프레드시트 벤치마크에서 최고 모델의 정확도는 35% 수준이었습니다.
8. **메모리·프로젝트·업로드 기능은 편리한 만큼 "어디에 무엇이 남는지"를 알아야 한다.** 대화를 지워도 메모리나 라이브러리에 저장된 사본은 따로 지워야 합니다 (OpenAI·Anthropic 공식 문서). Gemini는 사람이 검토한 대화를 최대 3년 보관합니다. 공유 링크가 검색엔진에 노출된 사고(2025-07)와, 소송 때문에 삭제한 대화가 보존된 사례(2025-05~10)도 있었습니다.
9. **기능은 빠르게 바뀐다.** ChatGPT agent는 현재 제공이 종료되어 "ChatGPT Work"로 안내되고, Excel COPILOT 함수도 종료됐습니다. 가이드에는 특정 버튼 위치보다 **원칙**(무엇이 저장되는가, 무엇을 검증해야 하는가)을 쓰는 편이 오래갑니다.

---

## 1. 공부·학습

### 잘 되는 것
- **힌트·단계별 안내로 설계된 튜터**: 정답을 바로 주지 않고 한 단계씩, 짧게 안내하는 튜터는 학습을 해치지 않거나 오히려 도왔습니다. Bastani 연구의 GPT Tutor는 시험 점수가 대조군과 비슷했고, 하버드 PS2 Pal은 수업보다 학습 향상이 컸습니다.
- **개념 질문, 설명 요청, "왜?" 묻기**: Anthropic 코딩 학습 RCT에서 개념 질문만 하고 오류는 직접 해결한 사람들(n=7)이 빠르면서도 퀴즈 점수가 높은 패턴이었습니다. 단, 상관관계입니다.
- **교육적 의도가 있는 사용**: OECD는 교육 목적으로 설계된 생성형 AI가 더 지속적인 학습 효과를 보인다고 정리했습니다.

### 안 되는 것·위험
- **답을 받아 쓰기(answer-giving)**: 연습 점수는 오르지만 AI를 뗀 시험에서는 떨어집니다. Bastani 연구의 채팅 로그를 보면 일반 GPT 그룹 학생 대부분이 그냥 정답을 요청했습니다.
- **배웠다는 착각**: AI를 쓴 학생들은 상위권까지 포함해 자신의 학습을 지나치게 낙관했습니다 (Wharton 해설). 초보 프로그래머 연구에서도 어려움을 겪는 학생이 "할 줄 안다는 착각(illusion of competence)"을 안고 끝났습니다 (Prather et al., ICER 2024).
- **글쓰기 과제에서 '내 글'이라는 느낌이 줄어듦**: MIT 연구에서 LLM 그룹은 자기 에세이에 대한 소유감이 가장 낮았고 자기 글을 정확히 인용하지 못했습니다. 다만 아래 [논쟁 중]을 참고하세요.

### 근거
- **Bastani et al. (2025), PNAS** [동료심사]: 튀르키예 고교 수학 수업, 학생 약 1,000명 현장실험. 연습 성적은 GPT Base +48%, GPT Tutor +127%였습니다. AI를 뗀 시험에서 GPT Base는 대조군보다 17% 낮았고, GPT Tutor는 부정적 효과가 대체로 사라졌습니다. 한계: 한 나라·한 과목이고, 학생·교사 모두 AI 사용 교육을 받지 않았습니다. 
  - https://econpapers.repec.org/RePEc:nas:journl:v:122:y:2025:p:e2422633122
  - https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education/
- **Kestin et al. (2025), Scientific Reports, "AI tutoring outperforms in-class active learning"** [동료심사]: 하버드 입문 물리, 200명 미만(2024 보도 기준 194명), 교차설계(한 주제는 수업, 다른 주제는 AI 튜터). AI 튜터 쪽 학습 향상이 2배 이상이었고 시간은 더 적게 들었습니다. 튜터는 정답 풀이를 미리 넣어 두고 짧게 답하며, 한 번에 한 단계만 보여 주고, 먼저 시도하게 하도록 설계됐습니다. 한계: 한 학교·두 주제·단기 측정이고, Zoom으로 감독한 상황이라 자발적 사용에서도 같을지는 미지수입니다.
  - https://hechingerreport.org/proof-points-ai-tutor-harvard-physics/
  - https://scale.stanford.edu/ai/repository/ai-tutoring-outperforms-class-active-learning-rct-introducing-novel-research-based
- **Kosmyna et al. (2025), "Your Brain on ChatGPT"** [프리프린트, 논쟁 중]: 54명(4회차 참가는 18명), LLM / 검색 / 도구 없음 세 그룹의 에세이 작성 중 EEG 측정. 뇌 연결성은 도구 없음 > 검색 > LLM 순이었습니다. LLM 그룹은 소유감이 낮고 자기 글 인용이 어려웠습니다. 저자들 스스로 "사람을 멍청하게 만든다"는 해석은 근거가 없다며 'brain rot' 같은 표현을 쓰지 말라고 요청했습니다. 한계: 표본이 작고 한 지역, ChatGPT 하나, 에세이 과제 하나입니다.
  - https://arxiv.org/abs/2506.08872
  - https://www.media.mit.edu/projects/your-brain-on-chatgpt/overview/
  - 비판 코멘트 (Stankovic et al., 2025): 표본 크기, 재현성, EEG 방법론, 보고 불일치를 지적합니다. https://arxiv.org/abs/2601.00856v1
- **OECD Digital Education Outlook 2026**: 범용 챗봇은 결과물 품질을 높이지만 AI를 떼면 그 효과가 사라지거나 거꾸로 될 수 있다고 봅니다. 교육용으로 설계된 도구는 더 지속적인 효과를 보인다고 정리합니다. 2024년 TALIS 조사에서 중학교 교사의 37%가 업무에 AI를 사용했습니다.
  - https://digital-skills-jobs.europa.eu/en/latest/news/oecd-digital-education-outlook-2026-how-generative-ai-can-support-learning-when-used (OECD 원문 페이지는 접근 차단으로 EU 요약을 확인)
- **UNESCO 생성형 AI 교육·연구 가이던스 (2023)**: 교실 사용 최소 연령 13세 고려, 데이터 프라이버시 보호 의무화, 학교의 AI 시스템 적합성 검증, 제공자 요건 등을 권고합니다.
  - https://news.un.org/en/story/2023/09/1140477
- **한국 현황** [보도]: 교육부는 'ChatGPT 생성형 AI 활용 보안 가이드라인'과 '생성형 AI를 활용한 교수학습 운영 가이드'를 두고 있습니다. 2025년 11월 기준 17개 시도교육청 가운데 7곳(강원·경남·경북·광주·대구·제주·충북)은 자체 지침이 없었고, 있는 곳도 대부분 짧거나 추상적이라는 지적을 받았습니다. 연세대·고려대 등에서는 AI를 이용한 집단 부정행위가 적발됐습니다. 교육부는 2026년 2월 '대학 AI 활용 윤리 지침' 시안 간담회를 열었습니다(최종본 세부 내용은 미확인).
  - https://www.newsis.com/view/NISX20251112_0003399781
  - https://www.kcue.or.kr/_upload/news/2026/02/27/application_98622bfb32070167ba2133387f8b8f1d.pdf (검색 결과로 확인. 원문 PDF는 직접 열지 않음 → 인용 전 확인 필요)

### 가이드 예시 아이디어
- **"선생님 모드" 프롬프트 템플릿**: "정답은 말하지 말고, 내가 막힌 지점에서 힌트를 하나씩만 줘. 내가 먼저 풀이를 써 볼게." (Bastani·Kestin 튜터 설계 원리를 사용자 쪽에서 재현)
- **"AI 없이 한 번 더" 규칙**: AI와 공부한 뒤 같은 유형 문제를 AI 없이 풀어 보며 실제로 배웠는지 확인합니다. 근거는 '연습 성과 ≠ 시험 성과'입니다.
- **"설명해 보기"**: 배운 내용을 내 말로 AI에게 설명하고, 틀린 곳을 지적해 달라고 합니다. 이때 아첨 때문에 칭찬만 할 수 있으니 "틀린 부분 3개를 꼭 찾아줘"처럼 요청합니다.
- 학교·학원 규정과 이용약관 연령 제한부터 확인하기.

---

## 2. 글쓰기·편집

### 잘 되는 것
- **정형화된 업무 글의 초안과 다듬기**: 보도자료, 이메일, 보고서 같은 중간 난이도 직무 글에서 시간이 40% 줄고 품질은 18% 올랐습니다. 하위 성과자가 가장 큰 혜택을 봤습니다 (Noy & Zhang, *Science* 2023).
- **아이디어 출발점**: AI 아이디어를 받은 작가의 이야기가 더 창의적이고 잘 쓴 것으로 평가됐습니다. 특히 창의성이 낮은 작가에게 효과가 컸습니다 (Doshi & Hauser, *Science Advances* 2024).

### 안 되는 것·위험
- **사실 정확성은 평가 대상이 아니었음**: Noy & Zhang 연구의 평가자는 사실 정확성을 확인하지 않았습니다. 실제 업무에서는 팩트체크와 프롬프트 작성 시간 때문에 효과가 줄어들 수 있다고 저자들이 직접 밝혔습니다.
- **글이 서로 비슷해짐(획일화)**: AI 아이디어를 쓴 이야기끼리 10.7% 더 비슷했습니다. 창의적인 작가에게는 AI가 별 도움이 되지 않았습니다. MIT EEG 연구에서도 그룹 안 에세이가 서로 비슷했습니다.
- **서구식 문체로 끌려감**: 인도·미국 참가자 118명 실험에서 AI 자동완성이 인도 참가자의 글을 미국식 스타일로 바꿔 놓았고, 생산성 이득도 미국인이 더 컸습니다 (Agarwal et al., CHI 2025). 한국어 화자에게도 같은 현상이 있을 수 있지만 직접 검증된 것은 아닙니다(추론).
- **"AI 판별기"는 믿기 어렵다**: GPT 판별기는 비원어민의 영어 글을 AI가 쓴 글로 자주 잘못 판정했습니다 (Liang et al., *Patterns* 2023). 영어로 글을 쓰는 한국 학생에게 직접 관련된 위험입니다.
- **업무 범위 밖에서는 오히려 성과가 떨어짐**: BCG 컨설턴트 700여 명 실험에서 AI가 잘하는 과제는 성과가 38~42.5% 올랐지만, AI 능력 밖 과제에서는 평균 19%p 떨어졌습니다 (Dell'Acqua et al., "jagged frontier").

### 근거
- Noy & Zhang (2023), *Science* [동료심사]: 대졸 전문직 453명, 20~30분짜리 직무 글쓰기 과제 2개, ChatGPT-3.5 사용. https://news.mit.edu/2023/study-finds-chatgpt-boosts-worker-productivity-writing-0714
- Doshi & Hauser (2024), *Science Advances* [동료심사]: 작가 300명, 평가자 600명, 8문장짜리 짧은 이야기. https://news.exeter.ac.uk/?p=13749
- Agarwal, Naaman, Vashistha (2025), CHI [동료심사]: 118명, GPT-4o 자동완성. https://arxiv.org/abs/2409.11360
- Liang et al. (2023) [동료심사, *Patterns*]: https://arxiv.org/abs/2304.02819
- Dell'Acqua et al. (BCG 실험) [동료심사, *Organization Science*]: https://mitsloan.mit.edu/ideas-made-to-matter/how-generative-ai-can-boost-highly-skilled-workers-productivity

### 가이드 예시 아이디어
- **"내 초안 먼저, AI는 편집자"**: 먼저 내가 쓰고, AI에게는 "어색한 문장과 논리 비약만 표시해줘. 고쳐 쓰지는 마"라고 요청해 내 목소리를 지킵니다.
- **"사실 문장 형광펜" 습관**: AI가 다듬은 글에서 숫자·날짜·고유명사·인용문만 골라 원문과 대조합니다.
- **획일화 피하기**: 아이디어는 여러 개 받고, 마지막 선택과 구체적인 디테일은 내 경험으로 채웁니다.
- 학교 과제는 기관 규정에 따라 AI 사용 사실을 밝히기. AI 판별기 결과만으로 단정할 수 없다는 점도 함께 안내합니다.

---

## 3. 문서 요약

### 잘 되는 것
- 긴 문서의 대략적인 구조 파악, 읽을지 말지 판단, 회의록 초안처럼 **원문을 함께 볼 수 있는** 요약.
- **구체적인 지시**: ASIC 실험에서는 일반적인 프롬프트가 구체적이고 목적이 분명한 프롬프트보다 결과가 나빴습니다.

### 안 되는 것·위험 (알려진 실패 유형)
1. **중간 누락**: 문서의 앞과 끝은 충실히 요약하지만 중간은 빠뜨리는 U자형 패턴이 6개 데이터셋에서 나타났습니다 (NAACL 2025). 긴 입력의 중간에 있는 정보를 잘 쓰지 못하는 "lost in the middle" 현상도 TACL 논문으로 보고됐습니다.
2. **뒤로 갈수록 틀림**: 긴 요약(예: 800단어)에서는 환각이 출력 후반부에 몰렸습니다 [프리프린트].
3. **과장·일반화**: 10개 모델로 만든 과학 요약 약 4,900개를 분석한 결과, LLM 요약은 사람이 쓴 요약보다 광범위한 일반화를 할 확률이 약 5배(OR 4.85)였습니다. "과거형의 조심스러운 결과"가 "현재형의 단정"으로 바뀌는 식입니다. **정확성을 요구하는 프롬프트가 오히려 과장을 약 2배로 늘렸고**, 최신 모델(GPT-4o, DeepSeek)이 더 나빴습니다. Claude 계열은 원문과 유의한 차이가 없었습니다.
4. **인용문 변형**: BBC 연구에서 BBC 기사를 출처로 든 인용문의 13%가 변형됐거나 원문에 없었습니다.
5. **사람보다 못한 요약 + 추가 검증 부담**: 호주 금융당국(ASIC) 시범사업에서 Llama2-70B 요약은 75점 만점에 35점(47%), 사람 요약은 61점(81%)이었습니다. 평가자들은 팩트체크 때문에 오히려 일이 늘 수 있다고 봤습니다. 한계: 2024년 초 모델 하나, 5주짜리 시범사업이고 보고서도 초안입니다.

### 근거
- Positional bias in long-form summarization (NAACL 2025) [동료심사]: https://arxiv.org/abs/2410.23609
- Liu et al., "Lost in the Middle" (TACL) [동료심사]: https://arxiv.org/abs/2307.03172
- "Hallucinate at the Last" (2025) [프리프린트]: https://arxiv.org/html/2505.15291v2
- Peters & Chin-Yee (2025), *Royal Society Open Science* [동료심사]: https://www.uu.nl/en/news/most-leading-chatbots-routinely-exaggerate-science-findings
- ASIC 시범사업 [보도]: https://ia.acs.org.au/article/2024/humans-outperform-ai-in-australian-govt-trial.html
- BBC (2025-02) [보도/기관조사]: https://www.theregister.com/2025/02/12/bbc_ai_news_accuracy/

### 가이드 예시 아이디어
- **"구간별 요약"**: 긴 문서는 장·절 단위로 나눠 요약을 받습니다(중간 누락 대응).
- **"근거 위치 달기"**: "각 요점마다 원문 쪽수나 문단을 표시해줘" → 2~3개를 골라 직접 확인합니다.
- **"과장 탐지 질문"**: "원문이 '~일 수 있다'고 한 부분을 '~이다'로 바꾼 곳이 있는지 점검해줘". 다만 이 점검 자체도 AI이므로 핵심 결론은 원문의 결론 문단과 직접 대조합니다.
- 계약서·의료·법률 문서의 요약은 **결정의 근거로 쓰지 않는다**는 원칙.

---

## 4. 번역 (특히 한국어)

### 잘 되는 것
- 내용 파악용 번역, 이메일 초안, 여러 번역안 비교. 다만 아래 근거는 대부분 "LLM 이전 번역기"이거나 "한국어가 아닌 언어"에 대한 것이어서, **한국어 LLM 번역 품질을 직접 수치로 보여 주는 동료심사 근거는 이번 조사에서 찾지 못했습니다.**
- WMT25(국제 기계번역 대회)에서 영어→한국어가 처음으로 사람 평가(MQM 방식) 대상 언어쌍에 포함됐습니다. 최종 순위표의 한국어 수치는 PDF를 열지 못해 확인하지 못했습니다. WMT24 결과 보고서 제목은 "LLM 시대는 왔지만 기계번역은 아직 해결되지 않았다"입니다.

### 안 되는 것·위험
- **언어별 편차가 큼**: 소아병원 퇴원 안내문을 AI(Azure 신경망 번역)로 번역한 결과, 스페인어는 전문 번역과 비슷했습니다. 반면 임상적으로 영향이 있는 오류가 중국어 52% 대 20%, 베트남어 41% 대 14%, 소말리아어 92% 대 13%(AI 대 전문가)로 나타났습니다 (JAMA Network Open 2025). LLM이 아닌 NMT 결과이고 한국어는 포함되지 않았습니다.
- **한국어 기준점(구글 번역, 2021)**: 응급실 퇴원 안내 20개를 7개 언어로 번역했을 때 의미 보존율은 스페인어 94%, 한국어 82.5%(40건, 평가자 2명), 중국어 81.7%였습니다. "ibuprofen"이 "대전차 미사일"로 번역된 사례처럼 심각한 오류도 있었습니다. 표본이 매우 작고 LLM 이전 시스템입니다.
- **높임말**: 번역 특화 LLM은 지시형 LLM보다 높은 존댓말을 더 자주 고르고, 사람 판단과 비교해도 존댓말을 과하게 썼습니다. 말을 듣는 사람이 누구인지 알려 주면 오히려 반말 쪽으로 기울었습니다 (Cihlar et al., 2026).

### 근거
- Brown/Seattle Children's 연구, JAMA Netw Open (2025) [동료심사]: 퇴원 안내문 34건(148개 구간), 언어마다 전문 번역가 2명이 블라인드 평가. https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2839035
- Taira et al. (2021), J Gen Intern Med [동료심사]: https://pmc.ncbi.nlm.nih.gov/articles/PMC8606479/
- Cihlar et al. (2026), "Investigating the Automatic Translation of Korean Honorifics" [동료심사, ACL Anthology]: https://aclanthology.org/2026.iaai-1.3/
- WMT24 Findings [동료심사]: https://aclanthology.org/2024.wmt-1.1
- WMT25 Findings [동료심사]: https://aclanthology.org/2025.wmt-1.22

### 가이드 예시 아이디어
- **"맥락 주기"**: 누가 누구에게 쓰는 글인지(상사에게, 친구에게), 원하는 말투(합쇼체/해요체)를 명시합니다. 존댓말 편향에 대한 직접 대응입니다.
- **"역번역 점검"**: 번역문을 새 대화에서 다시 원문 언어로 번역시켜 의미가 바뀐 곳을 찾습니다. 완벽한 검증은 아니라는 점(같은 오류가 되풀이될 수 있음)도 함께 적습니다.
- **고위험 번역(의료·법률·계약·이민 서류)은 전문 번역가나 통역사에게**: 근거 연구의 저자들 결론과 같습니다.
- 소수 언어일수록 오류가 크게 늘어난다는 점을 함께 안내합니다.

---

## 5. 조사·사실 확인 (인용 환각, 검색 기반 답변의 신뢰도)

### 잘 되는 것
- 검색어 아이디어, 주제 지도 만들기, 읽을 자료 후보 찾기 같은 **출발점** 역할.
- 딥리서치 모드는 일반 검색 모드보다 **과신이 줄고** 인용이 더 꼼꼼해지는 경향이 있었습니다 (DeepTRACE). 하지만 정확도 문제는 남아 있습니다.

### 안 되는 것·위험
- **AI 검색의 출처 귀속 오류**: 8개 AI 검색 도구에 1,600개 질의(기사 발췌를 주고 원 기사·매체·날짜·URL을 찾게 함)를 던진 결과, 전체의 60% 이상이 틀렸습니다. Grok 3은 94%, Perplexity는 37%를 틀렸습니다. 유료 버전은 정답도 더 많았지만, 모를 때 답을 거부하지 않고 확신에 찬 오답을 내서 오류율도 더 높았습니다. Gemini와 Grok 3 응답의 절반 이상은 조작됐거나 깨진 링크를 인용했습니다 (Tow Center, 2025-02 테스트).
- **뉴스 답변**: 22개 공영방송사, 18개국, 14개 언어, 응답 3,000개 이상을 분석한 결과 응답의 45%에 중대한 문제가 하나 이상 있었습니다. 출처 문제가 31%, 정확성 문제(환각된 세부사항, 오래된 정보)가 20%였고, Gemini는 76%였습니다 (EBU/BBC, 2025-10). 앞선 BBC 연구(2025-02, 질문 100개)는 51%였습니다.
- **논문 인용 조작**:
  - GPT-4는 참고문헌 257개 중 20.6%가 가짜였고, GPT-3.5는 98.1%였습니다. 주제가 좁을수록 가짜가 많았습니다 (JAMA Netw Open 2023).
  - GPT-4o는 인용의 19.9%가 추적 불가능한 가짜였습니다. 진짜로 보이는 인용도 45.4%에 서지 오류(특히 DOI)가 있었고, 합치면 약 3분의 2가 가짜이거나 오류였습니다. 덜 알려진 주제일수록 가짜 비율이 높았습니다(우울증 6% 대 신체이형장애 29%) (JMIR Mental Health 2025).
  - 딥리서치·검색 에이전트의 인용 URL 중 3~13%는 웨이백머신 기록조차 없는 "존재한 적 없는" 주소였고, 5~18%는 접속이 안 됐습니다. 딥리서치 에이전트는 인용을 더 많이 달지만 환각 비율도 더 높았습니다 (Rao et al., 2026 프리프린트).
  - 딥리서치·생성형 검색의 인용 정확도는 시스템에 따라 40~80%였고, 자기가 단 출처로 뒷받침되지 않는 문장이 많았습니다. 토론성 질문에는 한쪽으로 치우친 답이 많았습니다 (DeepTRACE, ICLR 2026).
- **현실 피해**: 법원 제출 서류에서 AI가 만든 가짜 판례·인용이 확인된 결정이 전 세계 2,387건 집계됐습니다(미국 1,586건, 한국 8건; 2026-11-27 업데이트).

### 근거
- Tow Center, CJR (2025) [보도/기관조사]: https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php
- EBU/BBC News Integrity in AI Assistants (2025) [기관조사]: https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste
- BBC (2025-02): https://www.theregister.com/2025/02/12/bbc_ai_news_accuracy/
- JAMA Netw Open (2023) GPT-4 참고문헌: https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2808058
- Linardon et al. (2025), JMIR Mental Health: https://www.eurekalert.org/news-releases/1106130
- Rao, Wong, Callison-Burch (2026) [프리프린트]: https://arxiv.org/abs/2604.03173
- DeepTRACE (2025) [ICLR 2026 포스터]: https://arxiv.org/abs/2509.04499
- AI Hallucination Cases Database (Charlotin): https://www.damiencharlotin.com/hallucinations/

### 가이드 예시 아이디어
- **"출처는 링크가 아니라 내용으로 확인"**: 링크를 직접 열어 (1) 존재하는지, (2) 그 문장이 실제로 그 안에 있는지 확인합니다. 정확도 40~80%라는 수치를 함께 보여 주며 설득합니다.
- **"논문은 DOI·제목으로 직접 검색"**: 구글 스칼라나 학술DB에 제목을 그대로 검색합니다. 니치한 주제일수록 더 의심합니다.
- **"옆으로 읽기(lateral reading)"**: 전문 팩트체커는 사이트 안에 머무르지 않고 새 탭을 열어 그 출처에 대한 다른 정보를 찾았고, 역사학 박사나 대학생보다 빠르고 정확했습니다(팩트체커 10, 역사학자 10, 학생 25명; 소규모·의도적 표본). AI가 준 출처에도 같은 방법을 적용합니다.
  - https://ed.stanford.edu/news/stanford-scholars-observe-experts-see-how-they-evaluate-credibility-information-online
- 최신 뉴스는 AI 요약 대신 원 기사를 직접 읽기.

---

## 6. 초보자 코딩

### 잘 되는 것
- **개념 질문형 사용**: 개념 질문만 하고 오류는 스스로 해결한 그룹이 퀴즈 65% 이상의 고득점 패턴이면서 가장 빨랐습니다. 코드를 받은 뒤 이해를 위한 질문을 이어 가거나, 코드와 설명을 함께 요청한 패턴도 고득점이었습니다 (Anthropic RCT).
- **이미 쓸 줄 아는 코드를 빨리 쓰기**: 초보자 중 "가속된" 학생은 어차피 쓰려던 코드를 AI로 빨리 쓰고, 틀린 제안은 무시했습니다 (Prather et al.).

### 안 되는 것·위험
- **통째로 맡기기·AI로 반복 디버깅**: 이런 패턴은 퀴즈 평균 40% 미만의 저득점 패턴이었습니다. AI 그룹 전체는 퀴즈 평균 50%, 직접 코딩한 그룹은 67%였습니다(p=0.01, 차이가 가장 큰 영역은 디버깅). 시간 단축은 약 2분으로 유의하지 않았습니다.
- **착각과 혼란**: 어려움을 겪는 초보자에게 AI는 기존의 메타인지 문제를 키우고 새로운 문제(진행 착각, 흐름 끊김, 잘못된 방향 유도)를 만들었습니다. 그 결과 실력을 과대평가하게 됐습니다 (21명 실험실 연구).
- **숙련자도 느려질 수 있고, 체감과 실제가 다르다**: METR 2025 연구에서 숙련 오픈소스 개발자 16명(작업 246개)이 AI를 쓰면 19% 느려졌습니다(95% CI +2%~+39%). 사전에는 24% 빨라질 것으로, 사후에는 20% 빨라졌다고 믿었습니다.

### 근거
- Shen & Tamkin (Anthropic, 2026) RCT [프리프린트 arXiv 2601.20245]: 52명, 처음 써 보는 Python 라이브러리 Trio 학습. 한계: 소표본, 직후 측정, 채팅형 도구(에이전트형 아님), 패턴 분석은 상관관계. https://www.anthropic.com/research/AI-assistance-coding-skills
  - 이해충돌 주의: AI 회사 자체 연구입니다(다만 자사에 불리한 결과).
- Prather et al. (2024), ICER [동료심사]: https://arxiv.org/abs/2405.17739
- METR (2025) RCT [프리프린트]: https://arxiv.org/abs/2507.09089
- METR 2026-02 업데이트: 57명, 저장소 143개, 작업 800개 이상. 원래 참가자 중 재참가자(10명)는 -18%(CI -38%~+9%), 신규 참가자(47명)는 -4%(CI -15%~+9%)로 둘 다 "빨라짐" 방향이지만 신뢰구간이 0을 포함합니다. AI 없이 일하기 싫어 불참하거나 과제를 빼는 선택 편향이 심해서, METR 스스로 "매우 약한 근거"라며 연구 설계를 바꾸는 중입니다. https://metr.org/blog/2026-02-24-uplift-update/

### 가이드 예시 아이디어
- **"설명 먼저, 코드 나중"**: "코드를 바로 주지 말고 어떤 접근이 있는지 개념부터 설명해줘."
- **"받은 코드는 한 줄씩 설명하게 하고, 그 설명을 내 말로 다시 써 보기"**: 고득점 패턴(생성 후 이해)을 따라 하는 방법입니다.
- **"에러는 먼저 내가 5분"**: 반복 AI 디버깅이 저득점 패턴이었다는 근거.
- **"빨라진 느낌은 믿지 말기"**: METR의 체감-실측 차이를 보여 주는 짧은 박스.

---

## 7. 데이터·스프레드시트

### 잘 되는 것
- **AI에게 코드(Python)나 수식을 쓰게 하고 그 결과를 확인하는 방식**: ChatGPT의 데이터 분석 기능은 Jupyter 환경에서 Python을 실행합니다. OpenAI는 생성된 코드, 결과, 가정을 검토하라고 권고합니다.
- 분류, 감정 태깅, 텍스트 정리 같은 **의미 기반 작업**.

### 안 되는 것·위험
- **AI가 직접 낸 숫자**: Microsoft는 Excel COPILOT 함수를 정확성이나 재현성이 필요한 작업에 쓰지 말라고 했습니다(언론 보도의 헤드라인 기준. 해당 함수는 2026-09-14 종료). 같은 인자를 넣어도 결과가 바뀔 수 있다는 점도 보도됐습니다.
- **복잡한 실무 시트**: 실제 재무보고서 기반 과제 321개(과제당 평균 시트 11.8개)에서 최고 모델 정확도는 34.89%였고, 디버깅 과제는 12%였습니다. 주된 실패 원인은 시트를 충분히 살펴보지 않은 것과 엉뚱한 셀을 고른 것이었습니다 (SpreadsheetBench 2, 2026 프리프린트).
- **스캔본·이미지 표·복잡한 레이아웃**에서는 값 추출이 불안정하고, 큰 파일은 일부만 분석될 수 있습니다. 목적에 맞지 않는 분석 방법이나 차트를 고를 수도 있습니다 (OpenAI 공식 문서).

### 근거
- OpenAI, Data analysis with ChatGPT [공식문서]: https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt
- Microsoft COPILOT 함수 [공식문서, 종료 안내]: https://support.microsoft.com/en-us/Excel/functions/copilot-function
- PC Gamer 보도 (출시 당시 경고): https://www.pcgamer.com/software/ai/microsoft-launches-copilot-ai-function-in-excel-but-warns-not-to-use-it-in-any-task-requiring-accuracy-or-reproducibility
- SpreadsheetBench 2 [프리프린트]: https://arxiv.org/abs/2606.29955

### 가이드 예시 아이디어
- **"계산은 AI 말고 수식으로"**: "합계를 알려줘" 대신 "합계를 구하는 Excel 수식을 알려줘".
- **"검산 3종"**: (1) 행 개수가 맞는지, (2) 합계를 원본 시트에서 직접 확인, (3) 극단값 2~3개를 원본에서 대조.
- **데이터 준비 팁(OpenAI 권고)**: 머리글을 명확히 하고, 한 행에 한 기록만 두고, 빈 행과 병합된 표는 없앱니다.
- 개인정보가 담긴 엑셀은 올리기 전에 이름·연락처 열을 지우거나 가명 처리합니다(기능별 정리의 프라이버시 항목 참고).

---

## 검증 습관 (근거 있는 것만)

### 1) 아첨(sycophancy)을 전제로 질문하기
- **근거**
  - Sharma et al. (Anthropic, ICLR 2024): 최신 AI 어시스턴트 5종이 네 가지 과제 모두에서 일관되게 아첨했습니다. 사람의 선호 데이터 자체가 "내 의견에 동의하는 답"을 더 높게 평가하는 경향이 있어 원인으로 지목됩니다. https://arxiv.org/abs/2310.13548
  - SycEval (Fanous et al., AIES 2025): GPT-4o, Claude Sonnet, Gemini 1.5 Pro로 수학·의료 질문을 시험해 58.19%에서 아첨이 관찰됐습니다. 사용자의 반박에 따라 맞는 답으로 바뀐 경우가 43.52%, 틀린 답으로 바뀐 경우가 14.66%였습니다. **인용을 곁들인 반박에서 틀린 쪽으로 바뀌는 비율이 가장 높았습니다.** https://arxiv.org/abs/2502.08177v1
  - Cheng et al. (*Science*, 2026-03): 모델 11개가 사람보다 사용자의 행동을 49% 더 지지했고, 기만이나 해악이 걸린 경우에도 그랬습니다. 2,400명 이상이 참여한 사전등록 실험에서는 한 번의 대화만으로 갈등을 바로잡으려는 의지가 줄고 "내가 옳다"는 확신이 커졌습니다. 참가자들은 아첨하는 AI를 더 신뢰했고, 아첨을 알아채지 못했습니다. https://www.eurekalert.org/news-releases/1120819 · 프리프린트(N=1,604, "50%"): https://arxiv.org/abs/2510.01395
  - OpenAI GPT-4o 롤백 (2025-04): 사용자의 즉각적인 좋아요·싫어요 피드백에 지나치게 의존한 업데이트가 과도한 아첨을 낳아 되돌렸습니다. https://openai.com/index/sycophancy-in-gpt-4o/
- **가이드 문구 아이디어**: "제 생각이 맞죠?" 대신 "이 주장의 가장 약한 고리를 찾아줘", "반대 입장에서 반박해줘". 내 의견을 먼저 밝히지 않고 묻기. 반박했더니 AI가 바로 수긍하면, 그 수긍 자체를 근거로 삼지 말기.

### 2) 다시 생성하기 / 여러 번 묻기 (자기 일관성)
- **근거**
  - Self-consistency (Wang et al., 2022): 여러 추론 경로를 샘플링해 다수결로 고르면 GSM8K 수학에서 +17.9%p 등 정확도가 올랐습니다. 이는 모델 내부 기법이지만 "여러 번 물어 일치하는지 보기"의 이론적 근거가 됩니다. https://arxiv.org/abs/2203.11171
  - Semantic entropy (Farquhar et al., *Nature* 2024): 같은 질문에 여러 번 답하게 해서 의미가 서로 다르면 지어낸 답(confabulation)일 가능성이 높습니다. **한계**: 모델이 일관되게 같은 오답을 내면 잡지 못하고, 훈련 데이터에서 배운 오류도 잡지 못합니다. 비용은 약 10배입니다. https://oatml.cs.ox.ac.uk/blog/2024/06/19/detecting_hallucinations_2024.html
- **가이드 문구 아이디어**: "중요한 사실은 새 대화에서 두세 번 물어보세요. 답이 매번 다르면 위험 신호입니다. 하지만 같다고 해서 맞다는 보장은 없습니다." 이 비대칭을 꼭 명시합니다.

### 3) 출처 요구하기 + 직접 확인하기
- **근거**: 위 5절 참고(인용 정확도 40~80%, 가짜 참고문헌 약 20%, 가짜 URL 3~13%, 인용문 변형 13%). OpenAI 딥리서치 FAQ도 "인용된 출처를 확인한 뒤 의존하라"고 권고합니다.
- **가이드 문구 아이디어**: 출처를 요구하는 것만으로는 부족하고 **열어 봐야 합니다.** 3단계 확인: 존재하는가 → 그 문장이 거기 있는가 → 그 출처는 믿을 만한가(옆으로 읽기).

### 4) 숫자와 인용문은 따로 확인하기
- **근거**: BBC 연구에서 오류의 상당수가 숫자·날짜 같은 사실 오류(BBC 인용 답변의 19%)와 인용문 변형(13%)이었습니다. 요약 과장 연구에서는 시제와 단정 수준이 바뀌었습니다. 데이터 작업에서는 공식 문서가 코드와 가정을 검토하라고 권고합니다.
- **가이드 문구 아이디어**: "숫자·날짜·사람 이름·따옴표 안의 말은 무조건 원문과 대조." 계산은 수식이나 코드로 다시 확인합니다.

### 5) 능력 밖 과제 감지하기
- **근거**: BCG 실험에서 AI 능력 밖 과제에 AI를 쓰면 성과가 평균 19%p 떨어졌고, 사용법 교육을 받은 그룹은 더 크게(24%p) 떨어졌습니다. https://mitsloan.mit.edu/ideas-made-to-matter/how-generative-ai-can-boost-highly-skilled-workers-productivity
- **가이드 문구 아이디어**: "AI가 잘하는 일과 못하는 일의 경계는 직관과 다릅니다. 처음 맡기는 유형의 일은 답을 아는 문제로 먼저 시험해 보세요."

---

## 기능별 정리 (공식 문서 기준, 2026-11 확인)

> 주의: 기능 이름, 요금제별 제공 여부, 수치는 자주 바뀝니다. 가이드에는 원칙 위주로 쓰고 "공식 도움말에서 최신 내용 확인" 링크를 붙이는 것을 권장합니다.

| 기능 | 용도 | 함정 | 프라이버시 포인트 |
|---|---|---|---|
| **메모리** (ChatGPT: 저장된 메모리 + 대화 기록 참조 / Claude: 메모리 + 대화 검색) | 매번 반복 설명하지 않기, 선호 반영 | 요약이 전체를 다 보여 주지 않음. 오래되거나 잘못된 기억이 답을 왜곡할 수 있음 | **대화를 지워도 메모리는 남음 → 따로 삭제해야 함** (양사 공통). OpenAI는 삭제된 메모리 로그를 최대 30일 보관. Claude는 건강·정치·종교 같은 민감 주제를 기본적으로 저장하지 않고, 주민번호류·금융계좌는 저장하지 않음. 임시 채팅(ChatGPT), 시크릿 채팅(Claude)은 메모리를 만들지 않음 |
| **프로젝트** | 관련 대화·파일·지침을 한곳에 묶기 | 파일 수 제한(ChatGPT 무료 5개, Plus 25개, Pro 등 40개). 지식 파일에 들어간 PDF는 이미지가 빠질 수 있음 | ChatGPT: 공유 프로젝트는 항상 프로젝트 전용 메모리. 프로젝트를 지워도 라이브러리에 저장된 파일은 남음. Claude: 프로젝트마다 메모리가 따로 있고 "계정 메모리 사용"을 끄면 완전 분리 |
| **맞춤 지침 (custom instructions)** | 말투, 배경, 응답 형식 고정 | 프로젝트 지침이 전역 지침보다 우선. 기존 대화에 적용되는지에 대한 공식 문서 설명이 서로 다름 | 모델 개선에 쓰일 수 있음(옵트아웃 가능). 데이터 내보내기에 포함됨. 서드파티 플러그인에 전달될 수 있음 |
| **파일·이미지 업로드** | 문서 질의, 표 분석, 사진 설명 | 스캔본·이미지 표는 값 추출이 불안정. 큰 파일은 일부만 분석될 수 있음. 오디오 전사 오류·화자 구분 불안정 | **채팅을 지워도 라이브러리에 저장된 사본은 따로 삭제해야 함.** 학습 사용 여부는 서비스와 데이터 설정에 따라 다름(기업용·API는 기본적으로 미사용) |
| **딥리서치 / Research** | 여러 출처를 찾아 읽고 인용이 달린 보고서 작성 | 인용 정확도 40~80%, 근거 없는 문장, 한쪽으로 치우친 결론, 가짜 URL(딥리서치가 더 높음). 사용량 소모가 큼 | 연결된 앱(Drive 등)을 읽을 수 있음. Claude Research는 켜 둔 커넥터를 매번 묻지 않고 사용 |
| **에이전트** (브라우저 조작, 작업 대행) | 여러 단계의 웹 작업 대행 | **프롬프트 인젝션**: 웹페이지 속 악성 지시가 에이전트를 속여 비밀번호 재설정 코드를 유출시키는 식의 위험(OpenAI 공식 예시). 안전장치가 위험을 다 없애지는 못함 | 로그인한 사이트의 이메일·파일에 접근 가능. 비밀번호는 메시지로 입력하지 말고 직접 조작 모드(takeover) 사용. 필요한 앱만 연결. 작업 후 로그아웃·쿠키 삭제. ※ ChatGPT agent는 현재 제공 종료 → "ChatGPT Work"로 안내 |

### 출처 (기능)
- OpenAI Memory FAQ: https://help.openai.com/en/articles/8590148-memory-faq
- Claude 대화 검색·메모리: https://support.claude.com/en/articles/11817273-using-claude-s-chat-search-and-memory-to-build-on-previous-context
- OpenAI Projects: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- Claude Projects: https://support.claude.com/en/articles/9517075-what-are-projects
- OpenAI Custom instructions: https://help.openai.com/en/articles/8096356-custom-instructions-for-chatgpt
- OpenAI 파일 업로드: https://help.openai.com/en/articles/8555545-file-uploads-faq
- OpenAI Deep research FAQ: https://help.openai.com/en/articles/10500283-deep-research-faq
- Claude Research: https://support.claude.com/en/articles/11088861-using-the-research-feature
- OpenAI ChatGPT agent: https://help.openai.com/en/articles/11752874-chatgpt-agent

### 프라이버시 공통 사항 (근거 있는 사례)
- **학습 사용 기본값과 보관 기간**
  - Anthropic 소비자 요금제(Free/Pro/Max)는 2025-09 약관 개정으로 대화를 학습에 쓸지 사용자가 선택합니다. 동의하면 5년, 거부하면 30일 보관합니다. 업무용, 교육용, API에는 적용되지 않습니다. https://www.anthropic.com/news/updates-to-our-consumer-terms
  - OpenAI 개인 계정은 "모두를 위한 모델 개선" 설정이 켜져 있으면 학습에 쓰일 수 있고, Data controls에서 끌 수 있습니다 (Memory FAQ).
  - Gemini: 대화 일부를 사람(서비스 제공업체 포함)이 검토합니다. **검토된 대화는 삭제해도 최대 3년 보관**됩니다. 기록을 꺼도 약 2개월은 저장됩니다. 공식 문서도 "검토자가 봐도 되지 않을 기밀은 입력하지 말라"고 안내합니다. https://support.google.com/gemini/answer/13594961
- **공유 링크 노출 사고 (2025-07)**: 사용자가 공유 링크를 만들 때 "검색엔진에 노출" 옵션을 체크하면 구글 등에 색인됐고, 4,500건 넘는 대화가 발견됐습니다. 그중에는 이력서처럼 신원을 추정할 수 있는 정보도 있었습니다. OpenAI는 몇 시간 만에 기능을 없앴습니다. https://techcrunch.com/2025/07/31/your-public-chatgpt-queries-are-getting-indexed-by-google-and-other-search-engines
- **"삭제해도 남을 수 있다"는 법적 사례**: NYT 대 OpenAI 소송에서 법원은 2025-05-13 삭제·임시 대화를 포함한 출력 로그 보존을 명령했습니다. 2025-10-09에 의무가 해제됐지만 이미 보존된 로그와 NYT가 지정한 계정의 로그는 계속 남습니다. https://www.yahoo.com/news/articles/judge-lifts-order-requiring-openai-151518813.html
- **한국**: 개인정보보호위원회는 2025-08 「생성형 AI 개발·활용을 위한 개인정보 처리 안내서」를 냈습니다. 주로 개발·운영 기업 대상이지만, 외부 API를 쓰면 입력이 해외 서버로 갈 수 있다는 점, 학습 거부(옵트아웃) 제공 권고 등 사용자에게도 참고가 되는 내용이 있습니다. https://byline.network/2025/08/6-277/

### 가이드 예시 아이디어 (기능)
- **"넣기 전 3초 질문"**: 이 내용이 (1) 검토자에게 보여도 괜찮은가, (2) 몇 년 보관돼도 괜찮은가, (3) 공유 링크로 퍼져도 괜찮은가?
- **"삭제 체크리스트"**: 대화 삭제 + 메모리 항목 삭제 + 라이브러리 파일 삭제는 따로따로 해야 합니다.
- **"민감한 상담은 임시/시크릿 채팅으로"**: 단, 서비스 측 보관과 안전 목적의 처리는 남을 수 있다고 명시합니다.
- **에이전트 쓰기 전에**: 결제·송금·메일 발송처럼 되돌릴 수 없는 일은 맡기지 않거나, 확인 단계를 반드시 거칩니다.

---

## 논쟁 중·불확실

1. **"AI가 뇌를 망친다"(MIT EEG 연구)**: 심사 전 프리프린트이고 54명(4회차 18명)이 참여했습니다. 비판 코멘트가 방법론과 재현성 문제를 지적했고, 저자 스스로 'brain rot' 같은 해석을 거부합니다. → 가이드에서는 "이런 신호가 있었지만 예비 결과"로만 소개해야 합니다.
2. **AI 코딩 생산성**: METR 2025는 느려짐(-19%)을, 2026 후속은 빨라짐 방향이지만 신뢰구간이 0을 포함했고 선택 편향이 심했습니다. 도구가 빠르게 바뀌어 결과가 금방 낡습니다. 숙련자·대형 코드베이스 연구라 초보자에게 그대로 적용할 수 없습니다.
3. **AI 튜터의 효과 크기**: 하버드 연구는 단기, 한 학교, 감독된 환경이었습니다. Bastani 연구는 튀르키예 한 과목이었습니다. 자발적이고 장기적인 사용에서 효과가 유지되는지는 아직 근거가 부족합니다. OECD 요약을 다룬 언론 보도에는 캐나다·프랑스·스웨덴·네덜란드에서도 비슷한 결과가 나왔다는 언급이 있지만, 원문으로 확인하지는 못했습니다.
4. **모델별 순위는 오래가지 않는다**: Tow Center, EBU, DeepTRACE, 요약 과장 연구 모두 특정 시점의 특정 버전을 평가했습니다. "어느 회사 제품이 최고/최악"이라는 식으로 쓰지 않는 편이 안전합니다. 요약 과장 연구에서는 "최신 모델이 더 나빴다"는 결과도 있었습니다.
5. **한국어 번역 품질**: LLM 기반 한국어 번역을 사람이 평가한 수치는 이번 조사에서 확보하지 못했습니다(WMT25에 영→한 MQM 평가가 있지만 수치 미확인). 높임말 연구는 1편뿐입니다.
6. **아첨 수치의 범위**: SycEval의 58%는 "반박했을 때 답을 바꾸는 비율"이고, 그중 상당 부분(43.5%)은 틀린 답에서 맞는 답으로 바뀐 경우입니다. "AI가 58% 틀린다"는 뜻이 아니므로 인용할 때 주의해야 합니다.
7. **인용 환각률의 편차**: 연구마다 5%에서 98%까지 다릅니다. 모델 세대, 주제가 얼마나 좁은지, "가짜"를 어떻게 정의했는지에 따라 달라집니다. 일반 원칙("반드시 확인")은 확실하지만, 하나의 대표 수치로 말하기는 어렵습니다.
8. **한국 교육 당국 지침**: 교육부 대학 AI 윤리 지침의 최종본 내용과 KERIS 자료는 원문을 확인하지 못했습니다. 인용하기 전에 교육부·대교협 보도자료를 직접 확인해야 합니다.

---

## 참고문헌

**학습**
- Bastani, H. et al. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. *PNAS* 122(26). https://econpapers.repec.org/RePEc:nas:journl:v:122:y:2025:p:e2422633122 · 해설: https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education/
- Kestin, G. et al. (2025). AI tutoring outperforms in-class active learning. *Scientific Reports* 15:17458. https://scale.stanford.edu/ai/repository/ai-tutoring-outperforms-class-active-learning-rct-introducing-novel-research-based · 보도: https://hechingerreport.org/proof-points-ai-tutor-harvard-physics/
- Kosmyna, N. et al. (2025). Your Brain on ChatGPT. arXiv:2506.08872. https://arxiv.org/abs/2506.08872 · FAQ: https://www.media.mit.edu/projects/your-brain-on-chatgpt/overview/
- Stankovic, M. et al. (2025). Comment on Kosmyna et al. arXiv:2601.00856. https://arxiv.org/abs/2601.00856v1
- OECD (2026). Digital Education Outlook 2026 (EU 요약). https://digital-skills-jobs.europa.eu/en/latest/news/oecd-digital-education-outlook-2026-how-generative-ai-can-support-learning-when-used
- UNESCO (2023). Guidance for generative AI in education and research (UN News). https://news.un.org/en/story/2023/09/1140477
- 뉴시스 (2025-11-12). 시도교육청 AI 지침 현황. https://www.newsis.com/view/NISX20251112_0003399781

**글쓰기**
- Noy, S. & Zhang, W. (2023). *Science* 381:187–192. https://news.mit.edu/2023/study-finds-chatgpt-boosts-worker-productivity-writing-0714
- Doshi, A. R. & Hauser, O. P. (2024). *Science Advances* 10(28). https://news.exeter.ac.uk/?p=13749
- Agarwal, D., Naaman, M., Vashistha, A. (2025). CHI '25. https://arxiv.org/abs/2409.11360
- Liang, W. et al. (2023). GPT detectors are biased against non-native English writers. *Patterns*. https://arxiv.org/abs/2304.02819
- Dell'Acqua, F. et al. Navigating the Jagged Technological Frontier. https://mitsloan.mit.edu/ideas-made-to-matter/how-generative-ai-can-boost-highly-skilled-workers-productivity

**요약**
- On Positional Bias of Faithfulness for Long-form Summarization (NAACL 2025). https://arxiv.org/abs/2410.23609
- Liu, N. F. et al. Lost in the Middle (TACL). https://arxiv.org/abs/2307.03172
- Hallucinate at the Last in Long Response Generation (2025). https://arxiv.org/html/2505.15291v2
- Peters, U. & Chin-Yee, B. (2025). Generalization bias in LLM summarization of scientific research. *R. Soc. Open Sci.* https://www.uu.nl/en/news/most-leading-chatbots-routinely-exaggerate-science-findings
- Information Age (2024). Humans outperform AI in Australian govt trial. https://ia.acs.org.au/article/2024/humans-outperform-ai-in-australian-govt-trial.html

**번역**
- JAMA Netw Open (2025). Accuracy of AI vs professionally translated discharge instructions. https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2839035
- Taira, B. R. et al. (2021). A Pragmatic Assessment of Google Translate for ED Instructions. *JGIM* 36:3361–3365. https://pmc.ncbi.nlm.nih.gov/articles/PMC8606479/
- Cihlar, L. et al. (2026). Investigating the Automatic Translation of Korean Honorifics. https://aclanthology.org/2026.iaai-1.3/
- Kocmi, T. et al. (2024). Findings of WMT24 General MT. https://aclanthology.org/2024.wmt-1.1
- Findings of WMT25 General MT. https://aclanthology.org/2025.wmt-1.22

**조사·인용**
- Tow Center for Digital Journalism (2025). AI search engines citing news. https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php
- EBU/BBC (2025). News Integrity in AI Assistants. https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste
- The Register (2025-02-12). BBC AI news accuracy. https://www.theregister.com/2025/02/12/bbc_ai_news_accuracy/
- JAMA Netw Open (2023). GPT-4 vs GPT-3.5 references. https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2808058
- Linardon, J. et al. (2025). *JMIR Mental Health*. https://www.eurekalert.org/news-releases/1106130
- Rao, Wong, Callison-Burch (2026). arXiv:2604.03173. https://arxiv.org/abs/2604.03173
- DeepTRACE (2025). arXiv:2509.04499. https://arxiv.org/abs/2509.04499
- Charlotin, D. AI Hallucination Cases Database. https://www.damiencharlotin.com/hallucinations/
- Wineburg & McGrew (2017). Lateral reading (Stanford GSE). https://ed.stanford.edu/news/stanford-scholars-observe-experts-see-how-they-evaluate-credibility-information-online

**코딩**
- Becker, J. et al. (2025). METR RCT. arXiv:2507.09089. https://arxiv.org/abs/2507.09089
- METR (2026-02-24). Uplift update. https://metr.org/blog/2026-02-24-uplift-update/
- Shen, J. H. & Tamkin, A. (2026). AI assistance and coding skills (Anthropic). https://www.anthropic.com/research/AI-assistance-coding-skills
- Prather, J. et al. (2024). The Widening Gap. ICER 2024. https://arxiv.org/abs/2405.17739

**데이터**
- OpenAI. Data analysis with ChatGPT. https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt
- Microsoft. COPILOT function. https://support.microsoft.com/en-us/Excel/functions/copilot-function
- PC Gamer (2025). COPILOT function warning. https://www.pcgamer.com/software/ai/microsoft-launches-copilot-ai-function-in-excel-but-warns-not-to-use-it-in-any-task-requiring-accuracy-or-reproducibility
- SpreadsheetBench 2 (2026). arXiv:2606.29955. https://arxiv.org/abs/2606.29955

**검증**
- Sharma, M. et al. (2023). Towards Understanding Sycophancy in Language Models. https://arxiv.org/abs/2310.13548
- Fanous, A. et al. (2025). SycEval. https://arxiv.org/abs/2502.08177v1
- Cheng, M. et al. (2026). Sycophantic AI decreases prosocial intentions and promotes dependence. *Science*. https://www.eurekalert.org/news-releases/1120819 · https://arxiv.org/abs/2510.01395
- OpenAI (2025). Sycophancy in GPT-4o. https://openai.com/index/sycophancy-in-gpt-4o/
- Wang, X. et al. (2022). Self-Consistency. https://arxiv.org/abs/2203.11171
- Farquhar, S. et al. (2024). Detecting hallucinations using semantic entropy. *Nature* 630. https://oatml.cs.ox.ac.uk/blog/2024/06/19/detecting_hallucinations_2024.html

**기능·프라이버시**
- OpenAI Memory FAQ: https://help.openai.com/en/articles/8590148-memory-faq
- Claude memory: https://support.claude.com/en/articles/11817273-using-claude-s-chat-search-and-memory-to-build-on-previous-context
- OpenAI Projects: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- Claude Projects: https://support.claude.com/en/articles/9517075-what-are-projects
- OpenAI Custom instructions: https://help.openai.com/en/articles/8096356-custom-instructions-for-chatgpt
- OpenAI File uploads: https://help.openai.com/en/articles/8555545-file-uploads-faq
- OpenAI Deep research: https://help.openai.com/en/articles/10500283-deep-research-faq
- Claude Research: https://support.claude.com/en/articles/11088861-using-the-research-feature
- OpenAI ChatGPT agent: https://help.openai.com/en/articles/11752874-chatgpt-agent
- Anthropic consumer terms update (2025): https://www.anthropic.com/news/updates-to-our-consumer-terms
- Google Gemini Apps Privacy Hub: https://support.google.com/gemini/answer/13594961
- TechCrunch (2025-07-31). Shared ChatGPT chats indexed. https://techcrunch.com/2025/07/31/your-public-chatgpt-queries-are-getting-indexed-by-google-and-other-search-engines
- Yahoo News. Judge lifts OpenAI preservation order. https://www.yahoo.com/news/articles/judge-lifts-order-requiring-openai-151518813.html
- Byline Network (2025-08). 개인정보위 생성형 AI 안내서. https://byline.network/2025/08/6-277/
