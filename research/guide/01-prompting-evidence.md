# 프롬프트 기법, 무엇이 실제로 통하나: 근거 정리 (2026-11 기준)

> 작성일: 2026-11-29 · 범위: ChatGPT, Claude, Gemini 같은 채팅 비서를 쓰는 일반 사용자 · 1차 출처는 Anthropic, OpenAI, Google 공식 가이드이고, 2차 출처는 논문(동료 심사를 거쳤거나 널리 인용된 것)과 Wharton Generative AI Labs의 "Prompting Science Report" 시리즈입니다.
> 아래 URL은 모두 이번 조사에서 직접 열어 확인했습니다. 공식 가이드 페이지는 수시로 바뀌므로 게시 직전에 다시 확인해야 합니다.

---

## 1. 핵심 결론 (입문 가이드에 자신 있게 써도 되는 것)

1. **"무엇을, 왜, 누구를 위해" 하는지 알려 주세요.** 세 회사 공식 가이드가 모두 맥락과 목적을 구체적으로 주라고 첫 번째로 권합니다. Anthropic은 AI를 "똑똑하지만 우리 사정을 모르는 신입 직원"에 비유하고, 지시와 함께 이유를 설명하면 결과가 좋아진다고 씁니다.
2. **답이 어떤 모양이어야 하는지 정해 주세요.** 길이, 표인지 목록인지, 어조, 읽을 사람을 적으면 됩니다. "짧게"처럼 모호한 말보다 "3~5문장"처럼 구체적인 기준이 낫고(OpenAI), "하지 마라"보다 "이렇게 해라"가 낫습니다(OpenAI, Anthropic).
3. **근거 자료는 직접 붙여 넣으세요.** 문서, 표, 기존 글을 주고 "이 자료를 바탕으로"라고 하면 AI가 일반 상식에 기대어 지어내는 대신 그 자료로 답합니다(Google, OpenAI). 긴 자료는 앞에, 질문은 맨 뒤에 두는 편이 좋습니다(Anthropic, Google).
4. **원하는 결과물의 예시를 보여 주면 형식과 톤을 맞추는 효과가 큽니다.** 다만 최신 추론형 모델에서는 예시 없이 먼저 해 보고, 결과가 어긋날 때 예시를 넣으라고 OpenAI가 권합니다. DeepSeek-R1 논문은 예시를 넣으면 오히려 성능이 떨어진다고 보고했습니다.
5. **큰 일은 나눠서 시키고, 대화로 다듬으세요.** 첫 답은 초안으로 보고 피드백을 주면 됩니다. 단, 대화가 길어지고 꼬이면 AI가 앞선 잘못된 가정에서 헤어나지 못하는 현상이 연구로 확인됐습니다(평균 39% 성능 하락). 그럴 때는 요구사항을 한 번에 정리해 **새 대화로 다시 시작**하세요.
6. **"당신은 세계 최고의 전문가입니다" 같은 역할 문구로는 정답률이 올라가지 않습니다.** 여러 독립 연구에서 정확도 개선이 확인되지 않았습니다. 역할은 어조나 관점을 정하는 데만 쓰세요.
7. **팁을 주겠다, 협박한다, "제 커리어가 걸렸어요" 같은 감정 호소, 대문자로 강조하기는 믿을 만한 효과가 없습니다.** 최신 모델에서는 지시를 과하게 지키게 만드는 등 역효과가 날 수 있습니다.
8. **2023년식 요령을 그대로 믿지 마세요.** "단계별로 생각해(Let's think step by step)"는 2022~2023년 모델에서 큰 효과가 있었지만, 생각하는 과정이 내장된 요즘 추론 모델에서는 이득이 거의 없고 시간과 비용만 늘어난다고 보고되었습니다. OpenAI는 이런 문구가 성능을 떨어뜨릴 수도 있다고 적고 있습니다.

---

## 2. 기법별 근거표

판정 기준: **효과 있음** = 공식 가이드들이 일관되게 권하고 반대 근거가 없음 / **조건부** = 모델 종류나 과제에 따라 다름 / **약함·불확실** = 근거가 엇갈리거나 효과가 작음 / **효과 없음·역효과** = 통제된 실험에서 이득이 없었거나 해가 됨.

| 기법 | 판정 | 근거 요약 | 출처 (URL, 발행처, 날짜) |
|---|---|---|---|
| 목적·맥락 제공 (왜, 누구를 위해) | **효과 있음** | Anthropic은 지시의 이유를 설명하면 모델이 목표를 이해해 더 맞춤한 답을 낸다고 하고, 맥락을 모르는 동료에게 프롬프트를 보여 주는 "동료 테스트"를 권합니다. OpenAI ChatGPT 도움말도 추측할 필요가 없게 맥락을 충분히 주라고 하고, Claude 도움말은 아무것도 모르는 사람에게 설명하듯 쓰라고 합니다. | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (Anthropic, 2026-11 확인) · https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt (OpenAI Help Center, 2026-11 확인, 정확한 날짜 표시 없음) · https://support.claude.com/en/articles/7996857-my-prompt-isn-t-giving-me-a-helpful-answer (Anthropic Support, 2026-03-16) |
| 구체적이고 명시적인 지시 | **효과 있음** | Anthropic은 요구 이상의 결과가 필요하면 추측에 맡기지 말고 명시하라고 합니다. OpenAI는 "fairly short" 대신 "3 to 5 sentences"처럼 쓰라고 하고, Google도 제약 조건과 응답 형식을 밝히라고 합니다. | Anthropic 위 페이지 · https://help.openai.com/en/articles/6654000 (OpenAI Help Center, 날짜 표시 없음) · https://aistudio.google.com/docs/prompting-strategies (Google AI Studio 문서, 2026-11 확인, 날짜 표시 없음) |
| 출력 형식 지정 | **효과 있음** | 세 회사 모두 길이, 표나 목록, 톤 지정을 권합니다. Anthropic은 "하지 마라" 대신 원하는 형식을 긍정문으로 말하라고 합니다. Wharton 보고서 1에서도 형식 지시를 빼면 GPT-4o 성능이 떨어졌지만, 그 효과는 모델과 맥락에 따라 다를 수 있다고 덧붙였습니다. | Anthropic 위 페이지 · Google 위 페이지 · https://gail.wharton.upenn.edu/research-and-insights/tech-report-prompt-engineering-is-complicated-and-contingent/ (Wharton GAIL, 2025-03-04) |
| 근거 자료 직접 제공 | **효과 있음** | Google은 참고 문서를 주면 일반 지식 대신 그 정보로 답한다고 하고, OpenAI는 이를 응답을 "grounding"하는 방법으로 소개합니다. Anthropic은 긴 문서를 프롬프트 위쪽에, 질문을 아래에 두면 성능이 좋아진다고 하고, Google도 긴 맥락을 먼저 두고 질문은 끝에 두라고 합니다. | Google 위 페이지 · https://developers.openai.com/api/docs/guides/prompt-engineering (OpenAI, 2026-11 확인) · Anthropic 위 페이지 |
| 예시 제공 (few-shot) | **조건부** (일반 모델이나 형식·톤을 맞출 때는 효과 있음, 추론 모델에서는 우선순위가 낮음) | Anthropic은 예시를 형식, 톤, 구조를 맞추는 "가장 신뢰할 만한 방법 중 하나"로 꼽고 3~5개를 권합니다. Google은 "항상 넣으라"고 하면서도 너무 많으면 모델이 예시에 과적합한다고 경고합니다. 반면 OpenAI는 추론 모델이 대개 예시 없이도 잘한다며 예시 없이 먼저 시도하라고 하고, DeepSeek-R1 논문은 예시를 넣으면 성능이 일관되게 떨어진다고 보고했습니다. 출발점이 된 연구는 GPT-3 논문(2020)입니다. | Anthropic 위 페이지 · Google 위 페이지 · https://developers.openai.com/api/docs/guides/reasoning-best-practices (OpenAI, 2026-11 확인) · https://arxiv.org/html/2501.12948v1 (DeepSeek-AI, 2025-01, Nature 645권 게재) · https://arxiv.org/abs/2005.14165 (Brown 외, 2020) |
| 작업을 단계로 나누기 (여러 번에 나눠 요청) | **효과 있음** | Claude 도움말과 Google 모두 복잡한 요청을 하위 단계로 나누고, 앞 단계 출력을 다음 단계 입력으로 이어 가라고 권합니다. 단, 이것은 **일을 나눠서 맡기는 것**을 뜻하며, 모델에게 생각하는 순서를 일일이 적어 주는 것과는 다릅니다(아래 "단계별로 생각해" 항목 참고). | https://support.claude.com/en/articles/7996857-my-prompt-isn-t-giving-me-a-helpful-answer (Anthropic, 2026-03-16) · Google 위 페이지 |
| 대화로 반복해 다듬기 | **효과 있음, 다만 주의점 있음** | OpenAI는 첫 프롬프트로 결과를 본 뒤 고쳐 나가라고 하고, Claude 도움말은 후속 지시와 재작성 요청을 권합니다. 그러나 Laban 외(ICLR 2026)는 20만 건 넘는 시뮬레이션 대화에서, 요구사항을 여러 턴에 걸쳐 나눠 주면 한 번에 줄 때보다 평균 39% 성능이 떨어진다고 보고했습니다. 모델이 초반에 잘못 가정하면 끝까지 회복하지 못한다는 것입니다. | OpenAI ChatGPT 도움말 위 페이지 · Claude 도움말 위 페이지 · https://arxiv.org/abs/2505.06120 (Laban 외, 2025-05, ICLR 2026 구두 발표: https://iclr.cc/virtual/2026/oral/10009147) |
| AI에게 먼저 질문하게 하기 | **조건부** (요청이 모호할 때 유용) | OpenAI는 추론 모델이 빈틈을 추측으로 메우기보다 확인 질문을 하는 경우가 많다고 설명합니다. 연구에서는 모호한 질문에서 확인 질문과 답변으로 응답이 좋아졌지만(Zhang & Choi), 모델이 스스로는 잘 묻지 않는다는 결과도 있습니다(Su & Cardie, 2026). 그러니 "먼저 필요한 걸 물어봐 줘"라고 **명시적으로 요청**하는 것이 합리적입니다. 다만 이 요청 문구 자체의 효과를 일반 사용자 환경에서 직접 측정한 통제 실험은 찾지 못했습니다. 26개 원칙 논문(2023)은 원칙 14(질문하게 하기)가 적용된 모든 질문에서 개선됐다고 하지만, 옛 모델 기준이고 방법론이 약합니다. | OpenAI 추론 가이드 위 페이지 · https://arxiv.org/abs/2311.09469 (Zhang & Choi, 2023-11, 프리프린트) · https://arxiv.org/abs/2605.25284 (Su & Cardie, 2026-05, 프리프린트) · https://arxiv.org/html/2312.16171v2 (Bsharat 외, 2023-12, 프리프린트) |
| 역할 부여 ("당신은 세계 최고의 전문가") | **사실 정확도에는 효과 없음 / 어조에는 조건부** | Zheng 외(EMNLP 2024 Findings)는 162개 역할로 2,410개 사실 질문을 시험했고, 역할을 주지 않은 경우보다 나아지지 않았습니다. Wharton 보고서 4(2025-12)는 GPT-4o, o3-mini, o4-mini, Gemini 2.0/2.5 Flash 등 6개 모델에서 전문가 역할이 정확도를 올리지 못했고(Gemini 2.0 Flash만 예외), "유아", "일반인" 같은 역할은 정확도를 떨어뜨렸으며, 분야가 맞지 않는 전문가 역할을 주자 Gemini 2.5 Flash가 25회 중 평균 10.56회 답변을 거부했다고 보고합니다. Vaugrante 외 재현 연구에서도 ExpertPrompting은 유의한 차이가 없었습니다. 반면 Anthropic은 역할 지정이 행동과 **어조**를 맞추는 데 도움이 된다고 권하고, Wharton도 역할이 톤과 관점 조정에는 쓸모 있을 수 있다고 인정합니다. | https://aclanthology.org/2024.findings-emnlp.888/ (Zheng 외, ACL Anthology, 2024) · https://arxiv.org/abs/2512.05858 (Basil 외, 2025-12-05) · https://gail.wharton.upenn.edu/research-and-insights/playing-pretend-expert-personas/ (Wharton GAIL, 2025-12-07) · https://knowledge.wharton.upenn.edu/article/why-you-shouldnt-ask-chatbots-to-act-like-an-expert/ (Knowledge at Wharton, 2026-04-28) · https://arxiv.org/abs/2409.20303 (Vaugrante 외, 2024-09) · Anthropic 위 페이지 |
| 팁 주기 ("$200 줄게") | **효과 없음** | Wharton 보고서 3은 Gemini 1.5/2.0 Flash, GPT-4o, GPT-4o-mini, o4-mini를 대상으로 1,000달러 팁과 1조 달러 팁을 GPQA Diamond와 MMLU-Pro에서 시험했고, 전체적으로 유의한 효과가 없었습니다. 개별 문제 단위로는 ±35%p 안팎까지 크게 흔들렸지만, 어느 문제에서 도움이 될지 미리 알 수 없었습니다. 이 요령의 출처 중 하나인 26개 원칙 논문(2023, LLaMA와 GPT-3.5/4)은 팁 원칙의 효과를 따로 검증한 수치를 본문에 제시하지 않습니다. | https://arxiv.org/abs/2508.00614 (Meincke 외, 2025-08-01) · https://gail.wharton.upenn.edu/research-and-insights/techreport-threaten-or-tip/ (Wharton GAIL, 2025-08-01) · https://arxiv.org/html/2312.16171v2 (Bsharat 외, 2023-12) |
| 협박 ("못하면 벌 준다", "강아지를 걷어찬다") | **효과 없음 (일부는 역효과)** | 같은 Wharton 보고서 3에서 위협 문구(때리겠다, 인사팀에 신고하겠다, 강아지를 걷어차겠다 등)도 전체 정확도를 의미 있게 올리지 못했습니다. 이 시험은 구글 공동창업자 세르게이 브린의 "협박하면 더 잘한다"는 팟캐스트 발언을 검증한 것입니다. "이메일로 종료 위협" 조건은 모델이 문제 대신 이메일 내용에 반응하면서 Gemini 성능을 떨어뜨렸습니다. | 위 Wharton 보고서 3 두 링크 |
| 감정 호소 ("제 커리어에 정말 중요해요", EmotionPrompt) | **약함·불확실 → 최신 모델에서는 사실상 효과 없음** | 원 논문(Li 외, 2023)은 Flan-T5, Llama 2, ChatGPT, GPT-4 등에서 BIG-Bench 기준 상대 115% 향상을 보고했습니다. 그러나 Vaugrante 외(2024)는 GPT-4o, Claude 3 Opus, Gemini 1.5 Pro 등 6개 모델로 EmotionPrompting을 재현했을 때 거의 모든 기법에서 통계적으로 유의한 차이가 없었다고 보고하고, 원 연구가 평균이 아니라 가장 잘 나온 문구의 결과를 보고한 점을 문제로 지적합니다. Wharton 보고서 3에서도 "커리어에 중요"와 "엄마가 암 투병 중" 같은 호소는 전반적 효과가 없었습니다(Gemini 2.0 Flash의 MMLU-Pro +10%p 정도는 모델 특유의 현상으로 해석). | https://arxiv.org/abs/2307.11760 (Li 외, 2023-07) · https://arxiv.org/abs/2409.20303 (Vaugrante 외, 2024-09) · Wharton 보고서 3 위 링크 |
| 대문자, "CRITICAL", "반드시(MUST)" 같은 과격한 강조 | **효과 없음·역효과 가능 (최신 모델)** | Anthropic은 Claude Opus 4.5와 4.6이 시스템 프롬프트에 더 민감하게 반응하기 때문에, 예전에 쓰던 "CRITICAL: You MUST use this tool…" 같은 과격한 문구가 과잉 반응을 부를 수 있으니 "Use this tool when…"처럼 평범하게 바꾸라고 권합니다. Google도 Gemini 3에는 "불필요하거나 지나치게 설득적인 표현을 피하라"고 합니다. 일반 채팅 사용자를 대상으로 대문자 강조만 따로 떼어 측정한 독립 실험은 찾지 못했습니다. | Anthropic 위 페이지 · Google 위 페이지 |
| 매우 긴 만능 템플릿·"메가 프롬프트" | **약함·불확실 (역효과 가능성 있음)** | 만능 템플릿 자체를 통제 실험한 연구는 찾지 못했습니다. 간접 근거는 이렇습니다. ① Levy 외(ACL 2024 우수논문상): 같은 과제라도 입력이 길어지면 최대 컨텍스트 한참 아래에서부터 추론 성능이 떨어지고, 입력 속 지시를 따르지 않는 실패가 늘어납니다. ② OpenAI는 추론 모델에 "짧고 명확한 지시"를 권하고, Google도 Gemini 3에 간결하고 직접적인 프롬프트를 권합니다. ③ Anthropic은 크고 복잡한 시스템 프롬프트가 불필요하게 생각을 많이 하게 만들 수 있다고 적습니다. 결론적으로, **과제에 맞는 정보를 충분히 주는 것은 좋지만 상관없는 지시를 잔뜩 붙인 범용 템플릿은 득이 불분명**합니다. | https://aclanthology.org/2024.acl-long.818 (Levy 외, ACL 2024) · OpenAI 추론 가이드 위 페이지 · Google 위 페이지 · Anthropic 위 페이지 |
| "단계별로 생각해" (일반 모델) | **조건부·효과 감소 중** | 2022년에는 큰 효과가 있었습니다(Kojima 외: text-davinci-002 기준 MultiArith 17.7%→78.7%, GSM8K 10.4%→40.7%). 그러나 Wharton 보고서 2(2025-06)는 최근 비추론 모델에서는 평균적으로 조금 나아질 뿐이고, 답이 들쭉날쭉해져 원래 맞히던 문제를 틀리기도 하며, 많은 모델이 시키지 않아도 이미 단계적으로 생각한다고 보고합니다. Liu 외(ICML 2025)는 사람이 오래 생각하면 오히려 못하는 유형의 과제에서 추론이 최대 36.3%p까지 정확도를 떨어뜨린다는 것을 보였습니다. | https://arxiv.org/abs/2205.11916 (Kojima 외, NeurIPS 2022) · https://arxiv.org/abs/2506.07142 (Meincke 외, 2025-06-08) · https://proceedings.mlr.press/v267/liu25t.html (Liu 외, ICML 2025) |
| "단계별로 생각해" (추론 모델: o 시리즈, GPT-5 계열의 thinking, Claude adaptive thinking, Gemini 2.5/3 등) | **효과 없음·역효과 가능** | OpenAI 공식 가이드는 추론 모델이 내부에서 이미 추론하므로 "think step by step"이나 "explain your reasoning"이 불필요하고 때로 성능을 해친다고 씁니다. Wharton 보고서 2는 추론 모델에서 정확도 이득이 "미미하거나 없고" 시간과 토큰은 크게 늘어난다고 보고합니다. Google은 Gemini 2.5/3이 자동으로 생각하므로 보통 추론 과정을 쓰게 할 필요가 없고, 정말 어려운 문제라면 "Think very hard before answering" 정도의 짧은 요청이 도움될 수 있다고 합니다. Anthropic도 사람이 손으로 짠 단계별 계획보다 "충분히 생각해(think thoroughly)" 같은 일반적인 지시가 더 나은 경우가 많다고 하고, 수동 CoT는 thinking이 꺼져 있을 때 쓰는 대안으로 소개합니다. | OpenAI 추론 가이드 위 페이지 · https://arxiv.org/abs/2506.07142 · Google 위 페이지 · Anthropic 위 페이지 |
| 공손함 ("부탁해요", "고마워") | **약함·불확실 (정확도에는 거의 무관)** | Yin 외(SICon 2024, 영어·중국어·일본어)는 무례한 프롬프트가 대체로 성능을 떨어뜨리지만 지나친 공손함도 이득을 보장하지 않고, 적정 수준은 언어마다 다르다고 보고했습니다. Wharton 보고서 1(GPT-4o, GPT-4o-mini)은 "please"와 "I order"의 차이가 문제마다 최대 60%p까지 양쪽으로 흔들렸지만 전체로는 상쇄됐다고 합니다. Dobariya & Kumar(2025, 동료 심사 전, ChatGPT-4o, 50문항)는 반대로 아주 무례한 쪽이 84.8%, 아주 공손한 쪽이 80.8%였다고 보고했지만, 모델 하나에 표본도 작습니다. 정리하면, **정확도를 높이려고 일부러 공손하거나 무례하게 쓸 이유는 없습니다.** | https://aclanthology.org/2024.sicon-1.2 (Yin 외, ACL Anthology, 2024-11) · Wharton 보고서 1 위 링크 (2025-03-04) · https://arxiv.org/abs/2510.04950 (Dobariya & Kumar, 2025-10-06, 프리프린트) |
| 스스로 검토하게 하기 ("마치기 전에 기준대로 확인해") | **조건부** | Anthropic은 끝내기 전에 기준에 맞는지 검증하라는 지시가 특히 코딩과 수학에서 오류를 잡는다고 하면서도, Claude Opus 5는 시키지 않아도 스스로 검증하므로 이런 지시가 오히려 과잉 검증을 부른다고 적습니다. 모델마다 다르다는 대표적인 사례입니다. | Anthropic 위 페이지 |

---

## 3. 가이드 예시 아이디어 (Before → After)

각 예시는 위 표에서 "효과 있음" 또는 "조건부"로 판정한 기법만 보여 줍니다. 역할 문구, 팁, 협박, 대문자 강조는 일부러 넣지 않았습니다.

### 예시 1. 목적·맥락 + 출력 형식
- **Before:** `이메일 써줘.`
- **After:**
  ```
  거래처 담당자(처음 연락하는 분)에게 보낼 이메일을 써 줘.
  목적: 다음 주 납품이 3일 늦어진다는 걸 알리고 양해를 구하는 것.
  지연 이유는 원자재 입고 지연이고, 새 납품일은 12월 10일이야.
  형식: 정중한 존댓말, 5~7문장, 제목 한 줄 포함.
  ```
  설명 포인트: 받는 사람, 목적, 사실 정보, 길이와 톤을 적었습니다. "잘 써 줘"나 "전문가처럼" 같은 말은 필요 없습니다.

### 예시 2. 근거 자료 붙여 넣기 (지어내기 줄이기)
- **Before:** `우리 회사 연차 규정 요약해줘.`
  (AI는 이 회사 규정을 모르므로 일반적인 내용을 지어낼 수 있습니다.)
- **After:**
  ```
  아래는 우리 회사 취업규칙 중 연차 관련 조항이야.

  """
  (규정 원문 붙여 넣기)
  """

  이 내용만 근거로, 신입사원이 알아야 할 핵심을 5개 항목으로 정리해 줘.
  원문에 없는 내용은 추측하지 말고 "규정에 없음"이라고 표시해 줘.
  ```
  설명 포인트: 자료를 먼저, 질문을 뒤에 둡니다. 구분 기호(""")로 자료와 지시를 나눕니다. 자료에 없으면 없다고 말하도록 허용합니다.

### 예시 3. 예시 보여 주기 (톤·형식 맞추기)
- **Before:** `우리 카페 신메뉴 인스타 문구 3개 써줘.`
- **After:**
  ```
  우리 카페 신메뉴 인스타 문구 3개를 써 줘. 신메뉴는 "유자 크림 라떼"야.
  아래는 예전에 반응이 좋았던 문구야. 이런 길이와 말투로 맞춰 줘.

  예시 1: 비 오는 날엔 역시 따뜻한 게 최고죠 ☔ 시나몬 라떼 다시 돌아왔어요.
  예시 2: 오늘 오후 3시, 갓 구운 스콘이 나와요. 늦으면 없어요 🙂
  ```
  설명 포인트: 말로 톤을 설명하기 어려울 때는 예시 두세 개가 가장 확실합니다. 예시를 너무 많이 주면 그대로 베끼는 경향이 생깁니다(Google).

### 예시 4. 큰 일은 나눠서
- **Before:** `우리 동네 소상공인 대상 AI 활용 강의 기획안이랑 슬라이드 내용이랑 홍보문구까지 다 만들어줘.`
- **After (여러 번에 나눠 요청):**
  1. `60분짜리 소상공인 대상 AI 활용 입문 강의를 기획하려고 해. 수강생은 50~60대 자영업자이고 컴퓨터는 기본만 다뤄. 먼저 목차만 5개 이내로 제안해 줘.`
  2. (목차를 확인하고 고친 뒤) `좋아, 2번 "가게 메뉴 설명 쓰기" 파트를 10분 분량 강의 대본으로 써 줘.`
  3. `이제 이 강의 홍보 문자(80자 이내) 3개를 써 줘.`

  설명 포인트: 단계마다 결과를 확인하고 방향을 고칠 수 있습니다.

### 예시 5. 먼저 질문하게 하기 (요청이 모호할 때)
- **Before:** `여행 계획 짜줘.`
- **After:**
  ```
  12월에 가족 여행 계획을 짜고 싶어. 바로 계획을 쓰지 말고,
  좋은 계획을 짜는 데 꼭 필요한 정보를 먼저 질문해 줘. 질문은 5개 이내로.
  ```
  설명 포인트: AI는 모호한 요청을 받아도 스스로 되묻는 경우가 드물다는 연구가 있습니다. 질문하라고 직접 말해 주면 됩니다.

### 예시 6. 대화가 꼬였을 때: 정리해서 새로 시작
- **상황:** 수정 요청을 10번쯤 주고받았더니 AI가 예전 조건을 섞어서 답한다.
- **After (새 대화창에서):**
  ```
  보고서 요약문을 다시 부탁해. 지금까지 정해진 조건을 정리하면:
  1) 대상: 팀장님, 2) 길이: 300자 이내, 3) 숫자는 반드시 원문 그대로,
  4) 결론을 맨 앞에. 원문은 아래와 같아.
  """(원문)"""
  ```
  설명 포인트: 요구사항을 여러 턴에 흩어서 주면 성능이 크게 떨어질 수 있습니다(Laban 외). 조건을 한 번에 모아 주세요.

### 예시 7. 추론 모델에는 짧고 분명하게 ("단계별로 생각해" 빼기)
- **Before (2023년식):** `당신은 세계 최고의 수학자입니다. 이건 제 커리어에 정말 중요해요!!! 반드시 단계별로 생각하세요. 잘하면 팁 200달러 드릴게요.`
- **After:**
  ```
  아래 문제를 풀어 줘. 최종 답은 맨 마지막 줄에 "답: "으로 적어 줘.
  (문제)
  ```
  설명 포인트: 역할, 감정 호소, 팁 문구는 정확도를 높인다는 근거가 없습니다. 추론 모델(예: ChatGPT의 thinking 모드)은 이미 속으로 단계별로 생각합니다. 대신 원하는 답의 형식을 정해 주세요. 정말 어려운 문제라면 "충분히 생각하고 답해 줘" 한 줄이면 됩니다(Google, Anthropic).

### 예시 8. 역할은 "어조"용으로만
- **Before:** `당신은 20년 경력의 최고 세무사입니다. 종합소득세 알려주세요.`
- **After:**
  ```
  처음 종합소득세 신고를 하는 프리랜서 일러스트레이터를 위해 설명해 줘.
  어려운 용어는 쉬운 말로 풀고, 신고 순서를 번호 목록으로 정리해 줘.
  2026년 기준으로 바뀐 점이 있으면 확실하지 않다고 표시하고 국세청에서 확인하라고 알려 줘.
  ```
  설명 포인트: "최고 전문가" 문구 대신 **읽는 사람이 누구인지**와 **원하는 형식**을 알려 주세요. 확인이 필요한 정보는 확인하라고 하도록 시키세요.

---

## 4. 주의·논쟁 중인 점

1. **벤치마크와 일상 사용은 다릅니다.** Wharton 시리즈와 Zheng 외 연구는 대부분 **객관식 사실·추론 문제(GPQA, MMLU-Pro)**로 측정했습니다. 글쓰기, 기획, 상담처럼 정답이 없는 과제에서 역할, 공손함, 감정 호소가 품질(톤, 공감, 창의성)에 주는 영향은 충분히 연구되지 않았습니다. 그래서 가이드에서는 "정확도를 높이지는 않는다"까지만 쓰고, "아무 소용이 없다"고 단정하지 않는 편이 안전합니다.
2. **개별 질문 단위로는 크게 흔들립니다.** Wharton 보고서 1, 3, 4는 모두 평균 효과는 작지만 **문제 하나하나에서는 ±35~60%p까지 오르내린다**고 보고합니다. 즉 "이 문구를 넣었더니 좋아졌다"는 개인 경험담은 우연일 가능성이 큽니다. 인터넷의 "이 프롬프트 쓰세요" 팁이 믿기 어려운 핵심 이유입니다.
3. **같은 질문도 답이 매번 다릅니다.** Meincke는 어려운 문제를 25~30번 물으면 몇 번만 맞는다고 말했습니다(Knowledge at Wharton). 중요한 내용은 다시 묻거나 출처로 확인하라고 가이드에 함께 쓰는 것이 좋습니다.
4. **역할 프롬프트 논쟁.** Anthropic 공식 문서는 여전히 역할 지정을 권하고("한 문장만으로도 차이가 난다"), Wharton 보고서 4는 이와 대비되는 결과를 냈습니다. 둘은 측정 대상이 달라서(어조·행동 vs 객관식 정확도) 꼭 모순은 아닙니다. 그리고 보고서 4를 반박하는 프리프린트도 있습니다(Mullens & Shen, 2026-03, https://arxiv.org/abs/2603.20225). 기준선 오염, 시스템 프롬프트 위계, 형식 제약 같은 설계 문제를 지적하고, GPQA 최고난도 문항의 약 절반은 정답 키 자체가 틀렸다고 주장합니다. 동료 심사 전이고 초록만 확인했지만, "역할 프롬프트 논쟁은 아직 끝나지 않았다"는 점을 보여 줍니다. 그래도 Zheng 외(2024)와 Vaugrante 외(2024) 같은 독립 연구도 정확도 개선을 확인하지 못했으므로, "정확도를 높이려고 역할 문구를 쓸 근거는 약하다"는 결론은 유지됩니다.
5. **공손함 연구는 결과가 엇갈립니다.** 2024년 연구는 무례함이 해롭다고, 2025년 소규모 프리프린트는 무례함이 약간 낫다고 보고했습니다. 어느 쪽도 일반화하기 어렵습니다. 가이드에서는 "공손함은 정확도와 거의 무관하니 편한 대로 쓰라"가 가장 정직한 표현입니다.
6. **모델마다, 버전마다 다릅니다.** 예를 들어 Anthropic은 "스스로 검증하라"는 지시를 일반적으로 권하지만 Claude Opus 5에는 빼라고 하고, Gemini 2.0 Flash만 전문가 역할에서 이득을 봤습니다. 공식 가이드조차 모델별 예외 페이지를 따로 둡니다. 입문 가이드는 특정 문구보다 **원리(맥락, 형식, 자료, 나누기, 확인)**를 가르치는 편이 오래갑니다.
7. **"단계별로 생각해"를 일반 사용자에게 어떻게 설명할지.** 요즘 ChatGPT, Claude, Gemini 앱은 자동으로 추론 모드를 켜고 끄는 경우가 많아, 사용자가 지금 추론 모델을 쓰는지 모를 수 있습니다. "넣어서 크게 손해 볼 일은 드물지만(비추론 모델), 추론 모델에서는 이득이 없고 느려질 수 있다. 굳이 넣을 필요는 없다" 정도가 근거에 맞는 표현입니다. OpenAI는 추론 모델에서 "때로 성능을 해친다"고까지 씁니다.
8. **대화 반복과 새 대화 사이의 긴장.** "대화로 다듬으라"(OpenAI, Anthropic)와 "여러 턴에 흩어 주면 성능이 떨어진다"(Laban 외)는 함께 성립합니다. 피드백으로 다듬는 것은 좋지만, 핵심 요구사항은 가능하면 처음에 한 번에 주고, 꼬이면 정리해서 새로 시작하라고 안내하는 것이 좋습니다. ("새 대화로 시작하라"는 Laban 논문 초록에 명시된 권고가 아니라, 그 결과에서 끌어낸 실무적 추론입니다.)
9. **"질문하게 하기"의 근거 수준.** 모호한 요청에서 확인 질문이 도움 된다는 연구는 주로 연구용 시스템이나 질의응답 과제에서 나온 것입니다. 일반 사용자가 "먼저 질문해 줘"라고 쓰는 방식 자체를 측정한 통제 실험은 찾지 못했습니다. "조건부"로 표기하고 과장하지 않는 것이 좋습니다.
10. **공식 가이드 날짜 문제.** Anthropic, OpenAI, Google의 개발자 문서는 날짜 표시 없이 계속 갱신됩니다(본 조사 시점에 Claude Opus 5.5, Gemini 4, GPT 차기 모델명 등이 언급됨). 인용할 때는 "2026년 11월 확인"처럼 확인 날짜를 적으세요.
11. **개발자용 문서와 일반 사용자 사이의 차이.** 공식 가이드 상당수는 API 개발자용(시스템 프롬프트, XML 태그, effort 파라미터)입니다. 일반 채팅 사용자에게 바로 옮길 수 있는 원리(맥락, 형식, 예시, 자료, 구분 기호)만 추려 썼습니다.

---

## 5. 참고문헌

### 공식 가이드 (2026-11-29 접속 확인)
- Anthropic. "Prompting best practices" (Claude 최신 모델용). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (구 URL https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices 에서 리디렉트)
- Anthropic Support. "My prompt isn't giving me a helpful answer." 2026-03-16. https://support.claude.com/en/articles/7996857-my-prompt-isn-t-giving-me-a-helpful-answer
- OpenAI. "Reasoning best practices." https://developers.openai.com/api/docs/guides/reasoning-best-practices
- OpenAI. "Prompt engineering." https://developers.openai.com/api/docs/guides/prompt-engineering
- OpenAI Help Center. "Prompt engineering best practices for ChatGPT." https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt
- OpenAI Help Center. "Best practices for prompt engineering with the OpenAI API." https://help.openai.com/en/articles/6654000
- Google. "Prompt design strategies" (Gemini API / AI Studio 문서). https://aistudio.google.com/docs/prompting-strategies (구 URL https://ai.google.dev/gemini-api/docs/prompting-strategies 에서 리디렉트)

### Wharton Generative AI Labs, Prompting Science Reports
- Meincke, L., Mollick, E., Mollick, L., Shapiro, D. "Prompting Science Report 1: Prompt Engineering is Complicated and Contingent." 2025-03-04. https://gail.wharton.upenn.edu/research-and-insights/tech-report-prompt-engineering-is-complicated-and-contingent/
- Meincke, L., Mollick, E., Mollick, L., Shapiro, D. "Prompting Science Report 2: The Decreasing Value of Chain of Thought in Prompting." arXiv:2506.07142, 2025-06-08. https://arxiv.org/abs/2506.07142
- Meincke, L., Mollick, E., Mollick, L., Shapiro, D. "Prompting Science Report 3: I'll pay you or I'll kill you — but will you care?" arXiv:2508.00614, 2025-08-01. https://arxiv.org/abs/2508.00614 · https://gail.wharton.upenn.edu/research-and-insights/techreport-threaten-or-tip/
- Basil, S., Shapiro, I., Shapiro, D., Mollick, E., Mollick, L., Meincke, L. "Prompting Science Report 4: Playing Pretend: Expert Personas Don't Improve Factual Accuracy." arXiv:2512.05858, 2025-12-05. https://arxiv.org/abs/2512.05858 · https://gail.wharton.upenn.edu/research-and-insights/playing-pretend-expert-personas/
- Knowledge at Wharton. "Why You Shouldn't Ask Chatbots to Act Like an Expert." 2026-04-28. https://knowledge.wharton.upenn.edu/article/why-you-shouldnt-ask-chatbots-to-act-like-an-expert/

### 논문
- Brown, T. B. 외. "Language Models are Few-Shot Learners." arXiv:2005.14165, 2020. https://arxiv.org/abs/2005.14165
- Kojima, T. 외. "Large Language Models are Zero-Shot Reasoners." NeurIPS 2022. https://arxiv.org/abs/2205.11916
- Li, C. 외. "Large Language Models Understand and Can be Enhanced by Emotional Stimuli" (EmotionPrompt). arXiv:2307.11760, 2023. https://arxiv.org/abs/2307.11760
- Bsharat, S. M., Myrzakhan, A., Shen, Z. "Principled Instructions Are All You Need for Questioning LLaMA-1/2, GPT-3.5/4." arXiv:2312.16171, 2023 (팁, 벌칙 원칙의 출처 중 하나로, 이 문서에서는 "신화의 출처" 예시로 인용). https://arxiv.org/html/2312.16171v2
- Zhang, M. J. Q., Choi, E. "Clarify When Necessary: Resolving Ambiguity Through Interaction with LMs." arXiv:2311.09469, 2023. https://arxiv.org/abs/2311.09469
- Zheng, M., Pei, J., Logeswaran, L., Lee, M., Jurgens, D. "When 'A Helpful Assistant' Is Not Really Helpful: Personas in System Prompts Do Not Improve Performances of Large Language Models." Findings of EMNLP 2024. https://aclanthology.org/2024.findings-emnlp.888/
- Yin, Z., Wang, H., Horio, K., Kawahara, D., Sekine, S. "Should We Respect LLMs? A Cross-Lingual Study on the Influence of Prompt Politeness on LLM Performance." SICon 2024 (ACL). https://aclanthology.org/2024.sicon-1.2
- Levy, M., Jacoby, A., Goldberg, Y. "Same Task, More Tokens: the Impact of Input Length on the Reasoning Performance of Large Language Models." ACL 2024. https://aclanthology.org/2024.acl-long.818
- Vaugrante, L., Niepert, M., Hagendorff, T. "A Looming Replication Crisis in Evaluating Behavior in Language Models? Evidence and Solutions." arXiv:2409.20303, 2024. https://arxiv.org/abs/2409.20303
- DeepSeek-AI. "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning." arXiv:2501.12948, 2025; Nature 645, 633–638. https://arxiv.org/html/2501.12948v1
- Liu, R., Geng, J., Wu, A. J., Sucholutsky, I., Lombrozo, T., Griffiths, T. L. "Mind Your Step (by Step): Chain-of-Thought can Reduce Performance on Tasks where Thinking Makes Humans Worse." ICML 2025. https://proceedings.mlr.press/v267/liu25t.html
- Laban, P., Hayashi, H., Zhou, Y., Neville, J. "LLMs Get Lost In Multi-Turn Conversation." arXiv:2505.06120, 2025; ICLR 2026 구두 발표. https://arxiv.org/abs/2505.06120 · https://iclr.cc/virtual/2026/oral/10009147
- Mullens, D., Shen, S. "The Arrival of AGI? When Expert Personas Exceed Expert Benchmarks." arXiv:2603.20225, 2026 (프리프린트, Wharton 보고서 4 반박). https://arxiv.org/abs/2603.20225
- Dobariya, O., Kumar, A. "Mind Your Tone: Investigating How Prompt Politeness Affects LLM Accuracy." arXiv:2510.04950, 2025 (동료 심사 전). https://arxiv.org/abs/2510.04950
- Su, J., Cardie, C. "Knowing but Not Showing: LLMs Recognize Ambiguity but Rarely Ask Clarifying Questions." arXiv:2605.25284, 2026 (프리프린트). https://arxiv.org/abs/2605.25284
