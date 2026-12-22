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

After first use, the abbreviation or short form is fine. Expand every abbreviation at first use, including AI and GPU. Add a new term to the glossary in the pull request that introduces it, in the section of the part whose chapter first introduces it. IDs are kebab-case English.

## Glossary

Listed alternatives are recorded as alternatives, not as the preferred term. "Defined in" is a chapter ID in [CURRICULUM.md](../CURRICULUM.md). There is one section per part, so that chapters drafted in parallel change different sections. IDs are unique across all sections. To add the first term of a part, replace "No terms yet." with a table that has the same columns as Part 00.

### Part 00: Orientation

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
| loss-function | loss function | 손실 함수 | | 비용 함수 (only when the source says "cost") | 00-02 | |
| gradient-descent | gradient descent | 경사 하강법 | GD (gradient descent) | | 00-03 | |
| learning-rate | learning rate | 학습률 | | 러닝 레이트 | 00-03 | |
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
| function | function | 함수 | | | 00-02 | Programming sense (00-02); the mathematical sense is defined in 03-01. |
| inference | inference | 추론 | | | 00-04 | Also means statistical inference; disambiguate in 03-08. |
| parameter | parameter | 매개변수 | | 파라미터 | 00-03 | A number that training adjusts. |
| weight | weight | 가중치 | | | 00-03 | |
| bias | bias | 편향 | | 절편 (intercept, for a line) | 00-03 | The added parameter $b$. 편향 also renders social or statistical bias; say which is meant. |
| update-rule | update rule | 갱신 규칙 | | 업데이트 규칙 | 00-03 | |
| finite-difference | finite difference | 유한 차분 | | | 00-03 | |
| fine-tuning | fine-tuning | 미세 조정 | | 파인튜닝 (accepted alternative) | 00-04 | |
| training-from-scratch | training from scratch | 처음부터 학습 | | | 00-04 | |
| pretraining | pretraining | 사전 학습 | | | 00-04 | A model that results is a pretrained model (사전 학습 모델). |
| prerequisite | prerequisite | 선수 지식 | | | 00-05 | |
| evidence-label | evidence label | 근거 라벨 | | | 00-05 | |

### Part 01: Computing and Hardware

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| central-processing-unit | central processing unit | 중앙 처리 장치 | CPU (central processing unit) | | 01-01 | |
| register | register | 레지스터 | | | 01-01 | |
| cache | cache | 캐시 | | | 01-01 | |
| main-memory | main memory | 메인 메모리 | RAM (random access memory) | 주기억장치 | 01-01 | |
| storage | storage | 저장 장치 | | | 01-01 | |
| memory-hierarchy | memory hierarchy | 메모리 계층 | | | 01-01 | |
| instruction | instruction | 명령어 | | | 01-01 | |
| operating-system | operating system | 운영체제 | OS (operating system) | | 01-01 | |
| process | process | 프로세스 | | | 01-01 | |
| core | core | 코어 | | | 01-01 | |
| bit | bit | 비트 | | | 01-02 | |
| byte | byte | 바이트 | | | 01-02 | |
| twos-complement | two's complement | 2의 보수 | | | 01-02 | |
| integer-overflow | overflow | 오버플로 | | | 01-02 | |
| floating-point | floating point | 부동소수점 | | | 01-02 | |
| half-precision | half precision | 반정밀도 | fp16 (16-bit floating point) | | 01-02 | |
| bfloat16 | bfloat16 | bfloat16 | bf16 (bfloat16) | | 01-02 | |
| quantization | quantization | 양자화 | | | 01-02 | |
| parallelism | parallelism | 병렬 처리 | | | 01-03 | |
| multicore | multicore | 멀티코어 | | | 01-03 | |
| thread | thread | 스레드 | | | 01-03 | |
| single-instruction-multiple-data | single instruction, multiple data | 단일 명령 다중 데이터 | SIMD (single instruction, multiple data) | | 01-03 | |
| neural-processing-unit | neural processing unit | 신경망 처리 장치 | NPU (neural processing unit) | | 01-03 | |
| accelerator | accelerator | 가속기 | | | 01-03 | |
| speedup | speedup | 속도 향상비 | | | 01-03 | |
| amdahls-law | Amdahl's law | 암달의 법칙 | | | 01-03 | |
| graphics-processing-unit | graphics processing unit | 그래픽 처리 장치 | GPU (graphics processing unit) | | 01-03 | |
| latency | latency | 지연 시간 | | | 01-04 | |
| bandwidth | bandwidth | 대역폭 | | | 01-04 | |
| floating-point-operation | floating-point operation | 부동소수점 연산 | FLOP (floating-point operation) | | 01-04 | |
| arithmetic-intensity | arithmetic intensity | 연산 강도 | | 산술 강도 | 01-04 | |
| memory-bound | memory-bound | 메모리 바운드 | | | 01-04 | |
| compute-bound | compute-bound | 연산 바운드 | | | 01-04 | |
| roofline-model | roofline model | 루프라인 모델 | | | 01-04 | |
| shell | shell | 셸 | | 쉘 | 01-05 | |
| command | command | 명령 | | | 01-05 | |
| file-system | file system | 파일 시스템 | | | 01-05 | |
| directory | directory | 디렉터리 | | 디렉토리; 폴더 (folder, also used) | 01-05 | |
| path | path | 경로 | | | 01-05 | |
| absolute-path | absolute path | 절대 경로 | | | 01-05 | |
| relative-path | relative path | 상대 경로 | | | 01-05 | |
| working-directory | working directory | 작업 디렉터리 | | | 01-05 | |
| redirection | redirection | 리디렉션 | | | 01-05 | |
| pipe | pipe | 파이프 | | | 01-05 | |
| environment-variable | environment variable | 환경 변수 | | | 01-05 | |
| version-control | version control | 버전 관리 | | | 01-06 | |
| repository | repository | 저장소 | | 리포지토리 | 01-06 | |
| commit | commit | 커밋 | | | 01-06 | |
| working-tree | working tree | 작업 트리 | | | 01-06 | |
| staging-area | staging area | 스테이징 영역 | | | 01-06 | |
| branch | branch | 브랜치 | | | 01-06 | |

### Part 02: Programming Fundamentals

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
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
| set | set | 집합 | | 세트 | 02-02 | Python type (02-02); mathematical sense in 03-01. |
| comprehension | comprehension | 컴프리헨션 | | 내포 | 02-02 |  |
| mutability | mutability | 가변성 | |  | 02-02 | mutable 가변, immutable 불변. |
| shallow-copy | shallow copy | 얕은 복사 | |  | 02-02 | Contrast: deep copy, 깊은 복사. |
| module | module | 모듈 |  |  | 02-03 |  |
| package | package | 패키지 |  | 꾸러미 | 02-03 | Import package or distribution package; say which. |
| virtual-environment | virtual environment | 가상 환경 | venv (virtual environment) |  | 02-03 |  |
| version-pinning | version pinning | 버전 고정 |  |  | 02-03 |  |
| checksum | checksum | 체크섬 |  | 해시 (hash) | 02-03 | Also called a hash. |
| algorithm | algorithm | 알고리즘 |  |  | 02-04 |  |
| time-complexity | time complexity | 시간 복잡도 |  |  | 02-04 |  |
| big-o-notation | big-O notation | 빅오 표기법 |  | 대문자 O 표기법 | 02-04 |  |
| linear-search | linear search | 선형 탐색 |  | 순차 탐색 | 02-04 |  |
| binary-search | binary search | 이진 탐색 |  | 이분 탐색 | 02-04 |  |
| recursion | recursion | 재귀 |  |  | 02-04 |  |
| hash-function | hash function | 해시 함수 |  |  | 02-04 |  |
| hash-table | hash table | 해시 테이블 |  | 해시 표 | 02-04 |  |
| array | array | 배열 | ndarray (N-dimensional array) |  | 02-05 | NumPy sense. |
| shape | shape | 모양 |  | 형상 | 02-05 |  |
| axis | axis | 축 |  |  | 02-05 |  |
| data-type | data type | 데이터 자료형 | dtype (data type) | 데이터 타입 | 02-05 | NumPy sense; 자료형 for Python types (02-01). |
| view | view | 뷰 |  |  | 02-05 | Array sharing data. |
| reduction | reduction | 축약 |  | 리덕션 | 02-05 |  |
| broadcasting | broadcasting | 브로드캐스팅 |  |  | 02-05 |  |
| vectorization | vectorization | 벡터화 |  |  | 02-05 |  |
| bug | bug | 버그 | | 오류 (the wider word) | 02-06 | |
| exception | exception | 예외 | | | 02-06 | Programming sense. |
| traceback | traceback | 트레이스백 | | 역추적 | 02-06 | |
| debugger | debugger | 디버거 | | | 02-06 | |
| breakpoint | breakpoint | 중단점 | | 브레이크포인트 | 02-06 | |
| assertion | assertion | 단언 | | 어서션 | 02-06 | The `assert` statement is 단언문 or `assert` 문. |
| unit-test | unit test | 단위 테스트 | | 유닛 테스트 | 02-06 | |
| test-case | test case | 테스트 케이스 | | | 02-06 | |
| text-file | text file | 텍스트 파일 | | | 02-07 | |
| binary-file | binary file | 이진 파일 | | 바이너리 파일 | 02-07 | |
| code-point | code point | 코드 포인트 | | 코드점 | 02-07 | |
| character-encoding | character encoding | 문자 인코딩 | | 부호화 | 02-07 | |
| utf-8 | UTF-8 | UTF-8 | UTF (Unicode Transformation Format) | | 02-07 | |
| csv | comma-separated values | CSV | CSV (comma-separated values) | | 02-07 | |
| json | JavaScript Object Notation | JSON | JSON (JavaScript Object Notation) | | 02-07 | |
| unicode-normalization | Unicode normalization | 유니코드 정규화 | | | 02-07 | NFC composed, NFD decomposed. Distinct from scaling data, also called 정규화. |
| profiling | profiling | 프로파일링 | | | 02-08 | |
| bottleneck | bottleneck | 병목 | | | 02-08 | |
| peak-memory | peak memory | 최대 메모리 사용량 | | 피크 메모리 | 02-08 | |
| generator-expression | generator expression | 제너레이터 표현식 | | 생성기 표현식 | 02-08 | |
| seed | seed | 시드 | | 씨앗값 | 02-08 | Starting value of a random number generator. |

### Part 03: Mathematics for AI

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| stochastic-gradient-descent | stochastic gradient descent | 확률적 경사 하강법 | SGD (stochastic gradient descent) | | 03-11 | |
| element | element | 원소 | | | 03-01 | Member of a set. |
| domain | domain | 정의역 | | | 03-01 | |
| codomain | codomain | 공역 | | | 03-01 | The range (치역) is the set of outputs that occur. |
| logarithm | logarithm | 로그 | | 대수 | 03-01 | |
| scalar | scalar | 스칼라 | | | 03-02 | |
| vector | vector | 벡터 | | | 03-02 | |
| matrix | matrix | 행렬 | | 매트릭스 | 03-02 | |
| transpose | transpose | 전치 | | | 03-02 | |
| dot-product | dot product | 내적 | | 점곱, 스칼라곱 (스칼라 곱 here means multiplying by a scalar) | 03-02 | 내적 also renders the more general "inner product". |
| norm | norm | 노름 | | 놈 | 03-02 | |
| matrix-multiplication | matrix multiplication | 행렬 곱셈 | | | 03-02 | Not the elementwise product (원소별 곱). |
| stochastic-gradient-descent | stochastic gradient descent | 확률적 경사 하강법 | SGD (stochastic gradient descent) | | 03-11 | |
| linear-combination | linear combination | 선형 결합 | | 일차 결합 | 03-03 | |
| linear-independence | linear independence | 선형 독립 | | 일차 독립 | 03-03 | |
| matrix-rank | rank | 랭크 | | 계수 (also means coefficient) | 03-03 | Matrix sense. Not the order of a tensor. |
| projection | projection | 사영 | | 투영 | 03-03 | Orthogonal projection is 직교 사영. |
| residual | residual | 잔차 | | | 03-03 | |
| least-squares | least squares | 최소제곱법 | | 최소자승법 | 03-03 | |
| eigenvalue | eigenvalue | 고윳값 | | 고유치 | 03-03 | |
| eigenvector | eigenvector | 고유벡터 | | | 03-03 | |
| orthogonal-matrix | orthogonal matrix | 직교행렬 | | | 03-03 | |
| singular-value-decomposition | singular value decomposition | 특잇값 분해 | SVD (singular value decomposition) | | 03-03 | |
| singular-value | singular value | 특잇값 | | 특이값 | 03-03 | |
| tensor | tensor | 텐서 | | | 03-04 | |
| tensor-order | order (of a tensor) | 차수 | | 랭크 (not used for this) | 03-04 | The number of axes. |
| contraction | contraction | 축약 | | | 03-04 | |
| einstein-summation | Einstein summation notation | 아인슈타인 합 표기 | einsum (Einstein summation) | | 03-04 | |
| derivative | derivative | 도함수 | | 미분 (differentiation) | 03-05 | |
| partial-derivative | partial derivative | 편도함수 | | 편미분 (partial differentiation) | 03-05 | |
| chain-rule | chain rule | 연쇄 법칙 | | | 03-05 | |
| underflow | underflow | 언더플로 | | | 03-10 | Floating-point sense. Overflow of integers is integer-overflow. |
| softmax | softmax | 소프트맥스 | | | 03-10 | |
| log-sum-exp | log-sum-exp | log-sum-exp | | | 03-10 | |
| condition-number | condition number | 조건수 | | | 03-10 | ill-conditioned 나쁜 조건. |
| numerical-stability | numerical stability | 수치 안정성 | | | 03-10 | |
| truncation-error | truncation error | 절단 오차 | | | 03-10 | |
| rounding-error | rounding error | 반올림 오차 | | 마무리 오차 | 03-10 | |
| convex-function | convex function | 볼록 함수 | | | 03-11 | convexity 볼록성. |
| smoothness | smoothness | 매끄러움 | | 평활성 | 03-11 | L-smooth: Lipschitz gradient. |
| strong-convexity | strong convexity | 강볼록성 | | 강한 볼록성 | 03-11 | |
| convergence | convergence | 수렴 | | | 03-11 | diverge 발산. |
| minibatch | minibatch | 미니배치 | | | 03-11 | |
| momentum | momentum | 모멘텀 | | 관성 | 03-11 | |
| jacobian | Jacobian | 야코비 행렬 | | 자코비안 | 03-06 | Matrix of first partial derivatives. |
| hessian | Hessian | 헤세 행렬 | | 헤시안 | 03-06 | Matrix of second partial derivatives. |
| taylor-approximation | Taylor approximation | 테일러 근사 | | | 03-06 | |
| random-variable | random variable | 확률 변수 | | 랜덤 변수 | 03-07 | |
| probability-distribution | probability distribution | 확률 분포 | | | 03-07 | |
| conditional-probability | conditional probability | 조건부 확률 | | | 03-07 | |
| independence | independence | 독립 | | | 03-07 | Of events or random variables. Not linear independence (선형 독립, 03-03). |
| bayes-rule | Bayes' rule | 베이즈 정리 | | 베이즈 규칙 | 03-07 | Also "Bayes' theorem". |
| base-rate | base rate | 기저율 | | 기본 비율 | 03-07 | |
| expected-value | expected value | 기댓값 | | 기대치 | 03-07 | |
| variance | variance | 분산 | | | 03-07 | |
| population | population | 모집단 | | | 03-08 | |
| statistical-sample | sample | 표본 | | 샘플 | 03-08 | The observed part of a population. One item is an example (예시). |
| estimator | estimator | 추정량 | | | 03-08 | The value for one sample is the estimate (추정값). |
| standard-error | standard error | 표준 오차 | | | 03-08 | |
| likelihood | likelihood | 가능도 | | 우도 | 03-08 | |
| maximum-likelihood-estimation | maximum likelihood estimation | 최대 가능도 추정 | MLE (maximum likelihood estimation) | 최대우도추정 | 03-08 | |
| confidence-interval | confidence interval | 신뢰 구간 | | | 03-08 | |
| null-hypothesis | null hypothesis | 귀무가설 | | 영가설 | 03-08 | |
| p-value | p-value | p값 | | 유의 확률 | 03-08 | |
| bootstrap | bootstrap | 부트스트랩 | | | 03-08 | |

### Part 04: Data and Datasets

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| dataset | dataset | 데이터셋 | | 데이터 집합 | 04-01 |  |
| population | population | 모집단 | |  | 04-01 | Statistics sense. |
| sample | sample | 표본 | | 샘플 | 04-01 | Statistics sense: the part collected. For one data point the book says example, 예시. |
| sampling-frame | sampling frame | 표집틀 | | 표본 추출틀 | 04-01 |  |
| sampling-bias | sampling bias | 표집 편향 | |  | 04-01 |  |
| simple-random-sample | simple random sample | 단순 무작위 표본 | |  | 04-01 |  |
| stratified-sample | stratified sample | 층화 표본 | |  | 04-01 |  |
| personal-data | personal data | 개인정보 | |  | 04-01 | Laws use their own definitions; PIPA's English term is personal information. |
| consent | consent | 동의 | |  | 04-01 |  |
| license | license | 라이선스 | | 이용허락 | 04-01 |  |
| data-cleaning | data cleaning | 데이터 정제 | | 데이터 클리닝 | 04-02 |  |
| missing-value | missing value | 결측값 | | 누락값 | 04-02 |  |
| outlier | outlier | 이상값 | | 이상치, 특이값 | 04-02 |  |
| duplicate-group | duplicate group | 중복 그룹 | |  | 04-02 |  |

### Part 05: Classical Machine Learning

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| logistic-regression | logistic regression | 로지스틱 회귀 | | | 05-03 | |
| overfitting | overfitting | 과적합 | | 오버피팅 | 05-05 | |

### Part 06: Deep Learning Foundations

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| perceptron | perceptron | 퍼셉트론 | | | 06-01 | |
| backpropagation | back-propagation | 역전파 | | | 06-02 | |
| neural-network | neural network | 신경망 | NN (neural network) | 뉴럴 네트워크 | 06-01 | |

### Part 07: Computer Vision

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| convolutional-neural-network | convolutional neural network | 합성곱 신경망 | CNN (convolutional neural network) | 컨볼루션 신경망 | 07-02 | |

### Part 08: Natural Language Processing

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| tokenization | tokenization | 토큰화 | | 토크나이징 | 08-02 | |
| byte-pair-encoding | byte pair encoding | 바이트 쌍 인코딩 | BPE (byte pair encoding) | | 08-02 | |
| morpheme | morpheme | 형태소 | | | 08-03 | |

### Part 09: Attention and Transformers

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| transformer | Transformer | 트랜스포머 | | 변환기 (not used) | 09-04 | |
| attention | attention | 어텐션 | | 주의 집중 (not used) | 09-01 | |

### Part 10: Language Models

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| large-language-model | large language model | 대규모 언어 모델 | LLM (large language model) | 거대 언어 모델 | 10-07 | |

### Part 11: Generative Models

No terms yet.

### Part 12: Model Training

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| low-rank-adaptation | low-rank adaptation | 저랭크 적응 | LoRA (low-rank adaptation) | | 12-06 | |

### Part 13: Reinforcement Learning

No terms yet.

### Part 14: Inference and AI Systems

No terms yet.

### Part 15: Applications and Deployment

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| retrieval-augmented-generation | retrieval-augmented generation | 검색 증강 생성 | RAG (retrieval-augmented generation) | | 15-03 | |

### Part 16: Evaluation, Safety and Responsible AI

No terms yet.

### Part 17: Research Methodology

No terms yet.

### Part 18: Capstone Projects

No terms yet.
