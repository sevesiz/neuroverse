<p align="center">
  <a href="https://neuroverse.fyi"><img src=".github/assets/banner.png" alt="NEUROVERSE — 누구나 무료로 읽고, 누구나 고칠 수 있는 한국어 AI 교재" width="100%"></a>
</p>

<p align="center">
  <a href="https://neuroverse.fyi"><b>사이트 바로가기</b></a> ·
  <a href="https://neuroverse.fyi/guide/">활용 가이드</a> ·
  <a href="https://neuroverse.fyi/library/">자료실</a> ·
  <a href="CONTRIBUTING.md">기여 안내</a> ·
  <a href="https://github.com/sevesiz/neuroverse/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22">처음 기여하기 좋은 이슈</a>
</p>

<p align="center">
  <a href="LICENSE"><img alt="원고: CC BY-NC 4.0" src="https://img.shields.io/badge/%EC%9B%90%EA%B3%A0-CC%20BY--NC%204.0-8ab0ff?style=flat-square"></a>
  <a href="LICENSE-CODE"><img alt="코드: MIT" src="https://img.shields.io/badge/%EC%BD%94%EB%93%9C-MIT-8ab0ff?style=flat-square"></a>
  <a href="https://github.com/sevesiz/neuroverse/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22"><img alt="good first issue" src="https://img.shields.io/github/issues/sevesiz/neuroverse/good%20first%20issue?style=flat-square&color=7057ff"></a>
</p>

## 무엇이 있나요

| | 대상 | 내용 |
| --- | --- | --- |
| [1권 · AI 바로 알기 편](https://neuroverse.fyi/clear/) | 누구나 | 왜 배워야 하는지, 도구로 쓰는 법, 일자리, 과장과 흔한 오해 · 6부 19장 |
| [2권 · 기초 이론 편](https://neuroverse.fyi/basics/) | 입문 | 학습, 토큰, 임베딩, 어텐션, RAG, 에이전트 · 6부 23장 |
| [활용 가이드](https://neuroverse.fyi/guide/) | 실전 | 도구 고르기, 잘 시키는 법, 상황별 사용, 에이전트 도구 · 근거로 확인한 것만 |
| [자료실](https://neuroverse.fyi/library/) | 누구나 | 좋은 무료 강의와 정리 자료. 누구나 PR로 올릴 수 있습니다 |

교재에는 직접 눌러 보는 **실험 위젯 35개**가 들어 있고, 일부 장에는 Colab에서 바로 돌려 보는 [실습 노트북](examples/)이 있습니다.

## 기여하기

오탈자 하나부터 새 장, 실습 코드, 자료실 자료까지 모두 환영합니다.

- **git을 몰라도 됩니다.** 사이트 각 장 아래의 **“페이지 편집”** 을 누르면 바로 수정 제안을 보낼 수 있습니다.
- **처음이라면** [good first issue](https://github.com/sevesiz/neuroverse/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)부터 골라 보세요.
- **자세한 방법**은 [CONTRIBUTING.md](CONTRIBUTING.md)에 있습니다. Pull Request를 올리면 미리보기 주소가 자동으로 생깁니다.

## 저장소 구조

```
src/content/docs/
├─ clear/          1권 원고
├─ basics/         2권 원고
├─ guide/          활용 가이드
├─ library/        자료실 (공식 자료 + 기여 자료)
├─ index.mdx       첫 화면
└─ about.md        프로젝트 소개
src/components/widgets/   교재 속 실험 위젯
src/data/authors.ts       글쓴이 목록
examples/                 장별 실습 노트북
templates/                자료실 글 템플릿
research/guide/           활용 가이드 조사 노트
```

## 내 컴퓨터에서 미리 보기

[Node.js](https://nodejs.org/) 22 이상이 필요합니다.

```sh
npm install
npm run dev      # http://localhost:4321 에서 미리 보기
npm run build    # dist/ 에 정적 사이트 생성
```

이 사이트는 [Astro Starlight](https://starlight.astro.build/)로 만든 정적 사이트이며, 서버나 데이터베이스가 없습니다.

## 라이선스

- 교재 원고와 그림: [CC BY-NC 4.0](LICENSE). 수업·사내 교육 활용은 허용하며, 자료 자체의 판매는 안 됩니다. 자세한 범위는 [프로젝트 소개](https://neuroverse.fyi/about/#자료-이용-범위)를 봐주세요.
- 코드와 실습 예제(`src/components/`, `examples/`, `tools/` 등): [MIT](LICENSE-CODE)

운영: [세베시즈(7xz)](https://7xz.dev/)
