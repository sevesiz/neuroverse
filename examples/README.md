# 실습 코드

교재 각 장을 직접 돌려볼 수 있는 실습 코드를 모으는 곳입니다. 이 폴더의 코드는 [MIT 라이선스](../LICENSE-CODE)입니다.

## 폴더 규칙

장 주소와 같은 경로에 폴더를 만듭니다.

```
examples/
├─ basics/
│   ├─ gradient-descent/    ← 2권 2.3 (neuroverse.fyi/basics/gradient-descent/)
│   │   ├─ README.md
│   │   ├─ gradient_descent.ipynb
│   │   └─ requirements.txt
│   ├─ next-token/          ← 2권 3.1 (neuroverse.fyi/basics/next-token/)
│   │   ├─ README.md
│   │   ├─ next_token.ipynb
│   │   └─ requirements.txt
│   └─ temperature/         ← 2권 3.3 (neuroverse.fyi/basics/temperature/)
│       ├─ README.md
│       ├─ temperature.ipynb
│       └─ requirements.txt
└─ clear/
    └─ check-answers/       ← 1권 2.2 (예시: 다른 권도 같은 방식으로)
```

지금 있는 실습: [경사하강법](basics/gradient-descent/) · [다음 말 맞히기](basics/next-token/) · [온도](basics/temperature/)

한 장에 실습이 여러 개면 `01-xxx.ipynb`, `02-xxx.ipynb` 처럼 번호를 붙입니다.

## 각 실습 폴더에 들어갈 것

- **README.md**: 무엇을 해보는지, 어느 장과 이어지는지, 실행 방법을 적습니다. Colab 버튼을 맨 위에 넣어주세요.

  ```md
  [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sevesiz/neuroverse/blob/main/examples/basics/next-token/next_token.ipynb)
  ```

- **노트북(.ipynb) 또는 스크립트(.py)**: 노트북을 권장합니다. 설명 셀은 한국어로, 교재와 같은 쉬운 말로 씁니다.
- **requirements.txt**: Colab 기본 환경에 없는 패키지만 버전을 고정해서 적습니다.

## 지켜주세요

- **무료로 돌아가야 합니다.** Colab 무료 환경(CPU 또는 무료 GPU)에서 10분 안에 끝나도록 만들어주세요. 유료 API 키가 필요한 실습은 받지 않습니다.
- **API 키, 개인정보를 넣지 마세요.**
- **노트북 출력은 지우고 올려주세요.** (Colab: 수정 → 모든 출력 지우기) 저장소가 가벼워지고 검토가 쉬워집니다.
- 큰 데이터나 모델 파일은 저장소에 넣지 말고, 코드에서 내려받게 해주세요.
