---
authors: [nv]
checked: 2026-12-31
title: "부록 · 요즘 많이 쓰는 에이전트 도구"
description: "코딩 에이전트, 범용 에이전트, 여러 에이전트를 함께 돌리는 작업 환경을 공식 페이지에서 직접 확인해 표로 모았습니다. 확인일 2026-12-31. 이 분야는 이름과 주인이 몇 달 만에 바뀌니, 쓰기 전에 공식 페이지를 다시 보세요."
sidebar:
  order: 9
  label: "부록 · 에이전트 도구 지도"
---

이 가이드의 다른 글에는 서비스 이름과 가격을 거의 쓰지 않습니다. 금방 바뀌기 때문입니다. 대신 이 페이지 한 곳에 모으고, **모든 행을 공식 페이지에서 직접 열어 확인한 날짜**를 붙였습니다. 대화형 서비스의 요금과 학습 설정은 [부록 · 서비스별 요금과 설정](/guide/tools/services/)에 따로 있습니다.

:::caution[확인일: 2026년 12월 31일]
- 이 분야는 특히 빨리 바뀝니다. 2026년 한 해에만 Cursor는 SpaceX에 인수돼 Grok Build가 됐고, Windsurf는 Devin Desktop으로 이름이 바뀌었고, Cline은 Replit에 합류하며 새 가입을 닫았습니다. **설치하거나 결제하기 전에 반드시 공식 페이지를 다시 확인하세요.**
- 달러 가격은 세금이 별도이고, 환율과 해외 결제 수수료에 따라 실제 청구액이 달라질 수 있습니다.
- 공식 페이지에서 찾지 못한 칸은 “확인 못 함”으로 남겼습니다. 블로그나 커뮤니티에 도는 정보는 싣지 않았습니다.
- 이 페이지는 제휴 링크가 없고, 특정 도구를 추천하지 않습니다. 순서는 의미가 없습니다. “많이 쓴다”는 기준도 이용자 수 같은 공식 통계로 확인한 것이 아니라, 주요 회사의 대표 제품과 자주 언급되는 오픈소스를 고른 것입니다.
:::

## 고르기 전에

- 에이전트가 무엇이고 챗봇과 무엇이 다른지는 [7.1 챗봇과 에이전트](/guide/agents/chat-vs-agent/)를 먼저 보세요.
- 내 컴퓨터의 파일을 직접 고치는 도구(CLI, 데스크톱 앱)는 **권한과 되돌리기 준비**가 먼저입니다. [7.6 권한과 안전](/guide/agents/safety/)을 읽고 쓰세요.
- 여러 에이전트를 동시에 돌리는 도구가 늘 이득인 것은 아닙니다. [7.5 에이전트 여러 개 돌리기](/guide/agents/multi-agent/)를 참고하세요.

**형태를 읽는 법:** CLI는 검은 화면(터미널)에 명령어로 쓰는 프로그램, IDE 확장은 코드 편집기(VS Code 등)에 붙이는 기능, 데스크톱 앱은 설치형 프로그램, 클라우드는 내 컴퓨터가 아니라 회사 서버에서 돌아가는 방식입니다.

## 코딩 에이전트

| 도구 | 만든 곳 | 형태 | 무엇에 좋은가 | 요금 요약 (월) | 출처 · 확인일 |
| --- | --- | --- | --- | --- | --- |
| Claude Code | Anthropic | CLI, IDE 확장(VS Code·JetBrains), 데스크톱 앱, 웹 | 내 프로젝트의 코드를 읽고 고치고 명령을 실행. 지침 파일·스킬·서브에이전트 지원 | 무료 요금제에는 없음. Pro \$20(연간 결제 시 월 \$17), Max \$100, Ultra \$200, Team 1인당 \$20(연간)·\$25(월간)부터. API 사용량 결제도 가능 | [공식 문서](https://code.claude.com/docs/en/overview), [요금 페이지](https://claude.com/pricing) · 2026-12-31 |
| Codex | OpenAI | CLI, IDE 확장, 데스크톱 앱, 클라우드 | 코드 수정·버그 찾기. 클라우드에서는 노트북을 닫아도 작업이 계속됨 | ChatGPT Plus(₩29,000), Pro(₩159,000부터), Business(1인당 ₩28,900)에 포함. 무료 이용 여부는 확인 못 함 | [Codex 페이지](https://chatgpt.com/codex) · 2026-12-31 |
| Grok Build (옛 Cursor) | SpaceX가 인수한 Cursor | 데스크톱 앱(macOS·Windows·Linux), CLI, 모바일 | 클라우드 에이전트가 각자 가상 컴퓨터에서 코드를 돌려 보고 변경 제안을 올림. 여러 회사 모델 중 골라 씀 | 무료: 에이전트 요청 “제한적”. Plus \$8, Premium \$30, Super \$100, Ultra \$200. 클라우드 에이전트는 Premium 이상. Premium 이상에서 외부 회사 모델은 별도 과금 | [제품 페이지](https://grok.com/product/build), [요금 페이지](https://grok.com/pricing), [Cursor 블로그](https://cursor.com/blog/joining-spacex) · 2026-12-31 |
| Google Antigravity | Google | 데스크톱 앱, 웹, CLI, IDE 확장, 모바일 | 여러 에이전트를 한 화면에서 동시에 돌림. 코딩 외 기획·자료 작업도 내세움 | 개인 \$0(주간 사용 한도). Google AI Pro·Ultra 구독 시 한도 증가. 팀 1인당 \$20부터 | [공식 사이트](https://antigravity.google/) · 2026-12-31 |
| GitHub Copilot | GitHub | IDE 확장, 클라우드(GitHub) | 편집기 안 에이전트 모드. 클라우드에서는 일감을 맡기면 조사·계획·코드 작성 | Free \$0(에이전트 모드 포함, 클라우드 에이전트 제외), Pro \$10, Pro+ \$39, Max \$100 | [요금 페이지](https://github.com/features/copilot/plans) · 2026-12-31 |
| Devin (옛 Windsurf) | Cognition | 데스크톱 앱(편집기 포함), 클라우드 | 편집기와 여러 에이전트 관리 화면을 한곳에. 클라우드 에이전트 | Free \$0(“가벼운” 한도), Pro \$20, Max \$200, Teams \$80 | [요금 페이지](https://devin.ai/pricing), [Devin Desktop](https://devin.ai/desktop) · 2026-12-31 |
| OpenCode | Anomaly | 터미널, 데스크톱 앱, 모바일 | 오픈소스(MIT). 계정 없이 무료 모델로 시작 가능, 기존 구독이나 200개 넘는 모델 제공처를 연결 | 무료. 정리된 모델 묶음 OpenCode Go \$10부터 | [공식 사이트](https://opencode.ai/) · 2026-12-31 |
| Aider | Aider-AI(오픈소스) | 터미널 | 터미널에서 대화하며 코드 수정. 오픈소스(Apache-2.0) | 프로그램 요금은 공식 페이지에 표시 없음(확인 못 함). 설치 예시는 본인 API 키를 넣는 방식 | [공식 사이트](https://aider.chat/), [GitHub](https://github.com/Aider-AI/aider) · 2026-12-31 |

:::note[Gemini CLI는 어디로 갔나요]
Google의 터미널용 에이전트 Gemini CLI는 공식 저장소에 따르면 이제 기업용 고객 중심으로 바뀌었고, **개인 무료 이용과 Google AI Pro·Ultra 이용은 2026년 6월 18일 Antigravity CLI로 옮겨 갔습니다.** 오픈소스(Apache-2.0) 저장소는 그대로 있습니다. ([GitHub](https://github.com/google-gemini/gemini-cli) · 2026-12-31 확인)
:::

:::note[Cline은 새 가입을 받지 않습니다]
오픈소스 코딩 에이전트 Cline은 공식 사이트에서 Replit에 합류한다고 밝혔습니다. **2026년 12월 16일부터 새 계정 가입이 닫혔고**, 기존 크레딧과 구독은 2027년 1월 15일까지 쓸 수 있습니다. 소스 코드는 Apache-2.0으로 GitHub에 남습니다. ([공식 사이트](https://cline.bot/) · 2026-12-31 확인)
:::

## 범용 에이전트 (코딩 말고 일반 업무)

웹을 돌아다니거나 내 파일·앱을 다루며 여러 단계의 일을 대신 하는 도구입니다. 쓸 때의 주의점은 [5.4 에이전트](/guide/features/agents/)에 정리했습니다.

| 도구 | 만든 곳 | 형태 | 무엇에 좋은가 | 요금 요약 (월) | 출처 · 확인일 |
| --- | --- | --- | --- | --- | --- |
| ChatGPT Work | OpenAI | 웹, 모바일, 데스크톱 앱 | 조사·비교·슬라이드 같은 여러 단계 업무. 클라우드 브라우저로 웹사이트 조작, 데스크톱 앱에서는 허락한 내 파일·앱 사용 | Plus, Pro, 일부 Business 등 “해당 유료 요금제”. 예약·이벤트 실행 작업은 Free·Go에서 불가. 무료에서 Work 자체를 쓸 수 있는지는 확인 못 함 | [에이전트 도구 도움말](https://help.openai.com/articles/20001275-agentic-tools-in-chatgpt), [옛 에이전트 모드 도움말](https://help.openai.com/en/articles/11752874-chatgpt-agent) · 2026-12-31 |
| Claude Cowork | Anthropic | 웹, 모바일, 데스크톱 앱 | 내 파일과 도구로 여러 단계 업무를 하고 결과를 검토용으로 돌려줌. 반복 예약 작업, 내장 브라우저. 큰 행동 전에 계획을 보여 주고 승인을 기다릴 수 있음 | Pro \$20(연간 결제 시 월 \$17), Max \$100, Ultra \$200, Team 1인당 \$20부터에 포함. 일반 채팅보다 사용 한도를 빨리 씀 | [제품 페이지](https://claude.com/product/cowork) · 2026-12-31 |
| Comet | Perplexity | 브라우저(Mac, Windows, iOS, Android) | 웹 서핑 중에 AI 비서가 답하고, 메일 쓰기·쇼핑 같은 일을 대신 진행 | 핵심 AI 기능 무료. 기업용 Comet Enterprise는 요금 확인 못 함 | [제품 페이지](https://www.perplexity.ai/comet) · 2026-12-31 |
| Manus | Manus AI(페이지 표기) | 웹, 모바일, 데스크톱 앱, Slack, API | 자료 조사, 슬라이드, 디자인, 이미지·영상 만들기 | 확인 못 함(요금 페이지에 가격이 보이지 않음) | [요금 페이지](https://manus.im/pricing) · 2026-12-31 |
| OpenClaw | OpenClaw 재단(미국 비영리) | 데스크톱 앱(Windows·macOS·Linux), 터미널. 메신저(WhatsApp, Telegram, Slack 등)로 지시 | 내 컴퓨터의 앱·파일·브라우저로 일을 대신 함. 자리를 비워도 계속 작업 | 프로그램 무료(MIT). 모델은 직접 연결하며, 외부 모델 제공처의 요금은 별도 | [공식 사이트](https://openclaw.ai/) · 2026-12-31 |

:::caution[OpenClaw 같은 개인 에이전트는 특히 조심하세요]
내 컴퓨터 전체와 메신저에 연결되는 에이전트는 [7.6](/guide/agents/safety/)에서 말한 “개인 정보 접근 + 믿을 수 없는 글 읽기 + 밖으로 내보내기”가 한꺼번에 모이기 쉽습니다. 2026년 초에는 이 도구의 공개 스킬 저장소에서 악성 스킬 수백 개가 발견됐다는 보안업체 보고도 있었습니다([6.5 남의 프롬프트·스킬 받아 쓰기](/guide/tips/shared-prompts/)).
:::

## 여러 에이전트를 함께 돌리는 작업 환경

에이전트 여러 개를 한 화면에 띄우고, 각자 다른 작업 폴더(git worktree)에서 일하게 한 뒤, 결과를 검토해 합치는 도구입니다. 대부분 에이전트 자체는 들어 있지 않고, **내가 쓰는 코딩 에이전트와 구독을 연결**하는 방식입니다. 언제 이득인지는 [7.5](/guide/agents/multi-agent/)를 보세요.

| 도구 | 만든 곳 | 형태 | 무엇에 좋은가 | 요금 요약 | 출처 · 확인일 |
| --- | --- | --- | --- | --- | --- |
| Orca | Stably AI | 데스크톱 앱(macOS·Windows·Linux), 모바일 알림 앱 | 터미널에서 도는 코딩 에이전트라면 무엇이든 여러 개를 각자 worktree에서 동시에. 변경 검토, 커밋·변경 요청 작성까지 | 무료 오픈소스(MIT). 기업용 페이지 별도(요금 확인 못 함). 에이전트 구독은 각자 | [공식 사이트](https://orca.dev/), [GitHub](https://github.com/stablyai/orca), [Y Combinator 소개](https://www.ycombinator.com/companies/stably-ai-orca) · 2026-12-31 |
| Conductor | 확인 못 함 | Mac 앱 | Claude Code, Codex 등 여러 에이전트를 격리된 작업 공간에서 동시에. 작업마다 별도 브랜치·변경 검토 | 확인 못 함 | [공식 사이트](https://www.conductor.build/), [문서](https://www.conductor.build/docs/) · 2026-12-31 |
| Vibe Kanban | Bloop AI(페이지 저작권 표기) | 명령어로 실행하는 칸반 보드 | 할 일 카드로 계획하고 카드마다 worktree를 자동으로 만들어 에이전트에게 맡김 | 확인 못 함. **개발 종료 예정**이며 오픈소스로 커뮤니티가 유지한다고 공지 | [공식 사이트](https://www.vibekanban.com/) · 2026-12-31 |

:::note[코딩 에이전트에도 병렬 기능이 들어 있습니다]
따로 작업 환경을 깔지 않아도, 위 코딩 에이전트 상당수가 자체적으로 여러 작업을 나란히 돌리는 기능을 내세웁니다. Claude Code 데스크톱 앱(“여러 세션을 나란히”), Google Antigravity(“병렬 에이전트의 지휘 본부”), Devin Desktop(“여러분이 돌리는 모든 에이전트의 집”) 등이 그렇습니다.
:::

## 이번에 확인하지 못한 것

- **Codex 무료 이용 여부:** Codex 페이지에는 Plus·Pro·Business만 나와 있었습니다.
- **ChatGPT Work의 무료·Go 요금제 이용 범위:** 도움말은 “해당 유료 요금제”라고만 씁니다.
- **Grok Build로 바뀐 뒤 기존 Cursor 구독의 변경 내용:** 공식 안내를 찾지 못했습니다.
- **Manus의 가격과 현재 운영 회사:** 요금 페이지에 가격이 보이지 않았고, 페이지에는 “Manus AI”라고만 적혀 있습니다.
- **Conductor의 제작사와 가격, Aider의 이용 요금, Vibe Kanban의 가격:** 공식 페이지에 나와 있지 않았습니다.
- **국내 에이전트 도구:** 공식 페이지에서 형태와 요금을 함께 확인한 국내 도구를 찾지 못해 넣지 않았습니다.

## 정리

- 코딩 에이전트는 대부분 **기존 AI 구독에 포함**되거나 무료 한도가 있고, 오픈소스 도구는 프로그램은 무료지만 **모델 비용은 따로** 듭니다.
- 범용 에이전트는 웹과 내 파일을 함께 다루는 만큼, 쓰기 전에 [7.6 권한과 안전](/guide/agents/safety/)을 확인하세요.
- 여러 에이전트 작업 환경은 대체로 무료이거나 오픈소스이고, **내 에이전트 구독을 연결**해 씁니다. 비용은 돌리는 에이전트 수만큼 늘어납니다.
- 이름·주인·요금이 몇 달 만에 바뀌는 분야입니다. 이 표의 확인일을 보고, 결제 전에는 공식 페이지를 다시 여세요.

## 참고한 자료

각 행의 출처 칸에 공식 페이지 링크와 확인일을 적었습니다. 모두 2026년 12월 31일에 직접 열어 확인했습니다.
