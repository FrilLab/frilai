# Terminology standard

One glossary serves both languages. Split it into a separate glossary file once it passes about 200 entries.

## Choosing a Korean term

1. Prefer the term established in Korean academic and technical usage.
2. If practitioners overwhelmingly use a transliteration (텐서, 트랜스포머), use it.
3. Record rejected alternatives so they are handled consistently.

No authoritative Korean terminology source has been checked yet, so none is cited.

## First use (per chapter)

| Language | Form | Example |
|---|---|---|
| Korean | 한국어 용어(English term, ABBR) | 합성곱 신경망(convolutional neural network, CNN) |
| English | English term (ABBR) | convolutional neural network (CNN) |

After first use, the abbreviation or short form is fine. Expand every abbreviation at first use, including AI and GPU. Add a new term to the glossary in the pull request that introduces it. IDs are kebab-case English.

## Glossary

Listed alternatives are recorded as alternatives, not as the preferred term. "Defined in" is a chapter ID in [CURRICULUM.md](../CURRICULUM.md).

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| artificial-intelligence | artificial intelligence | 인공지능 | AI (artificial intelligence) | | 00-01 | |
| machine-learning | machine learning | 머신러닝 | ML (machine learning) | 기계 학습 (acceptable in formal definitions) | 00-01 | |
| deep-learning | deep learning | 딥러닝 | DL (deep learning) | 심층 학습 | 00-01 | |
| ai-system | AI system | AI 시스템 | | 인공지능 시스템 | 00-01 | |
| model | model | 모델 | | 모형 | 00-01 | |
| training | training | 학습 | | 훈련 | 00-01 | 학습 also renders "learning"; add the English at first use when the difference matters. |
| general-purpose-ai | general-purpose AI | 범용 AI | | 범용 인공지능 (easily confused with AGI) | 00-01 | |
| hallucination | hallucination | 환각 | | | 00-01 | |
| benchmark | benchmark | 벤치마크 | | | 00-01 | |
| knowledge-base | knowledge base | 지식 베이스 | | | 00-01 | |
| logistic-regression | logistic regression | 로지스틱 회귀 | | | 05-03 | |
| perceptron | perceptron | 퍼셉트론 | | | 06-01 | |
| backpropagation | back-propagation | 역전파 | | | 06-02 | |
| transformer | Transformer | 트랜스포머 | | 변환기 (not used) | 09-04 | |
| neural-network | neural network | 신경망 | NN (neural network) | 뉴럴 네트워크 | 06-01 | |
| loss-function | loss function | 손실 함수 | | 비용 함수 (only when the source says "cost") | 00-02 | |
| gradient | gradient | 기울기 | | 그래디언트, 경사 | 03-05 | |
| gradient-descent | gradient descent | 경사 하강법 | GD (gradient descent) | | 00-03 | |
| stochastic-gradient-descent | stochastic gradient descent | 확률적 경사 하강법 | SGD (stochastic gradient descent) | | 03-11 | |
| learning-rate | learning rate | 학습률 | | 러닝 레이트 | 00-03 | |
| parameter | parameter | 매개변수 | | 파라미터 | 00-03 | A number that training adjusts. |
| weight | weight | 가중치 | | | 00-03 | |
| bias | bias | 편향 | | 절편 (intercept, for a line) | 00-03 | The added parameter $b$. 편향 also renders social or statistical bias; say which is meant. |
| update-rule | update rule | 갱신 규칙 | | 업데이트 규칙 | 00-03 | |
| finite-difference | finite difference | 유한 차분 | | | 00-03 | |
| overfitting | overfitting | 과적합 | | 오버피팅 | 05-05 | |
| generalization | generalization | 일반화 | | | 00-02 | |
| example | example | 예시 | | 샘플, 예제 (예제 also means an exercise) | 00-02 | |
| label | label | 레이블 | | 라벨, 정답 | 00-02 | Also "response" in statistics. 라벨 is used for evidence labels. |
| prediction | prediction | 예측 | | | 00-02 | |
| constant-predictor | constant predictor | 상수 예측기 | | | 00-02 | |
| training-data | training data | 학습 데이터 | | 훈련 데이터 | 00-02 | |
| held-out-data | held-out data | 평가용 데이터 | | 홀드아웃 데이터 | 00-02 | Examples not used to choose the model. Distinct from 검증 데이터 (validation data: used to compare settings or models while developing) and 테스트 데이터 (test data: set aside for the final evaluation). |
| mean-squared-error | mean squared error | 평균 제곱 오차 | MSE (mean squared error) | | 00-02 | |
| baseline | baseline | 기준 모델 | | 베이스라인 | 00-02 | |
| interpreter | interpreter | 인터프리터 | | 해석기 | 00-02 | |
| terminal | terminal | 터미널 | | | 00-02 | |
| script | script | 스크립트 | | | 00-02 | |
| loop | loop | 반복문 | | 루프 | 00-02 | |
| function | function | 함수 | | | 00-02 | Programming sense. |
| tensor | tensor | 텐서 | | | 03-04 | |
| convolutional-neural-network | convolutional neural network | 합성곱 신경망 | CNN (convolutional neural network) | 컨볼루션 신경망 | 07-02 | |
| attention | attention | 어텐션 | | 주의 집중 (not used) | 09-01 | |
| tokenization | tokenization | 토큰화 | | 토크나이징 | 08-02 | |
| byte-pair-encoding | byte pair encoding | 바이트 쌍 인코딩 | BPE (byte pair encoding) | | 08-02 | |
| morpheme | morpheme | 형태소 | | | 08-03 | |
| large-language-model | large language model | 대규모 언어 모델 | LLM (large language model) | 거대 언어 모델 | 10-07 | |
| fine-tuning | fine-tuning | 미세 조정 | | 파인튜닝 (accepted alternative) | 12-04 | |
| low-rank-adaptation | low-rank adaptation | 저랭크 적응 | LoRA (low-rank adaptation) | | 12-06 | |
| retrieval-augmented-generation | retrieval-augmented generation | 검색 증강 생성 | RAG (retrieval-augmented generation) | | 15-03 | |
| inference | inference | 추론 | | | 00-04 | Also means statistical inference; disambiguate in 03-08. |
| graphics-processing-unit | graphics processing unit | 그래픽 처리 장치 | GPU (graphics processing unit) | | 01-03 | |
| value | value | 값 | |  | 02-01 |  |
| type | type | 자료형 | | 타입, 데이터 타입 | 02-01 | Programming sense. |
| variable | variable | 변수 | |  | 02-01 |  |
| expression | expression | 표현식 | | 식 | 02-01 |  |
| statement | statement | 문 | | 문장 | 02-01 | Programming sense. |
| condition | condition | 조건 | |  | 02-01 |  |
| argument | argument | 인자 | | 전달인자 | 02-01 | A function parameter is also 매개변수; say which meaning of parameter is used. |
| return-value | return value | 반환값 | | 리턴값 | 02-01 |  |
| list | list | 리스트 | | 목록 | 02-02 | Python data type. |
| index | index | 인덱스 | | 색인 | 02-02 | Position in a sequence. |
| slice | slice | 슬라이스 | |  | 02-02 |  |
| tuple | tuple | 튜플 | |  | 02-02 |  |
| dictionary | dictionary | 딕셔너리 | | 사전 | 02-02 |  |
| key | key | 키 | |  | 02-02 | Dictionary sense. |
| set | set | 집합 | | 세트 | 02-02 |  |
| comprehension | comprehension | 컴프리헨션 | | 내포 | 02-02 |  |
| mutability | mutability | 가변성 | |  | 02-02 | mutable 가변, immutable 불변. |
| shallow-copy | shallow copy | 얕은 복사 | |  | 02-02 | Contrast: deep copy, 깊은 복사. |
