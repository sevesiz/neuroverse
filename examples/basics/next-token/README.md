# 다음 말 맞히기, 직접 만들어보기

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sevesiz/neuroverse/blob/main/examples/basics/next-token/next_token.ipynb)

교재 2권 3.1 [LLM이 하는 일은 딱 하나 — 다음 말 맞히기](https://neuroverse.fyi/basics/next-token/)와 이어지는 실습입니다.

## 무엇을 해보나요

- 교재 위젯의 “오늘 점심은 → 김치찌개 38%, 뭐 27%…” 확률로 문장을 한 말씩 뽑아 만들어봅니다.
- 짧은 한국어 글을 읽고 “이 말 다음에 저 말이 몇 번 나왔나”를 세어서, 다음 말의 확률을 직접 배웁니다. (바이그램)
- 배운 확률로 글에 없던 문장까지 만들어보고, 진짜 LLM과 무엇이 다른지 비교합니다.

## 실행 방법

- **Colab**: 위 버튼을 누르고, 위에서부터 셀을 하나씩 실행합니다. (Shift + Enter) 1분이면 끝납니다.
- **내 컴퓨터**: Python 3.9 이상과 Jupyter, matplotlib가 있으면 `next_token.ipynb`를 열어 실행합니다.

API 키나 따로 설치할 패키지가 필요 없습니다. 그래프 셀만 matplotlib를 씁니다.
