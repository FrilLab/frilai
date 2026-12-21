# Terminology standard

One glossary serves both languages. Split it into a separate glossary file once it passes about 200 entries.

## Choosing a Korean term

1. Prefer the term established in Korean academic and technical usage.
2. If practitioners overwhelmingly use a transliteration (텐서, 트랜스포머), use it.
3. Record rejected alternatives so they are handled consistently.

No authoritative Korean terminology source has been checked yet, so none is cited. The entries below are proposals.

## First use (per chapter)

| Language | Form | Example |
|---|---|---|
| Korean | 한국어 용어(English term, ABBR) | 합성곱 신경망(convolutional neural network, CNN) |
| English | English term (ABBR) | convolutional neural network (CNN) |

After first use, the abbreviation or short form is fine. Expand every abbreviation at first use, including AI and GPU. Add a new term to the glossary in the pull request that introduces it. IDs are kebab-case English.

## Glossary

† = contested choice. The first option is used in drafts and **awaits maintainer confirmation**. "Defined in" is a chapter ID in [CURRICULUM.md](../CURRICULUM.md).

| ID | English | 한국어 | Abbr. (expansion) | Avoid / alternatives | Defined in | Notes |
|---|---|---|---|---|---|---|
| artificial-intelligence | artificial intelligence | 인공지능 | AI (artificial intelligence) | | 00-01 | |
| machine-learning | machine learning † | 머신러닝 | ML (machine learning) | 기계 학습 (acceptable in formal definitions) | 00-01 | contested |
| deep-learning | deep learning † | 딥러닝 | DL (deep learning) | 심층 학습 | 00-01 | contested |
| neural-network | neural network | 신경망 | NN (neural network) | 뉴럴 네트워크 | 06-01 | |
| loss-function | loss function | 손실 함수 | | 비용 함수 (only when the source says "cost") | 00-02 | |
| gradient | gradient † | 기울기 | | 그래디언트, 경사 | 03-05 | contested |
| gradient-descent | gradient descent | 경사 하강법 | GD (gradient descent) | | 00-03 | |
| stochastic-gradient-descent | stochastic gradient descent | 확률적 경사 하강법 | SGD (stochastic gradient descent) | | 03-11 | |
| learning-rate | learning rate | 학습률 | | 러닝 레이트 | 00-03 | |
| overfitting | overfitting | 과적합 | | 오버피팅 | 05-05 | |
| generalization | generalization | 일반화 | | | 00-02 | |
| tensor | tensor | 텐서 | | | 03-04 | |
| convolutional-neural-network | convolutional neural network | 합성곱 신경망 | CNN (convolutional neural network) | 컨볼루션 신경망 | 07-02 | |
| attention | attention † | 어텐션 | | 주의 집중 (not used) | 09-01 | contested |
| tokenization | tokenization | 토큰화 | | 토크나이징 | 08-02 | |
| byte-pair-encoding | byte pair encoding | 바이트 쌍 인코딩 | BPE (byte pair encoding) | | 08-02 | |
| morpheme | morpheme | 형태소 | | | 08-03 | |
| large-language-model | large language model † | 대규모 언어 모델 | LLM (large language model) | 거대 언어 모델 | 10-07 | contested |
| fine-tuning | fine-tuning † | 미세 조정 | | 파인튜닝 (accepted alternative) | 12-04 | contested |
| low-rank-adaptation | low-rank adaptation | 저랭크 적응 | LoRA (low-rank adaptation) | | 12-06 | |
| retrieval-augmented-generation | retrieval-augmented generation | 검색 증강 생성 | RAG (retrieval-augmented generation) | | 15-03 | |
| inference | inference | 추론 | | | 00-04 | Also means statistical inference; disambiguate in 03-08. |
| graphics-processing-unit | graphics processing unit | 그래픽 처리 장치 | GPU (graphics processing unit) | | 01-03 | |
