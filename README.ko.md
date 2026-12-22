# FrilAI

[English](README.md) · **한국어**

FrilAI는 AI 모델을 직접 이해하고, 구현하고, 학습시키고, 평가하고, 최적화하고, 배포하는 방법을 가르치는 무료 이중 언어(한국어/영어) 커뮤니티 교과서입니다.

> [!NOTE]
> **현재 상태: Phase 1(파일럿).** 커리큘럼과 집필 기준이 마련되어 있습니다. 00-01장, 00-02장, 00-03장은 초안이며, 00-02장의 코드는 macOS에서만 검증했고 00-03장의 코드는 아직 검증하지 않았습니다. 다른 장은 아직 작성되지 않았습니다.

## 원칙

| 원칙 | 의미 |
|---|---|
| 기본 원리부터 | 프레임워크를 쓰기 전에 Python 표준 라이브러리와 NumPy로 직접 만듭니다. |
| 일반 소비자용 하드웨어에서 실행 | CPU 졸업 경로(초보자 기본 권장 경로)와 언어 모델 경로는 CPU만 있는 컴퓨터를 기준으로 합니다. 더 큰 규모의 작업은 명시적인 확장 과정입니다. |
| 정직한 근거 | 주장에는 출처나 라벨을 붙이고, 측정 결과에는 측정 방법을 기록합니다. |
| 처음부터 평가 | 첫 번째 학습 모델부터 기준 모델(baseline)과 평가용으로 따로 둔 데이터(held-out data)를 사용합니다. |
| 대등한 두 언어 | 한국어판과 영어판은 학습 목표, 코드, 수식, 연습 문제, 결론이 같습니다. |
| 책임 있는 접근이 기본 | 라이선스, 개인정보, 편향, 안전은 해당 문제가 생기는 곳에서 다룹니다. |

## 여기서 시작하기

| 하고 싶은 일 | 이동할 곳 |
|---|---|
| 영어로 읽기 | [English contents](en/README.md) |
| 한국어로 읽기 | [한국어 목차](ko/README.md) |
| 모든 부, 장, 선수 지식 보기 | [커리큘럼](CURRICULUM.md) |
| 앞으로의 계획 보기 | [로드맵](ROADMAP.md) |
| 기여하기 | [기여 안내](CONTRIBUTING.md) |
| AI 도구를 사용해 기여하기 | [AI 기여자 규칙](AGENTS.md) |

## 기준 문서

| 기준 | 다루는 내용 |
|---|---|
| [편집](standards/EDITORIAL.md) | 문체, 근거 라벨, 수식, 코드, 접근성 |
| [용어](standards/TERMINOLOGY.md) | 이중 언어 용어집과 첫 사용 규칙 |
| [참고 문헌](standards/REFERENCES.md) | 출처와 인용 확인 |
| [재현성](standards/REPRODUCIBILITY.md) | 실행 환경, 검증 기록, 마일스톤 |
| [리뷰](standards/REVIEW.md) | 승인 게이트와 심각도 |
| [장 템플릿](standards/CHAPTER_TEMPLATE.md) | 두 언어의 장 구성 |

## 라이선스

| 대상 | 라이선스 |
|---|---|
| 코드(Markdown 펜스 코드 블록 안의 코드 포함, Mermaid 다이어그램 제외) | MIT([LICENSE](LICENSE)) |
| 본문, 그림, 다이어그램(Mermaid 다이어그램 포함) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

제3자 자료에는 해당 자료에 명시된 라이선스가 적용됩니다. CC BY 4.0 콘텐츠의 권장 저작자 표시 문구는 다음과 같습니다.

> "FrilAI" by FrilLab and contributors, https://github.com/FrilLab/frilai, licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: <none, or describe them>.
