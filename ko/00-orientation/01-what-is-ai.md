# 인공지능이란 무엇인가

**한국어** · [English](../../en/00-orientation/01-what-is-ai.md)

[목차](README.md) · [다음: 00-02 기계는 어떻게 학습하는가 →](02-how-machines-learn.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.
- 인공지능, 머신러닝, 딥러닝이 서로 어떤 관계인지 설명하기
- 어떤 프로그램의 과제, 경험, 성능 측정값을 짚어 그 프로그램이 학습하는지 판단하기
- 이 장에서 다루는 짧은 역사의 주요 사건을 순서대로 놓기
- 오늘날의 범용 AI 시스템이 잘하는 일과 못하는 일을 날짜와 함께 말하고, 출력을 확인할 방법 세우기

## 선수 지식

- 없음

## 동기와 직관

스팸을 거르는 프로그램, 체스를 두는 프로그램, 챗봇은 모두 "AI"라고 불립니다. 그러나 작동 방식은 매우 다릅니다. 한 단어가 이 모두를 가리키면, 특정 시스템이 무엇을 할 수 있는지, 왜 실패하는지 말하기 어렵습니다.

이 장에서는 서로 포함 관계에 있는 세 단어, 그 단어들이 어디에서 왔는지 보여 주는 짧은 역사, 그리고 오늘날의 시스템이 하는 일을 날짜와 함께 살펴봅니다. 프로그래밍이나 수학은 필요하지 않습니다.

## 핵심 용어

- 인공지능(artificial intelligence, AI)
- 머신러닝(machine learning, ML)
- 딥러닝(deep learning, DL)
- AI 시스템(AI system)
- 모델(model)
- 학습(training)
- 신경망(neural network, NN)
- 범용 AI(general-purpose AI)
- 환각(hallucination)
- 벤치마크(benchmark)
- 지식 베이스(knowledge base)
- 로지스틱 회귀(logistic regression)
- 퍼셉트론(perceptron)
- 역전파(back-propagation)
- 트랜스포머(Transformer)
- 어텐션(attention)
- 그래픽 처리 장치(graphics processing unit, GPU)

## 개념과 정의

### 인공지능

> **단순화 (Simplification):** 이 책에서 **인공지능(artificial intelligence, AI)**은 언어 이해, 이미지 인식, 의사 결정처럼 지능과 연관 짓는 과제를 수행하는 기계를 연구하고 만드는 분야를 말합니다. 이 작업용 정의는 "지능"이 무엇인지 확정하지 않으며, AI와 다른 소프트웨어의 경계를 뚜렷하게 긋지도 않습니다. 다른 문서들은 그 경계를 각자의 표현으로 정합니다.

1955년에 다트머스 대학의 여름 연구 프로젝트를 위해 작성한 제안서는 "artificial intelligence"라는 이름을 사용했습니다. 출발점이 된 추측은, 학습의 모든 측면과 지능의 다른 모든 특징을 원리상 기계가 흉내 낼 수 있을 만큼 정밀하게 기술할 수 있다는 것이었습니다(McCarthy et al., 2006). 이는 검증할 추측이었지 얻어진 결과가 아니었습니다.

분야와 그 분야가 만드는 것을 구분하면 도움이 됩니다.

> **정의 (Definition): AI 시스템**
> 미국 국립표준기술연구소(National Institute of Standards and Technology, NIST)의 AI 위험 관리 프레임워크에서 이 용어는, 주어진 목표에 대해 실제 또는 가상 환경에 영향을 주는 예측, 추천, 결정 같은 출력을 생성할 수 있는, 공학적으로 만든 시스템 또는 기계 기반 시스템을 말합니다. AI 시스템은 다양한 수준의 자율성을 가지고 작동하도록 설계됩니다(Tabassi, 2023).

이 정의는 무엇이 들어가고 나오는지를 설명합니다. 시스템이 반드시 학습해야 한다고 말하지는 않습니다.

### 머신러닝

어떤 과제는 정확한 규칙으로 적을 수 있습니다. 체스가 그렇습니다. 짧은 형식 규칙 목록으로 말판과 허용되는 수를 기술할 수 있으며, IBM의 Deep Blue 시스템은 1997년에 세계 챔피언 Garry Kasparov를 이겼습니다. 물체나 음성을 알아보는 것과 같은 많은 일상 과제는 규칙으로 기술하기가 훨씬 어렵습니다. 세상에 대한 지식을 사람이 직접 컴퓨터에 입력하려 한 프로젝트들은 큰 성공을 거두지 못했습니다(Goodfellow et al., 2016).

**머신러닝(machine learning, ML)**은 다른 길을 택합니다. 컴퓨터의 동작을 데이터에서 얻습니다.

> **정의 (Definition): 머신러닝**
> 어떤 컴퓨터 프로그램이 과제 T의 집합에서 성능 측정값 P로 잰 성능이 경험 E를 통해 향상되면, 그 프로그램은 T와 P에 대하여 경험 E로부터 학습한다고 말합니다(Mitchell, 1997).

스팸 필터에 적용하면 다음과 같습니다.

| 요소 | 뜻 | 스팸 필터 |
|---|---|---|
| 과제 T | 프로그램이 해야 하는 일 | 메시지마다 스팸인지 아닌지 표시 |
| 경험 E | 학습에 쓰는 것 | 사람이 이미 표시해 둔 과거 메시지 |
| 성능 P | 측정 방법 | 새 메시지 중 올바르게 표시한 비율 |

입력을 출력으로 바꾸는 것을 **모델(model)**이라고 합니다. 데이터를 사용해 모델을 조정하는 일을 **학습(training)**이라고 합니다. 00-02장에서는 손으로 확인할 수 있는 숫자로 이 과정을 직접 해 봅니다.

### 딥러닝

**신경망(neural network, NN)**은 서로 연결된 단순한 계산 단위를 많이 모아 만든 모델입니다. 이 단위들은 뇌에서 느슨하게 영감을 받았지만, 이런 신경망은 일반적으로 뇌의 사실적인 모형으로 설계하지 않습니다(Goodfellow et al., 2016).

> **정의 (Definition): 딥러닝**
> **딥러닝(deep learning, DL)**은 세상을 중첩된 개념 계층으로 표현하는 머신러닝의 한 종류입니다. 복잡한 개념은 더 단순한 개념으로 구성하고, 더 추상적인 표현은 덜 추상적인 표현으로부터 계산합니다(Goodfellow et al., 2016).

> **단순화 (Simplification):** 지금은 DL을 "층이 많은 신경망을 사용하는 머신러닝"으로 이해해도 됩니다. 이렇게 하면 층을 세는 방법(하나의 정답이 없습니다)과 각 층이 무엇을 계산하는지가 빠집니다. 신경망은 06-01장에서 다룹니다.

이미지라면, 앞 단계는 가장자리에, 그다음 단계는 모서리를 거쳐 물체의 부분에, 마지막 단계는 물체 전체에 반응한다고 그려 볼 수 있습니다(Goodfellow et al., 2016). 이 그림은 직관일 뿐입니다. 특정 신경망이 실제로 무엇을 계산하는지는 경우마다 조사해야 합니다.

세 단어는 포함 관계입니다. 딥러닝은 머신러닝의 한 종류이고, 머신러닝은 AI에 접근하는 한 가지 방법입니다.

| 용어 | 포함하는 것 | 아래의 더 좁은 행에는 속하지 않는 예 |
|---|---|---|
| 인공지능 | 사람이 작성한 규칙을 포함한 모든 접근 | 사람이 작성한 지식 베이스로 추론하는 시스템 |
| 머신러닝 | 데이터에서 학습하는 접근 | 05부에서 다루는 단순한 방법인 로지스틱 회귀 |
| 딥러닝 | 여러 층의 표현으로 학습 | 층이 많은 신경망 |

따라서 "모든 딥러닝은 머신러닝이다"는 참이지만, "모든 AI는 머신러닝이다"는 참이 아닙니다.

### 짧은 역사

| 연도 | 사건 | 출처 |
|---|---|---|
| 1950 | Alan Turing이 "기계는 생각할 수 있는가?"라는 질문을 "모방 게임"에 바탕을 둔 시험으로 바꿉니다. 질문자가 글로 된 답만으로 기계와 사람을 구별할 수 있는지 묻는 것입니다. | Turing (1950) |
| 1955 | 다트머스 제안서가 "artificial intelligence"라는 이름을 쓰고 1956년 여름의 연구를 계획합니다. | McCarthy et al. (2006) |
| 1958 | Rosenblatt의 퍼셉트론은 인공 뉴런 하나를 학습시키는 초기 모델입니다. | Goodfellow et al. (2016) |
| 1986 | Rumelhart와 동료들의 연구가 학습에 쓰는 방법인 역전파(back-propagation)를 신경망에 적용합니다. | Goodfellow et al. (2016) |
| 1990년대 중반 | 비현실적인 약속이 있었고 다른 ML 방법이 발전하면서 신경망에 대한 관심이 줄어듭니다. | Goodfellow et al. (2016) |
| 1997 | Deep Blue가 체스 세계 챔피언을 이깁니다. | Goodfellow et al. (2016) |
| 2006 | "딥러닝"이라는 이름으로 신경망 연구의 새 물결이 시작됩니다. | Goodfellow et al. (2016) |
| 2012 | 그래픽 처리 장치(graphics processing unit, GPU)로 학습한 심층 신경망이 이미지 인식 대회에서 우승합니다. 저자들이 보고한 top-5 오류율은 15.3%이고, 2위는 26.2%입니다. ("top-5 오류"는 정답이 다섯 개의 추측 안에 없을 때 틀린 것으로 셉니다.) | Krizhevsky et al. (2012) |
| 2017 | 어텐션(attention)이라는 메커니즘에 바탕을 둔 신경망 구조인 트랜스포머(Transformer)가 기계 번역을 대상으로 발표됩니다. | Vaswani et al. (2017) |

여기서 두 가지를 배울 수 있습니다. 발전은 직선이 아니었습니다. 그리고 신경망은 최근의 관심보다 오래되었습니다. 신경망 연구에는 여러 번의 물결이 있었습니다(Goodfellow et al., 2016). 이 표는 일부만 고른 것이며 완전한 역사가 아닙니다.

### 오늘날의 AI 시스템이 할 수 있는 일과 할 수 없는 일

이 부분은 International AI Safety Report 2026의 발행 시점인 **2026년 2월 기준**입니다(Bengio et al., 2026). 능력은 빠르게 변하므로, 이 내용에 의존하기 전에 날짜를 확인하십시오.

이 보고서는 **범용 AI(general-purpose AI)**를 다룹니다. 한 가지 일만이 아니라 매우 다양한 과제를 수행할 수 있는 모델과 시스템을 말합니다. **벤치마크(benchmark)**는 시스템을 비교하는 데 쓰는 고정된 시험 과제 모음입니다.

| 보고서가 말하는, 현재 시스템이 할 수 있는 일 | 보고서가 말하는, 여전히 어려워하는 일 |
|---|---|
| 여러 언어로 유창하게 대화하기 | **환각(hallucination)**이라고 하는 거짓 진술 없이 매우 높은 신뢰도로 글 생성하기 |
| 범위가 좁고 잘 정의된 소프트웨어 작업의 코드 작성하기 | 여러 날 걸리는 프로젝트를 스스로 수행하기 |
| 사실적인 이미지와 짧은 영상 만들기 | 집안일처럼 로봇을 이용한 쓸모 있는 신체 작업 |
| 잘 정의된 대학원 수준의 수학·과학 문제 풀기 | 새로운 통찰이나 여러 단계를 복잡하게 조합해야 하는 문제 |
| 문헌 조사와 데이터 분석처럼 과학 연구의 일부 돕기 | 디지털 텍스트가 영어보다 훨씬 적은 언어에서도 같은 수준의 성능 내기 |

보고서는 이런 양상을 "들쭉날쭉하다(jagged)"고 표현합니다. 시스템은 어려운 과제를 아주 잘하면서도 쉬워 보이는 과제에서 실패할 수 있습니다. 또한 "평가 격차(evaluation gap)"를 설명합니다. 시험 결과가 실제 사용에서의 성능을 믿을 만하게 보여 주지 못한다는 뜻입니다. 한국어 사용자에게는 언어에 관한 지적이 중요합니다. 영어로 측정한 결과만으로는 한국어에서의 결과를 알 수 없습니다. 실제로 사용할 언어로 측정해야 합니다.

여러분에게 주는 의미는 이렇습니다. 출력이 유창하다는 것은 출력이 옳다는 근거가 아닙니다. 사실에 관한 주장은 출처와 대조하고, 코드는 읽고 실행해 보고, 시스템에 의존하기 전에 자신의 예시로 시험하십시오.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| "AI", "머신러닝", "딥러닝"을 같은 말로 사용 | 세 단어는 같은 것이 아니라 포함 관계 | 데이터에서 학습했는지, 여러 층을 사용하는지 확인 |
| 잘 읽힌다는 이유로 답을 신뢰 | 유창함과 정확함은 다른 것 | 주장을 출처와 대조 |
| 어려운 문제를 푸는 시스템은 쉬운 문제도 푼다고 가정 | 들쭉날쭉한 능력 | 관심 있는 바로 그 과제로 시험 |
| 날짜 없이 AI가 "할 수 없는 일"을 인용 | 능력의 변화 | 날짜와 출처 표기 |

## 요약

- AI는 분야이고, AI 시스템은 주어진 목표에 대해 출력을 만들어 내는, 만들어진 대상입니다.
- ML은 경험을 통해 과제 성능이 향상되는 AI 접근 방법입니다.
- DL은 층을 이루는 표현을 만드는 ML의 한 종류이며, 보통 신경망을 사용합니다.
- 발전은 꾸준한 상승이 아니었으며, 신경망 연구에는 여러 번의 물결이 있었습니다.
- 2026년 2월 기준으로 범용 AI는 범위가 분명한 많은 과제에 강하지만, 거짓을 말할 수 있고 능력이 고르지 않습니다.

## 연습 문제

1. ★ 머신러닝, 인공지능, 딥러닝을 넓은 것부터 좁은 것 순서로 놓고, 가장 넓은 집합에만 속하는 예를 하나 드십시오.
2. ★★ 프로그램 A는 사람이 작성한 단어 목록의 단어가 메시지에 있으면 스팸으로 표시하며, 목록은 바뀌지 않습니다. 프로그램 B는 사람이 표시한 메시지를 사용해 각 단어에 주는 가중치를 바꾸며, 메시지를 더 많이 볼수록 새 메시지를 맞히는 비율이 올라갑니다. Mitchell(1997)의 정의에 따르면 어느 프로그램이 학습합니까? 그 프로그램의 T, E, P를 말하십시오.
3. ★ 다음 사건을 순서대로 놓으십시오. Deep Blue가 세계 챔피언을 이김, 다트머스 제안서, "딥러닝" 물결의 시작, Turing의 모방 게임, 트랜스포머 발표.
4. ★★★ 친구가 챗봇으로 한국어 임대차 계약서를 요약하려고 합니다. 이 장의 내용을 사용해 위험 두 가지를 적고, 의존하기 전에 해 볼 작은 시험을 설명하십시오.

## 풀이

<details>
<summary>풀이 1</summary>

인공지능, 머신러닝, 딥러닝 순서입니다. 머신러닝이 아닌 AI의 예로는, 사람이 작성한 규칙과 사실에서 결론을 이끌어 내는 시스템이 있습니다.

</details>

<details>
<summary>풀이 2</summary>

프로그램 B가 학습합니다. T는 새 메시지를 스팸인지 아닌지 표시하기, E는 사람이 표시한 메시지, P는 새 메시지 중 올바르게 표시한 비율입니다. 프로그램 A는 쓸모가 있을 수 있지만 경험을 통해 성능이 향상되지 않으므로, 이 정의에서는 학습하지 않습니다.

</details>

<details>
<summary>풀이 3</summary>

1. Turing의 모방 게임(1950)
2. 다트머스 제안서(1955)
3. Deep Blue가 세계 챔피언을 이김(1997)
4. "딥러닝" 물결의 시작(2006)
5. 트랜스포머 발표(2017)

</details>

<details>
<summary>풀이 4</summary>

예시 답입니다. 위험: 요약에 계약서에 없는 내용이 들어갈 수 있습니다(환각). 영어에 대해 보고된 결과보다 한국어에서 결과가 나쁠 수 있습니다. 시험: 개인 정보를 지운 계약서나 지어낸 계약서를 몇 건 준비하고, 요약에 반드시 들어가야 할 사실(금액, 날짜, 의무)을 미리 적은 다음, 각 요약을 그 목록 및 원문과 비교합니다. 빠진 항목과 지어낸 항목을 셉니다. 작은 시험으로 문제를 발견할 수는 있지만, 통과했다고 도구가 안전하다고 증명되지는 않으며 계약서를 직접 읽는 일을 대신하지도 않습니다.

개인 정보가 있는 실제 계약서를, 그런 용도로 써도 된다고 허용되지 않은 도구에 붙여 넣지 마십시오.

</details>

## 참고 문헌

- Bengio, Y. (Chair), et al. (2026). *International AI Safety Report 2026*. Research series number DSIT 2026/001. https://internationalaisafetyreport.org/sites/default/files/2026-02/international-ai-safety-report-2026.pdf (accessed 2026-12-22; [archived snapshot](https://web.archive.org/web/20261214225445/https://internationalaisafetyreport.org/sites/default/files/2026-02/international-ai-safety-report-2026.pdf))
  - Supports: 범용 AI의 능력과 한계, "jagged" 능력과 "evaluation gap"에 대한 보고 내용(§1.2, Key information, p. 26, Table 1.4, p. 27), 환각(p. 29), 언어에 따른 성능 차이(§1.2, p. 30).
  - Verified: 2026-12-22, drafting AI agent, against the report PDF.
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press. https://www.deeplearningbook.org/contents/intro.html (accessed 2026-12-22; [archived snapshot](https://web.archive.org/web/20261219123925/https://www.deeplearningbook.org/contents/intro.html))
  - Supports: 형식 규칙으로 다루는 과제, Deep Blue, 직접 입력한 지식 베이스(Ch. 1, p. 2), 머신러닝과 AI 안에서의 딥러닝의 포함 관계(p. 8, Figure 1.4, p. 9), 머신러닝의 예인 로지스틱 회귀와 스팸 필터(p. 3), 가장자리에서 물체의 부분으로 이어지는 계층적 특징(pp. 5–6, Figure 1.2), 신경망 연구의 물결, 퍼셉트론, 생물학적 영감(§1.2.1, p. 13, Figure 1.7), 역전파, 1990년대 중반의 쇠퇴, 2006년부터의 물결(§1.2.1, pp. 17–18).
  - Verified: 2026-12-22, drafting AI agent, against the authors' online edition.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems 25*. https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf
  - Supports: GPU를 사용한 심층 신경망 학습과 저자가 보고한 ILSVRC-2012 top-5 오류율(Abstract, p. 1, Table 2).
  - Verified: 2026-12-22, drafting AI agent, against the proceedings PDF.
- McCarthy, J., Minsky, M. L., Rochester, N., & Shannon, C. E. (2006). A proposal for the Dartmouth summer research project on artificial intelligence, August 31, 1955. *AI Magazine, 27*(4), 12–14. https://doi.org/10.1609/aimag.v27i4.1904 · https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/view/1904
  - Supports: 명칭, 1956년 여름 연구 계획, 추측(p. 12).
  - Verified: 2026-12-22, drafting AI agent, against the publisher PDF, retrieved from the open-access article page.
- Mitchell, T. M. (1997). *Machine Learning*. McGraw-Hill. https://www.cs.cmu.edu/~tom/files/MachineLearningTomMitchell.pdf (accessed 2026-12-22; [archived snapshot](https://web.archive.org/web/20261206080547/https://www.cs.cmu.edu/~tom/files/MachineLearningTomMitchell.pdf))
  - Supports: 경험으로부터의 학습 정의(§1.1, p. 2).
  - Verified: 2026-12-22, drafting AI agent, against the copy on the author's site.
- Tabassi, E. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)* (NIST AI 100-1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-1
  - Supports: AI 시스템의 정의(p. 1).
  - Verified: 2026-12-22, drafting AI agent, against the NIST PDF and DOI record.
- Turing, A. M. (1950). Computing machinery and intelligence. *Mind, LIX*(236), 433–460. https://doi.org/10.1093/mind/LIX.236.433 · [Internet Archive scan of the October 1950 issue](https://archive.org/details/sim_mind_1950-10_59_236) (accessed 2026-12-22)
  - Supports: "Can machines think?"라는 질문을 모방 게임으로 바꾼 것(§1, pp. 433–434).
  - Verified: 2026-12-22, drafting AI agent, against the Internet Archive scan of *Mind* Vol. 59, No. 236 (pp. 433–434); metadata against the DOI record.
- Vaswani, A., Shazeer, N., Parmar, N., et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems 30*. arXiv:1706.03762v7. https://proceedings.neurips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html · https://arxiv.org/abs/1706.03762v7
  - Supports: 어텐션에 바탕을 두고 기계 번역으로 평가한 트랜스포머(Abstract).
  - Verified: 2026-12-22, drafting AI agent, against arXiv v7 and the NeurIPS proceedings PDF.

## 관련 장

- 00-02 기계는 어떻게 학습하는가
- 00-04 AI의 지형

[목차](README.md) · [다음: 00-02 기계는 어떻게 학습하는가 →](02-how-machines-learn.md)
