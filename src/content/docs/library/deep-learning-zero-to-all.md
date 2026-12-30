---
title: 모두를 위한 딥러닝 시즌 2
description: 선형 회귀부터 CNN, RNN까지 PyTorch나 TensorFlow 코드로 실습하는 한국어 딥러닝 강의입니다. 유튜브에서 무료로 볼 수 있습니다.
official: true
authors: [nv]
resource: { kind: 강의, level: 중급, lang: [한국어], cost: 무료, topics: [기초 이론, 코딩·실습] }
---

## 어떤 자료인가요?

Sung Kim 교수와 많은 참여자가 만든 「모두를 위한 딥러닝」을, 프레임워크 발전에 맞춰 여러 기여자가 함께 다시 만든 한국어 딥러닝 강의입니다. 공식 페이지는 이 시즌 2를 "모두가 만드는 모두의 딥러닝"이라는 커뮤니티 프로젝트로 소개하며, 커넥트재단을 포함한 기여자 명단을 싣고 있습니다. 2019년 3월에 v.1로 공개됐습니다.

같은 내용을 두 가지 도구로 고를 수 있습니다.

| 트랙 | 분량 |
| --- | --- |
| PyTorch | 영상 34개, 약 9시간 |
| TensorFlow | 영상 48개, 약 10시간 |

PyTorch 트랙은 텐서 다루기, 선형 회귀, 경사하강법, 로지스틱 회귀, 소프트맥스 분류 → 퍼셉트론, 다층 신경망, ReLU, 가중치 초기화, 드롭아웃, 배치 정규화 → CNN(VGG, ResNet 포함) → RNN과 seq2seq 순서로 진행합니다.

## 한눈에 보기

- **누구에게**: 개념을 한국어 강의로 듣고, 코드로 직접 돌려 보고 싶은 사람.
- **난이도**: 입문~중급. 공식 페이지에 선수 지식이 따로 적혀 있지는 않지만, 코드 실습 강의라 Python 기초가 있으면 훨씬 수월합니다.
- **언어**: 한국어 강의입니다.
- **비용**: 유튜브 공개 재생목록이라 무료로 볼 수 있습니다. 실습 코드는 GitHub에 공개되어 있습니다.
- **걸리는 시간**: 영상만 약 9~10시간입니다. 실습까지 하면 더 걸립니다.

## 이렇게 이용해보세요

NEUROVERSE [기초 이론 편](/basics/) 2부와 거의 같은 순서로 진행합니다. 교재로 개념을 잡고 강의에서 코드로 확인하는 식으로 짝을 지어 보세요.

- 선형 회귀, 경사하강법 → [2.2 학습](/basics/learning/), [2.3 경사하강법](/basics/gradient-descent/)
- 퍼셉트론, 다층 신경망 → [2.1 뉴런과 가중치](/basics/one-neuron/), [2.4 층 쌓기](/basics/layers/)
- 드롭아웃, 학습 팁 → [2.5 과적합](/basics/overfitting/)

## 주의할 점

- **트랜스포머와 LLM은 다루지 않습니다.** 강의 목차는 RNN과 seq2seq에서 끝납니다. 요즘 챗봇의 원리는 [3Blue1Brown 신경망 시리즈](/library/3blue1brown-neural-networks/) 5~6장이나 [기초 이론 편 3부](/basics/next-token/)로 이어서 보세요.
- 2019년에 만든 강의이고, PyTorch 실습 저장소의 마지막 업데이트는 2020년 11월입니다. 지금의 라이브러리 버전에서는 일부 코드가 그대로 돌아가지 않을 수 있습니다. 오류가 나면 공식 문서에서 바뀐 사용법을 확인하세요.

## 원문

- 제공: 모두를 위한 딥러닝 (deeplearningzerotoall)
- [원문에서 보기 (강의 페이지) ↗](https://deeplearningzerotoall.github.io/season2/)
- [PyTorch 트랙 영상 (유튜브 재생목록) ↗](https://www.youtube.com/playlist?list=PLQ28Nx3M4JrhkqBVIXg-i5_CVVoS1UzAv)
- [PyTorch 실습 코드 (GitHub) ↗](https://github.com/deeplearningzerotoall/PyTorch)

이 페이지는 외부 자료의 소개입니다. 강의 원문과 코드, 이용 조건은 제공자 사이트에서 확인하세요. (2026-12-31 확인)
