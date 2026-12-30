# 경사하강법, 직접 굴려보기

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sevesiz/neuroverse/blob/main/examples/basics/gradient-descent/gradient_descent.ipynb)

교재 2권 2.3 [경사하강법 — 눈 가리고 산 내려가기](https://neuroverse.fyi/basics/gradient-descent/)와 이어지는 실습입니다.

## 무엇을 해보나요

- 교재 위젯과 같은 손실 산 `L(w) = 0.08w⁴ − 0.5w² + 0.3w + 2`를 만들고, 기울기를 식으로 구한 값과 살짝 옮겨서 잰 값이 같은지 확인합니다.
- `w ← w − 보폭 × 기울기`로 공을 한 걸음씩 굴리고, 지나온 길을 그래프로 그립니다.
- 보폭(학습률) 0.3, 0.05, 1.3을 비교하고, 출발점에 따라 다른 골짜기에 멈추는 것을 확인합니다.

## 실행 방법

- **Colab**: 위 버튼을 누르고, 위에서부터 셀을 하나씩 실행합니다. (Shift + Enter) 1분이면 끝납니다.
- **내 컴퓨터**: Python 3.9 이상과 Jupyter, matplotlib가 있으면 `gradient_descent.ipynb`를 열어 실행합니다.

API 키나 따로 설치할 패키지가 필요 없습니다.
