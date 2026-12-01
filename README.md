# NEUROVERSE

누구나 무료로 읽고, 누구나 고칠 수 있는 한국어 AI 교재입니다. → **[neuroverse.fyi](https://neuroverse.fyi)**

| 교재 | 대상 | 분량 |
| --- | --- | --- |
| [1권 · AI 바로 알기 편](https://neuroverse.fyi/clear/) | 누구나 | 6부 19장 |
| [2권 · 기초 이론 편](https://neuroverse.fyi/basics/) | 입문 | 6부 23장 |

## 기여하기

오탈자 하나부터 새 장, 실습 코드까지 모두 환영합니다. git을 몰라도 사이트 각 장 아래의 **“페이지 편집”** 으로 바로 고칠 수 있습니다. 자세한 방법은 [CONTRIBUTING.md](CONTRIBUTING.md)를 봐주세요.

## 저장소 구조

```
src/content/docs/
├─ clear/          1권 원고 (장마다 .md 파일 하나)
├─ basics/         2권 원고
├─ index.mdx       첫 화면
├─ about.md        프로젝트 소개
└─ contribute.md   기여 안내
src/sidebar.generated.mjs   사이드바 목차 (부/장 순서)
examples/          장별 실습 코드
tools/             사이트 백업·원고 이전 스크립트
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
