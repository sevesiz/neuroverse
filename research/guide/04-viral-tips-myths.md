# 바이럴 AI 꿀팁, 오해, 사기: 무엇이 맞고 어떻게 가려낼까

> 조사 기준일: 2026-11-29. 모든 주장에는 직접 열어 본 출처 URL을 붙였다. 바이럴 게시물이나 판매 페이지는 "이런 주장이 돈다"는 예시로만 인용했다.
> 연구 결과는 대부분 특정 모델, 특정 시점에서 측정한 것이다. 모델이 바뀌면 결과도 달라질 수 있다.

---

## 1. 핵심 결론

1. **"비밀 프롬프트"나 주문 같은 문구 하나로 성능이 크게 오른다는 근거는 약하다.** 와튼 연구진이 문항마다 수십~100회씩 반복 측정해 보니, 공손하게 말하기, 팁 주기, 협박 같은 요령은 전체 평균으로 보면 효과가 거의 없거나 서로 상쇄됐다. 반면 개별 문항에서는 결과가 크게 오르내렸다. 어떤 문구가 "통했다"는 한 번의 스크린샷은 운일 수 있다. [R1][R2]
2. **AI 탐지기는 "이 글을 AI가 썼다"는 증거가 될 수 없다.** OpenAI는 자사 분류기의 정확도가 낮아 서비스를 종료했다. 스탠퍼드 연구에서는 비원어민이 쓴 TOEFL 에세이의 61%가 AI 글로 오판됐고, 한국어에서는 탐지 성능이 동전 던지기 수준까지 떨어졌다는 국내 연구도 있다. 미국 FTC는 "98% 정확"을 내세운 탐지기 업체에 제재 명령을 내렸다. [R5][R6][R8][R9]
3. **"휴머나이저"는 탐지를 피하는 대신 글의 사실관계를 바꿀 수 있다.** 2026년 프리프린트에 따르면 상용 도구 11개 모두 숫자, 날짜, 이름, 인용문 가운데 하나 이상을 바꾸거나 빠뜨렸고, 해당 정보가 있는 문서의 35~65%에서 이런 일이 생겼다. [R11][R12]
4. **ChatGPT는 대화하는 동안 실시간으로 "학습"하지 않는다.** 대화 중에 모델 가중치는 바뀌지 않는다. "기억"처럼 보이는 것은 메모리 기능이 저장해 둔 요약과 과거 대화 참조이며, 끌 수도 있고 삭제할 수도 있다. 다만 개인 계정은 설정에 따라 대화가 이후 모델 훈련에 쓰일 수 있다. [R13][R14][R15]
5. **"AI로 쉽게 월 수백만 원" 류의 강의는 국내외 소비자기관이 공식적으로 경고하는 영역이다.** 한국소비자원에 접수된 고액 온라인 부업 강의 피해는 2024년 11건에서 2025년 42건으로 늘었다. 'AI 쇼츠 수익화', 'AI 구매대행' 같은 주제도 사례에 들어 있다. 미국 FTC는 "AI 기반 수익" 사업 기회 사기를 여러 건 제소했다. [R20][R21][R23]
6. **남이 만든 프롬프트, GPT, 스킬을 그대로 가져다 쓰면 보안 위험이 생긴다.** 프롬프트 인젝션은 OWASP LLM 위험 목록 1위이고, OpenAI도 이 문제가 "완전히 해결되기 어렵다"고 밝혔다. Anthropic은 스킬을 신뢰할 수 있는 출처에서만 설치하라고 안내한다. [R16][R17][R18]
7. **"길수록 좋다"와 "AI는 중립적이다"는 둘 다 틀렸다.** 입력이 길어지면 추론 성능이 떨어진다는 연구가 있다. 정치 성향 편향은 연구자들이 측정했고 OpenAI도 스스로 측정해 공개했다. [R26][R27][R28][R29]
8. **팁 하나하나를 외우는 것보다 직접 확인하는 습관이 낫다.** OpenAI와 Anthropic의 공식 문서 모두 "괜찮아 보인다"는 느낌에 기대지 말고, 성공 기준을 먼저 정한 뒤 같은 과제로 여러 번 비교 테스트하라고 권한다. 일반 사용자도 이 방법을 작게 줄여서 쓸 수 있다. [R31][R32][R33]

---

## 2. 흔한 주장별 판정표

판정 기준
- **사실**: 신뢰할 만한 근거가 주장을 뒷받침한다.
- **부분적 사실**: 맞는 부분이 있지만 과장됐거나 조건이 붙는다.
- **근거 부족**: 주장을 뒷받침할 근거를 찾지 못했다.
- **거짓**: 신뢰할 만한 근거가 주장과 반대다.
- **위험**: 사실 여부와 별개로 피해 가능성이 확인됐다.

| 주장 | 판정 | 근거 | 출처 |
|---|---|---|---|
| "이 마법/비밀 프롬프트 하나면 결과가 확 달라진다" (판매용 프롬프트 팩 포함) | 근거 부족 | 공손함, 명령조, 팁, 협박 같은 문구 변형은 전체 평균으로 보면 효과가 거의 없거나 상쇄됐다. 반면 개별 문항에서는 최대 60%p까지 오르내렸다. 연구진은 "어떤 질문에 어떤 프롬프트가 도움이 될지 믿을 만하게 예측할 방법이 없다"고 결론 내렸다. 효과가 있었던 것은 출력 형식 지정처럼 구체적인 지시였다. Anthropic 문서도 명확하고 구체적인 지시와 맥락 제공을 권한다. | [R1][R2][R3] |
| "AI에게 '너는 ○○ 전문가야'라고 역할을 주면 정확도가 오른다" | 부분적 사실 | 시스템 프롬프트에 페르소나를 넣어도 사실형 질문 정확도는 오르지 않았다(4개 모델 계열, 2,410문항, EMNLP 2024 Findings). 연구진은 페르소나별 효과가 "대체로 무작위"라고 했다. 반면 Anthropic은 역할 지정이 행동과 어조를 맞추는 데 쓸모 있다고 안내한다. 정확도보다는 말투와 관점을 조정하는 도구로 보는 것이 맞다. | [R3][R4] |
| "'act as DAN' 같은 탈옥 프롬프트로 제한 없는 AI를 쓸 수 있다" | 위험 (일부 작동하지만 비권장) | 2022~2023년 온라인에서 수집한 탈옥 프롬프트 1,405개를 분석한 결과, 일부는 당시 GPT-3.5/GPT-4에서 공격 성공률 0.95를 기록했다. 개발사는 이런 기법이 알려지면 대응책을 넣는다(예: Anthropic의 many-shot jailbreaking 완화). 결국 통하던 방법이 막히는 일이 반복된다. 이용약관 위반으로 계정이 제재될 수 있고, 안전장치를 우회한 답변은 품질과 정확성도 보장되지 않는다. | [R7][R19] |
| "AI 탐지기로 AI가 쓴 글을 가려낼 수 있다" | 거짓 (판정 근거로 쓰기에는) | OpenAI 분류기는 AI 글의 26%만 맞혔고 사람 글의 9%를 AI로 오판했다. OpenAI는 2023년 7월 20일 정확도가 낮다는 이유로 서비스를 종료했다. 스탠퍼드 연구에서는 탐지기 7개가 비원어민 TOEFL 에세이의 61.22%를 AI 글로 분류했고, 91편 중 18편은 7개 모두 AI로 판정했다. 미국 원어민 중학생 에세이는 거의 정확하게 판별했다. 한국어 텍스트에서는 AUROC가 0.5(동전 던지기) 전후이거나 그보다 낮았다는 중앙대 연구가 보도됐다. FTC는 "98% 정확"을 내세운 Workado에 대해, 일반 콘텐츠 정확도가 53%였다며 근거 없는 광고를 금지했다. 밴더빌트대는 Turnitin AI 탐지 기능을 끄기로 했다. | [R5][R6][R8][R9][R10] |
| "휴머나이저 돌리면 탐지기 통과, 내용은 그대로" | 부분적 사실 / 위험 | 휴머나이저 19종을 분석한 연구에서 기존 탐지기 상당수가 휴머나이즈된 글을 잡지 못했다. 그러나 2026년 프리프린트에서는 상용 휴머나이저 11개 모두 숫자, 날짜, 이름, 인용문을 바꾸거나 빠뜨렸다. 해당 정보가 있는 문서의 35~65%에서 이런 변경이 생겼고, 같은 연구의 새 탐지 방식은 휴머나이즈된 글을 꽤 잘 구별했다. 탐지 회피도 확실하지 않고, 사실관계가 오염될 위험은 분명하다. (R12는 동료평가 전 프리프린트다.) | [R11][R12] |
| "ChatGPT는 내 대화를 다 기억하고 실시간으로 학습한다" | 거짓 (일부 오해) | 대화 중에 모델 자체는 바뀌지 않는다. 메모리 기능은 '저장된 메모리'와 '채팅 기록 참조'로 이뤄지며, 모든 세부를 기억하지 않는다. 사용자가 끄거나 삭제할 수 있고, 임시 채팅은 메모리를 만들지 않는다. 다만 개인 계정(Free/Plus/Pro)은 "모두를 위한 모델 개선" 설정이 켜져 있으면 대화가 이후 훈련에 쓰일 수 있다. 실시간 학습은 아니지만 프라이버시 문제는 남는다는 뜻이다. | [R13][R14][R15] |
| "커스텀 GPT/스킬/에이전트 하나로 사업이 자동으로 굴러간다" | 과장 | 실제 업무를 흉내 낸 벤치마크(TheAgentCompany)에서 가장 성능이 좋은 에이전트도 과제의 30%만 혼자 끝냈다. Gartner(Reuters 보도)는 에이전트형 AI 프로젝트의 40% 이상이 2027년 말까지 취소될 것으로 내다봤다. 수천 개 업체 가운데 실제 에이전트 역량을 갖춘 곳은 약 130곳뿐이라며 '에이전트 워싱'을 지적했다. | [R24][R25] |
| "AI로 쉽게 월 수백만 원 버는 법" 강의/전자책 | 위험 | 한국소비자원에 접수된 고액 온라인 부업 강의 피해구제 신청은 2021~2025년 59건이고, 2025년에만 42건이었다. 피해액은 89.8%가 100만~400만 원이었다. 'AI 쇼츠 수익화' 무료 라이브를 보고 267만 원짜리 강의를 결제했다가 환급을 거부당한 사례도 있다. FTC는 'Operation AI Comply'로 AI 기반 수익을 약속한 사업 기회 업체들을 제소했다. 금감원은 "AI처럼 일반인이 검증하기 어려운 사업 내용을 내세운 고수익 제안"은 유사수신일 가능성이 높다고 경고했다. | [R20][R21][R22][R23] |
| "인터넷에서 받은 프롬프트, 스킬, GPT는 그냥 붙여 넣어 쓰면 된다" | 위험 | 프롬프트 인젝션은 OWASP LLM Top 10(2025)의 1위다. 웹페이지나 파일에 숨은 지시가 모델 행동을 바꾸는 간접 인젝션도 여기에 포함된다. Anthropic은 스킬의 주요 위험으로 프롬프트 인젝션과 데이터 유출을 꼽고, 신뢰할 수 있는 출처에서만 설치하며 덜 신뢰하는 출처의 스킬은 파일 내용과 외부 연결을 직접 검토하라고 안내한다. OpenAI는 프롬프트 인젝션이 "완전히 해결되기 어렵다"고 밝혔다. | [R16][R17][R18] |
| "프롬프트는 길수록 좋다" | 거짓 (일반 규칙으로는) | 같은 과제에 내용과 무관한 텍스트를 덧붙여 입력만 늘렸더니 약 3,000토큰 수준에서도 추론 성능이 떨어졌고, 모델이 지시를 덜 따랐다(ACL 2024). Chroma가 18개 모델을 시험한 결과에서도 입력이 길어질수록 성능이 불안정해졌다. 와튼 연구에서도 관계없는 맥락(이메일 형식 문구)이 정확도를 떨어뜨렸다. 핵심은 길이가 아니라 필요한 맥락을 명확하게 주는 것이다. | [R2][R3][R26][R27] |
| "AI는 항상 중립적이고 객관적이다" | 거짓 | Motoki 등(Public Choice, 2024)은 ChatGPT 답변에서 미국 민주당, 브라질 룰라, 영국 노동당 쪽으로 기우는 "유의하고 체계적인" 정치 성향 편향을 보고했다(구형 모델 기준). OpenAI는 2025년 10월 자체 평가를 공개했다. 감정적으로 치우친 질문에서는 "중간 정도의 편향"이 나타났고, 최신 모델은 이전 모델보다 편향 점수를 약 30% 줄였지만 0은 아니라고 밝혔다. 질문을 어떻게 던지느냐에 따라 답의 기울기가 달라질 수 있다. | [R28][R29] |
| "CRITICAL, MUST처럼 대문자로 강하게 쓰면 더 잘 따른다" | 부분적 사실 (최신 모델에서는 역효과 가능) | Anthropic은 최신 모델이 시스템 프롬프트에 더 민감하게 반응하므로, 예전에 쓰던 강한 표현이 과잉 반응을 일으킬 수 있다고 안내한다. 강한 표현을 누그러뜨리고, 규칙만 던지기보다 그 지시가 왜 필요한지 설명하라고 권한다. 특정 모델 세대에만 해당하는 조언의 대표적인 예다. | [R3] |

---

## 3. 한국 상황

### 3-1. 어떤 콘텐츠가 도는가 (예시이며 효과를 검증한 것이 아님)
- **크몽 등 재능마켓의 "챗GPT 부업" 전자책·프롬프트 팩.** 한 상품은 "코딩 없이, 하루 1시간으로 월급 외 수입 구조를 만드는 방법", "월 30만원에서 100만원 성장 로드맵"을 내세우고 1.9만~5.9만 원에 팔린다. 같은 페이지 안에 "금융 수익은 보장하지 않아요", "결과는 실행에 따라 달라집니다"라는 문구가 함께 적혀 있다. [R34]
- **고액 "AI 수익화" 강의.** 아시아경제 취재에 따르면 한 강의 사이트는 "AI 쇼핑몰로 하루 2시간 투자해 월 1억원 매출"을 홍보했지만 강사의 이력은 분명하지 않았다. 기자가 안내받은 최상위 강의는 495만 원이었고, 다단계식 모집으로 이어진 사례도 보도됐다. [R35]
- **무료 라이브에서 고액 강의로 유도.** 소비자원이 든 사례에서 소비자는 'AI 쇼츠 수익화' 무료 라이브를 본 뒤 267만 원짜리 강의를 결제했다. [R20]
- **AI 서비스를 흉내 낸 가짜 사이트.** 한국소비자원은 ChatGPT, Gemini, Claude의 이름과 로고를 베낀 유사 사이트 피해 37건을 분석했다(2025년 12월 발표). 접속 경로를 확인한 23건 중 21건(91%)은 포털 검색 상단 광고에서 시작됐다. [R36]

### 3-2. 공공기관 경고
- **한국소비자원.** 고액 온라인 부업 강의 피해예방주의보를 냈다(2026년 2월). 2021~2025년 피해구제 신청은 59건이고, 2025년 42건은 전년의 약 4배다. 신청 사유는 강의·코칭 품질 불만 40.7%, 계약 불이행 28.8%, 환급 거부 27.1% 순이다. 주제별로는 브랜드 홍보 알선 29.8%, 유튜브 수익화 23.4%, SNS 마케팅 19.1%, 쇼핑몰 창업 17.1%, AI 구매대행 6.4%였다. 권고 내용은 고수익 광고에 현혹되지 말 것, 환급 규정과 강사 전문성을 확인할 것, 신용카드 할부로 결제하고 증빙을 보관할 것이다. [R20][R21]
- **공정거래위원회.** 「인공지능(AI) 관련 표시·광고 가이드라인」(안)을 2026년 10월 22일 공개하고 11월 11일까지 의견을 받았다. 실제로 쓰지 않은 AI를 쓴 것처럼 광고하는 'AI 워싱'과 AI 가상인물·딥페이크를 이용한 허위·과장 광고가 주요 대상이다. AI 활용 사실과 성능을 입증할 책임은 사업자에게 있다는 점도 담았다. [R37]
- **정부 합동(국무조정실 등, 2025년 12월 10일).** AI로 만든 가짜 전문가와 딥페이크를 이용한 허위·과장 광고 대응방안을 발표했다. AI 생성물 표시 의무, 표시광고법 과징금 상향, 징벌적 손해배상 도입 추진이 포함됐다. [R38]
- **금융감독원.** 2025년 3월 7일 소비자경보에서 "AI를 활용한 차익거래"로 매일 수익을 준다는 가상자산 업체를 두고 폰지 사기 가능성을 경고했다. AI처럼 일반인이 검증하기 어려운 사업 내용을 내세운 고수익 제안은 유사수신일 가능성이 높다고 밝혔다. 2026년 1월 불법 리딩방 소비자경보에서는 AI 딥페이크로 실존 전문가를 사칭하는 수법도 언급했다. [R22][R39]

### 3-3. 대학과 AI 탐지기
- 2025년 가을 연세대(600명 규모 비대면 강의), 고려대, 서울대에서 생성형 AI 부정행위가 잇따라 보도됐다. 연세대 사례는 AI 탐지기가 아니라 시험 중 녹화한 화면·손·얼굴 영상을 검토해 적발했다. [R40]
- 연합뉴스 팩트체크(2025년 11월)는 탐지기가 학업 부정의 증거로 쓰기에는 정확하지도 신뢰할 만하지도 않다는 연구들을 정리했다. 7개 탐지기의 AI 글 평균 정확도는 39.5%였고 회피 기법을 쓰면 22.2%로 떨어졌다. 사람 글의 15%는 AI로 오판됐다. 한국어 텍스트에서는 AUROC가 0.5 전후이거나 그보다 낮았다. [R8]
- 교육부와 대교협은 「대학 인공지능(AI) 활용 윤리 지침(가이드라인)」 시안을 2026년 2월 발표하고 의견을 모았다. 대교협 조사에서는 2026년 초 140개 대학 중 56곳이 생성형 AI 가이드라인을 갖추고 있었고 56곳이 검토 중이었다. 공개된 보도자료와 기사에서 탐지기 결과를 어떻게 다룰지에 관한 구체적인 규정은 확인하지 못했다. [R41][R42]

---

## 4. AI 팁 감별 체크리스트

새로운 "꿀팁"을 보면 아래 질문을 차례로 던진다. "아니오"가 많을수록 의심한다.

| # | 질문 | 왜 중요한가 |
|---|---|---|
| 1 | **어떤 모델, 어떤 버전, 언제 시험했는지 밝혔나?** | 프롬프트 효과는 모델마다 다르고, 같은 회사 모델도 세대가 바뀌면 권장 방식이 달라진다(예: 강한 표현이 오히려 과잉 반응을 일으킴). [R1][R3] |
| 2 | **팁을 쓰기 전과 후를 같은 과제로 비교해 보여 주나?** | 비교 대상 없이 "결과가 좋다"고만 하면 팁 덕분인지 원래 그런 것인지 알 수 없다. [R1][R4] |
| 3 | **한 번이 아니라 여러 번 돌린 결과인가?** | 같은 질문도 실행할 때마다 답이 달라진다. 한 번의 성공 스크린샷은 운일 수 있다. 와튼 연구진은 문항마다 25~100회씩 반복했다. [R1][R2] |
| 4 | **5분 안에 내가 직접 시험해 볼 수 있나?** | 직접 확인할 수 없으면 믿을지 말지가 판매자의 말에 달린다. |
| 5 | **누군가 무언가를 팔고 있나?** (강의, 전자책, 프롬프트 팩, 단톡방, 제휴 링크) | 소비자원과 FTC 사례의 공통점은 "쉬운 고수익" 광고에서 고액 결제로 이어지는 구조다. 판매자가 효과를 입증할 책임이 있다. [R20][R23][R37] |
| 6 | **왜 효과가 있는지 설명하나?** | "명확한 지시, 필요한 맥락, 출력 형식 지정"처럼 원리를 설명할 수 있는 조언은 다른 상황에도 옮겨 쓸 수 있다. "이 주문을 외우세요"는 그렇지 않다. [R3] |
| 7 | **수익이나 성과를 숫자로 장담하나?** ("월 1억", "98% 정확") | 근거 없는 수치 광고는 국내외 당국의 단골 제재 대상이다. [R9][R22][R23][R35] |
| 8 | **남이 만든 프롬프트, 스킬, GPT를 설치하라고 하나?** | 그렇다면 내용을 직접 읽어 보고, 외부 링크나 파일 접근, 데이터 전송 지시가 있는지 확인한다. 출처를 신뢰할 수 없으면 쓰지 않는다. [R16][R17] |
| 9 | **틀렸을 때 피해가 큰 일인가?** (시험, 징계, 법률, 의료, 금융) | AI 탐지기 결과나 휴머나이저 결과처럼 오류율이 큰 도구에 중요한 결정을 맡기지 않는다. [R5][R6][R12] |

---

## 5. 직접 확인하는 실험법 ("팁 있음 vs 팁 없음" 5회 비교)

공식 문서들도 같은 원리를 권한다. Anthropic은 프롬프트를 다듬기 전에 ① 명확한 성공 기준 ② 그 기준으로 실험할 방법 ③ 첫 초안부터 갖추라고 하고, 실제 과제를 닮은 테스트 케이스를 많이 만들어 반복해서 돌리라고 안내한다. OpenAI는 "잘 되는 것 같다"는 느낌에 기댄 평가를 피해야 할 방식으로 꼽고, 목표를 정하고 데이터셋을 모아 지표를 세운 뒤 변경할 때마다 비교하라고 권한다. 와튼 연구는 한 번만 시험하면 문항별 불안정성이 가려진다는 것을 보여 준다. [R31][R32][R33][R2]

아래는 일반 사용자용으로 줄인 방법이다.

1. **과제 하나를 고른다.** 실제로 자주 하는 일이 좋다(예: 회의록 요약, 이메일 초안, 엑셀 수식 설명).
2. **성공 기준을 미리 적어 둔다.** 결과를 보기 전에 정해야 한다. 예: "핵심 결정 3개가 빠짐없이 들어감", "사실 오류 0개", "300자 이내".
3. **두 가지 버전을 준비한다.**
   - A: 평소 쓰던 프롬프트
   - B: 같은 프롬프트에 팁만 추가한 것. 한 번에 한 가지만 바꾼다.
4. **각 버전을 새 대화에서 3~5번씩 실행한다.** 메모리나 이전 대화가 결과에 섞이지 않도록 임시 채팅을 쓰거나 메모리를 끈 상태에서 하는 것이 좋다. [R14]
5. **결과를 블라인드로 채점한다.** 결과를 복사해 섞어 두거나 다른 사람에게 어느 쪽인지 알리지 않고 채점을 부탁한다. 2번의 기준마다 통과/실패로 표시한다.
6. **비교한다.**
   - B가 A보다 거의 매번 낫다면 쓸 만한 팁이다.
   - 비슷하거나 들쭉날쭉하다면 효과가 없거나 운에 따른 차이다.
   - B가 더 나쁘다면 버린다(관계없는 맥락은 성능을 떨어뜨릴 수 있다). [R2]
7. **조건을 기록한다.** 날짜, 모델 이름, 설정을 적어 둔다. 모델이 업데이트되면 다시 확인한다.

> 주의: 3~5회 비교는 통계적 증명이 아니라 생활 속 점검이다. 차이가 크고 일관될 때만 의미를 두고, 중요한 업무라면 더 많은 사례로 확인한다. OpenAI와 Anthropic 문서는 실무에서 수십~수천 건 규모의 테스트 세트를 예로 든다. [R31][R32]

---

## 6. 참고문헌

모든 URL은 2026-11-29 기준으로 열어 확인했다.

**프롬프트 효과 연구와 공식 문서**
- [R1] Meincke, Mollick, Mollick, Shapiro. *Prompting Science Report 3: I'll pay you or I'll kill you — but will you care?* Wharton Generative AI Labs, 2025-08-01. https://gail.wharton.upenn.edu/research-and-insights/techreport-threaten-or-tip/
- [R2] Meincke 외. *Prompting Science Report 1: Prompt Engineering is Complicated and Contingent.* Wharton, 2025-03. https://gail.wharton.upenn.edu/research-and-insights/tech-report-prompt-engineering-is-complicated-and-contingent/
- [R3] Anthropic. *Prompting best practices* (Claude 문서). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- [R4] Zheng, Pei, Logeswaran, Lee, Jurgens. *When "A Helpful Assistant" Is Not Really Helpful: Personas in System Prompts Do Not Improve Performances of Large Language Models.* Findings of EMNLP 2024. https://arxiv.org/abs/2311.10054

**AI 탐지기와 휴머나이저**
- [R5] OpenAI. *New AI classifier for indicating AI-written text* (2023-07-20 서비스 종료 공지 포함). https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/
- [R6] Stanford HAI. *AI-Detectors Biased Against Non-Native English Writers*, 2023-05-15. https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers / 원논문: Liang 외, *GPT detectors are biased against non-native English writers*, arXiv:2304.02819 (Patterns 게재). https://arxiv.org/abs/2304.02819
- [R7] Shen 외. *"Do Anything Now": Characterizing and Evaluating In-The-Wild Jailbreak Prompts on Large Language Models.* arXiv:2308.03825. https://arxiv.org/abs/2308.03825
- [R8] 연합뉴스 팩트체크(구정모). 「'AI 부정사용' 적발할 수 있을까…AI 탐지기 성능은」, 2025-11-17 (다음 뉴스). https://v.daum.net/v/xFQqKJ8BXV
- [R9] U.S. FTC. *FTC Order Requires Workado to Back Up Artificial Intelligence Detection Claims*, 2025-04-28. https://www.ftc.gov/news-events/news/press-releases/2025/04/ftc-order-requires-workado-back-artificial-intelligence-detection-claims
- [R10] Vanderbilt University. *Guidance on AI Detection and Why We're Disabling Turnitin's AI Detector*, 2023-08-16. https://www.vanderbilt.edu/brightspace/2023/08/16/guidance-on-ai-detection-and-why-were-disabling-turnitins-ai-detector/
- [R11] Masrour, Emi, Spero. *DAMAGE: Detecting Adversarially Modified AI Generated Text.* arXiv:2501.03437. https://arxiv.org/abs/2501.03437 (저자들이 AI 탐지 업체 관계자라는 점을 감안해 읽을 것)
- [R12] Wang, Zhu, Chen. *Humanized but Still True? Auditing Facts and Detection in AI-Text Humanizers.* arXiv:2611.00359, 2026-10-30 (프리프린트, 동료평가 전). https://arxiv.org/abs/2611.00359

**메모리와 데이터 사용**
- [R13] Simon Willison. *Training is not the same as chatting: ChatGPT and other LLMs don't remember everything you say*, 2024-05-29. https://simonwillison.net/2024/May/29/training-not-chatting/
- [R14] OpenAI Help Center. *Memory FAQ.* https://help.openai.com/en/articles/8590148-memory-faq
- [R15] OpenAI Help Center. *How your data is used to improve model performance.* https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance

**보안 (프롬프트 인젝션, 탈옥)**
- [R16] OWASP GenAI Security Project. *LLM01:2025 Prompt Injection.* https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- [R17] Anthropic (Claude Help Center). *Using Skills in Claude.* https://support.claude.com/en/articles/12512180-using-skills-in-claude
- [R18] TechCrunch. *OpenAI says AI browsers may always be vulnerable to prompt injection attacks*, 2025-12-22. https://techcrunch.com/2025/12/22/openai-says-ai-browsers-may-always-be-vulnerable-to-prompt-injection-attacks/
- [R19] Anthropic. *Many-shot jailbreaking*, 2024-04-02. https://www.anthropic.com/research/many-shot-jailbreaking

**부업·수익화 사기와 소비자 보호**
- [R20] 한국소비자원 소비자시대 웹진 2026년 4월호. 「고수익 부업 강의의 유혹, 그 뒤에 숨겨진 함정」. https://www.kca.go.kr/webzine/board/view?menuId=MENU00307&linkId=1002&div=kca_2604
- [R21] 뉴시스. 「고액 지불 후 저품질·환급 거부·연락두절」(한국소비자원 부업 강의 피해 분석), 2026-02-18. https://mobile.newsis.com/view/NISX20260213_0003515702 / 위키트리 후속 보도, 2026-10-08. https://www.wikitree.co.kr/articles/1164917
- [R22] 토큰포스트. 금감원 소비자경보(2025-03-07 발령, AI 차익거래 표방 가상자산 업체 유사수신 경고) 보도, 2025-03-10. https://www.tokenpost.kr/news/cryptocurrency/227156
- [R23] U.S. FTC. *FTC Announces Crackdown on Deceptive AI Claims and Schemes* (Operation AI Comply), 2024-09-25. https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes

**에이전트·자동화 과장**
- [R24] Xu 외. *TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks.* arXiv:2412.14161. https://arxiv.org/abs/2412.14161
- [R25] Reuters (The Star 게재). *Over 40% of agentic AI projects will be scrapped by 2027, Gartner says*, 2025-06-25. https://www.thestar.com.my/tech/tech-news/2025/06/25/over-40-of-agentic-ai-projects-will-be-scrapped-by-2027-gartner-says

**길이와 편향**
- [R26] Levy, Jacoby, Goldberg. *Same Task, More Tokens: the Impact of Input Length on the Reasoning Performance of Large Language Models.* ACL 2024. https://aclanthology.org/2024.acl-long.818 (약 3,000토큰 수치는 arXiv 초록 기준: https://arxiv.org/abs/2402.14848)
- [R27] Hong, Troynikov, Huber (Chroma). *Context Rot: How Increasing Input Tokens Impacts LLM Performance*, 2025-07-14. https://www.trychroma.com/research/context-rot
- [R28] Motoki, Pinho Neto, Rodrigues. *More human than human: Measuring ChatGPT political bias.* Public Choice 198 (2024). https://ueaeprints.uea.ac.uk/id/eprint/92722
- [R29] OpenAI. *Defining and evaluating political bias in LLMs*, 2025-10-09. https://openai.com/index/defining-and-evaluating-political-bias-in-llms/

**평가(직접 확인) 방법**
- [R31] OpenAI. *Evaluation best practices.* https://developers.openai.com/api/docs/guides/evaluation-best-practices
- [R32] Anthropic. *Define success criteria and build evaluations.* https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
- [R33] Anthropic. *Prompt engineering overview* ("Before prompt engineering"). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview

**한국 사례와 정책**
- [R34] 크몽 판매 페이지(바이럴 주장 예시). 「챗GPT 부업 실전 가이드 - 월급 외 수입 만들기」. https://kmong.com/gig/770348
- [R35] 아시아경제. 「멘토 자처하며 "월 5000만원 매출도 가능"」, 2025-12-20. https://view.asiae.co.kr/article/2025121617023435178
- [R36] 아시아경제(영문). *Korea Consumer Agency Analyzes 37 Cases of Damages* (생성형 AI 유사 사이트), 2025-12-15. https://www.asiae.co.kr/en/article/2025121510535383868
- [R37] 법률신문. 「공정위, '인공지능(AI) 관련 표시·광고 가이드라인'(안) 공개 및 의견청취 실시」, 2026-10. https://www.lawtimes.co.kr/news/articleViewAmp.html?idxno=229251
- [R38] 대한민국 정책브리핑. 「AI 등 활용 허위·과장 광고 대응방안 발표」, 2025-12-10. https://www.korea.kr/news/policyNewsView.do?newsId=156734331
- [R39] SBS Biz. 「"오천피에 불법 리딩방 기승"…금감원, 소비자경보 발령」(AI 딥페이크 사칭 언급), 2026-01-26. https://biz.sbs.co.kr/amp/article/20000287460
- [R40] 뉴시스. 「연세대 시험과정서 생성형AI 사용 부정행위 논란」, 2025-11-10. https://www.newsis.com/view/NISX20251110_0003396288
- [R41] 교육부·한국대학교육협의회 보도자료. 「대학의 윤리적이고 책임있는 인공지능(AI) 활용 방안 모색을 위한 간담회 개최」, 2026-02-26. https://www.kcue.or.kr/_upload/news/2026/02/27/application_98622bfb32070167ba2133387f8b8f1d.pdf
- [R42] 머니투데이. 「"AI로 과제 뚝딱"…골머리 앓는 대학들, 'AI 가이드라인' 속속 도입」, 2026-02-26. https://www.mt.co.kr/policy/2026/02/26/2026022610083850284

---

### 편집자 메모 (검증 한계)
- **R22·R39(금감원)**: 언론 보도로 확인했다. 금감원 원문 보도자료(fss.or.kr)는 직접 열지 않았다.
- **R12(휴머나이저 사실 보존)**: 2026년 10월 프리프린트라 동료평가를 거치지 않았다. "초기 연구"라고 표시하는 것을 권한다.
- **R8 안의 수치(39.5%, 한국어 AUROC 등)**: 연합뉴스가 2차로 인용한 수치다. 원논문(International Journal of Educational Technology in Higher Education 2024, 중앙대 2024 연구)은 직접 열지 않았다.
- **Liang 외 연구**: 61.22% 수치는 Stanford HAI 기사에서 확인했다. Cell Patterns 원문 페이지는 접근이 차단돼(403) 열지 못했다.
- 국내 대학의 AI 탐지기 오판 징계 사례 가운데 공식적으로 확인된 사례는 찾지 못했다. 커뮤니티 게시물은 근거로 쓰지 않았다.
- 한국 유튜브, 스레드의 "댓글 달면 프롬프트 드려요" 같은 유형은 이를 직접 다룬 기사를 찾지 못해 본문에서 뺐다.
