# 위젯 컴포넌트

장 본문(.mdx)에 넣는 인터랙티브 위젯입니다. 모두 프레임워크 없는 Astro 컴포넌트 + 바닐라 `<script>`이고, 한 페이지에 여러 개를 넣어도 됩니다.

## 공통 규칙

- 겉틀은 `custom.css`의 `.nv-widget` / `.nv-widget__bar` / `.nv-widget__body` / `.nv-btn` / `.nv-note`를 씁니다.
- 위젯 여러 개가 같이 쓰는 작은 조각은 `shared.css`에 있습니다 (각 컴포넌트가 `import './shared.css'`).
  - `.w-hint` 안내 문구, `.w-ctl` 버튼 줄, `.w-toggle` + `aria-pressed` 켜고 끄는 버튼, `.w-score` 점수, `.w-meter > span` 가로 막대,
    `.w-slider` 이름+값+슬라이더, `.w-readout` 결과 설명 상자, `.w-msgs` / `.w-msg` 맞음·틀림 표시 목록, `.w-ok` / `.w-bad`, `.w-mono`
- 컴포넌트 전용 CSS는 각자 `<style is:global>`에 접두어를 붙여 둡니다 (JS로 만든 요소에도 적용되게).
- 색은 Starlight 토큰(`--sl-color-accent`, `--sl-color-gray-*`, `--sl-color-green/red/orange`)과 `--nv-line`, `--nv-paper`만 씁니다.
- 큰 데이터는 `src/data/*.ts`에 두고 .mdx에서 import 해서 넘깁니다 (MDX 안에 JSON을 길게 쓰면 따옴표·중괄호 때문에 깨지기 쉽습니다).
- 기본 `title`(막대 제목)·`hint`(안내 문구)·`note`(하단 문구)는 대부분 props로 바꿀 수 있습니다.

## 목록

| 컴포넌트 | 쓰는 장 | props (굵게 = 필수) |
| --- | --- | --- |
| `SpamRules` | basics/rules-vs-examples | `messages?` [{text, spam}], `rules?` [{label, match}] — 기본값 `data/spam-messages.ts` |
| `Neuron` | basics/one-neuron | `messages?` [{text, spam, clues: 0/1[]}], `clues?` 단서 이름[] — 기본값 `data/spam-messages.ts` |
| `PerceptronLearn` | basics/learning | `messages?`, `clues?`, `step?` (0.5), `startThreshold?` (1) |
| `GradientHill` | basics/gradient-descent | (없음 — 손실 곡선이 고정) |
| `LayerStack` | basics/layers | `options?` 숨은 뉴런 수 선택지 [0,2,3,8] (0 = 층 없음). 신경망 코드는 `lib/tiny-mlp.ts` |
| `OverfitCurve` | basics/overfitting | **`train`** [[x, y]...], `maxDegree?` (7) |
| `TokenView` | basics/tokens | `examples?` [{text, pieces: (string \| null)[]}] — null = 글자 일부 조각. 기본값 `data/token-examples.ts` |
| `Temperature` | basics/temperature | **`candidates`** [[말, 확률]...], `prompt?` |
| `EmbedMap` | basics/embeddings | **`words`** [[단어, x 0~100, y 0~100]...], `near?` (3) |
| `AttentionBars` | basics/attention | **`tokens`** string[], **`weights`** {단어: number[]}, `notes?` {단어: 설명}, `initial?` |
| `ChatbotStages` | basics/chatbot | (없음 — 내용이 장 전용) |
| `ContextWindow` | basics/context-window | **`chat`** [{text, n}], `start?` `min?` `max?`, `knownReply?`, `unknownReply?` |
| `RagDemo` | basics/rag | `docs?` string[], `questions?` [{q, scores, withDocs, withoutDocs}], `topK?` — 기본값 `data/rag-bakery.ts` |
| `ToolSteps` | basics/tools-mcp | **`steps`** [{who, text, why}] — 아무 "한 단계씩 보기"에 재사용 가능 |
| `AgentLoop` | basics/agents | **`goal`**, **`actions`** string[], **`steps`** [{see, text, p}], `threshold?` (0.6) |
| `MemoryCalc` | basics/local-memory | `sizes?` (10억 단위), `gpus?` GB[], `startSize?` |
| `QuantPrune` | basics/quantization-pruning | **`weights`** number[] |
| `BiasFruit` | basics/bias | **`mixes`** [{g, w: [빨강, 모양], b}], `shapeApple?` `shapeOther?` |
| `GuessScore` | basics/hallucination | `total?` (10), `known?` (6) |
| `LeakedTest` | basics/cost-evaluation | `tests?` [{label, a, b, read}] |
| `InjectionDemo` | basics/prompt-injection | (없음 — 내용이 장 전용) |
| `Sorter` | clear/delegate, privacy, ai-washing, simpler-is-enough | **`items`** [{text, bin, why}], **`bins`** string[] — `{...set}`로 `data/clear-sorters.ts`의 묶음을 넘김 |
| `SpotWrong` | clear/why-learn | **`rounds`** [{q, a: string[], wrong, why, link?}] — `data/spot-wrong.ts` |
| `CheckSpots` | clear/check-answers | **`parts`** (string \| {text, tag, check})[], `question?` — `data/marked-text.ts` |
| `StudyBars` | clear/study-with-ai | **`groups`** [{name, practice, exam}] (100 = 기준), `scale?` (250), `practiceRead?`, `examRead?` |
| `AgreeLoop` | clear/agreeable-ai | **`turns`** [{user, agree, balanced, sureA, sureB}] — `data/agree-loop.ts` |
| `TaskSplit` | clear/jobs | **`jobs`** [{name, tasks: [일, 0/1][]}] — `data/task-split.ts` |
| `ChainCalc` | clear/automation-myth | `steps?` (10), `maxSteps?` (30), `percent?` (95) |
| `RedFlags` | clear/easy-money | **`parts`** (string \| {text, why})[] — `data/marked-text.ts` |
| `Checklist` | clear/before-you-trust | **`groups`** [{legend, items: string[]}] — `data/checklists.ts` |
| `MythQuiz` | clear/myths | **`items`** [{s, a: 0 맞음/1 틀림/2 단정 불가, why, href?, label?}] — `data/myths.ts` |

모든 컴포넌트는 위 props 외에 `title?`(대부분 `hint?`, `note?`도)을 받습니다.

`NextWord`(basics/next-token)는 이 폴더 밖 `src/components/NextWord.astro`에 있습니다.

## 쓰는 법

```mdx
import Temperature from '../../../components/widgets/Temperature.astro';
import { lunchTree } from '../../../data/next-word.ts';

<Temperature candidates={lunchTree['']} />
```

새 위젯을 만들 때는 `data-위젯이름` 속성을 루트에 달고, 스크립트 끝에서
`document.querySelectorAll('[data-위젯이름]').forEach(setup)`으로 인스턴스마다 따로 초기화하세요.
