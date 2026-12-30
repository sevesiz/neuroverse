# 온도에 따라 달라지는 다음 말

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sevesiz/neuroverse/blob/main/examples/basics/temperature/temperature.ipynb)

교재 2권 3.3 [같은 질문인데 왜 매번 답이 다를까](https://neuroverse.fyi/basics/temperature/)와 이어지는 실습입니다.

## 무엇을 해보나요

- 교재의 후보 확률(김치찌개 38%, 뭐 27%, 회사 20%, 간단하게 15%)에 온도를 적용해서, 교재의 숫자(온도 0.3 → 67%, 0.1 → 97%, 2 → 31/26/23/20%)를 직접 계산하고 확인합니다.
- 온도별 확률을 막대그래프로 비교합니다.
- 온도를 바꿔가며 10번씩, 10,000번씩 뽑아보고, 문장 전체에도 온도를 적용해봅니다.

## 실행 방법

- **Colab**: 위 버튼을 누르고, 위에서부터 셀을 하나씩 실행합니다. (Shift + Enter) 1분이면 끝납니다.
- **내 컴퓨터**: Python 3.9 이상과 Jupyter, matplotlib가 있으면 `temperature.ipynb`를 열어 실행합니다.

API 키나 따로 설치할 패키지가 필요 없습니다.
