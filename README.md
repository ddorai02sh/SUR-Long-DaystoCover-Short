![SUR × DTC — From signal to execution](assets/hero.svg)

# SUR Long · Days-to-Cover Short
### 좋은 신호를, 거래 가능한 포트폴리오로

**서강대학교 퀀트투자학회 QUANTIFI 3팀 공동 연구 · 장서현의 포트폴리오 정리본**

EPS 전망 수정과 공매도 커버일수로 종목을 고르고, 위험과 거래대금으로 비중을 조정한 한국 주식 롱숏 연구입니다. 이 저장소는 **어떤 신호를 썼는가**뿐 아니라 **성과와 실행 가능성 사이에서 무엇을 선택했는가**를 보여줍니다.

[전략 보고서 · PDF](reports/Strategy_Report.pdf) · [최종 발표자료 · PDF](reports/Final_Presentation.pdf)

<table>
<tr>
<td width="50%" align="center"><strong>전략 보고서</strong> · 26쪽<br/><br/><a href="reports/Strategy_Report.pdf"><img src="assets/strategy_report_preview.png" height="240" alt="전략 보고서 표지 — 클릭하면 PDF가 열립니다"/></a></td>
<td width="50%" align="center"><strong>최종 발표자료</strong> · 33쪽<br/><br/><a href="reports/Final_Presentation.pdf"><img src="assets/final_presentation_preview.png" height="240" alt="최종 발표자료 표지 — 클릭하면 PDF가 열립니다"/></a></td>
</tr>
</table>

<sub>표지 또는 제목을 누르면 PDF가 열립니다. 두 자료는 제공된 최종본이며 파일명만 정리했습니다.</sub>

> Historical research, not live trading. 성과는 비용 후 **목표 비중 전량 체결** 가정이며, 체결 가능성은 ADV 기반의 별도 추정입니다. 사후 검증을 독립 OOS 성과로 제시하지 않습니다.

## The research question

**Can a signal remain useful after portfolio risk and trading capacity are taken seriously?**

A monthly Korean equity long–short strategy combines unusually strong earnings revisions (SUR) with high days-to-cover (DTC). The final portfolio blends covariance-based weights and square-root traded-value weights. The research examines the trade-off between historical risk-adjusted returns and executable order size, then checks whether stock selection still matters under the final weighting rule.

## 01. 왜 이 연구를 했는가

최소분산 비중이 거래가 적은 종목에 집중되면, 좋은 백테스트가 곧 운용 가능한 전략이라는 결론으로 이어지지 않습니다. 본 연구는 신호 선택, 비중 산정, 실행 가능성을 서로 다른 문제로 나눠 검토했습니다.

| 질문 | 접근 |
|---|---|
| 무엇을 살 것인가? | 평소보다 이례적인 EPS 전망 상향을 SUR로 측정 |
| 무엇을 팔 것인가? | 거래 규모에 비해 누적된 공매도 포지션을 DTC로 측정 |
| 얼마나 담을 것인가? | LW 상관·EWMA 변동성 기반 비중과 제곱근 ADV 비중을 혼합 |
| 실제로 거래할 수 있는가? | 자금 규모별 5일 주문 소화 가능 금액을 별도로 추정 |
| 결국 비중만 잘 고른 것 아닌가? | 동일 비중 규칙을 적용한 특성 매칭 대조군과 비교 |

![신호·비중·실행을 구분한 전략 구조](assets/strategy_map.svg)

## 02. 전략의 핵심 규칙

| 구분 | 최종 v8 |
|---|---|
| 롱 | 보통주 시총 상위 30% 중 SUR 상위 10% |
| SUR | EPS 전망 1개월 변화율 ÷ 자기 과거 12개월 변화율 표준편차 |
| 숏 | 당시 KOSPI200 중 DTC 상위 10%, 과열·롱 종목 제외 |
| DTC | 3거래일 지연한 공매도 잔고비율 ÷ 21일 평균 거래 회전율 |
| 교체 | 월별 리밸런싱, 기존 보유 종목에 2배 순위 밴드 |
| 위험 추정 | 252일 LW 상관 × 반감 20거래일 EWMA 변동성 |
| 비중 | MV 기반 비중 + √ADV21 비중. 거래대금 혼합계수 롱 0.65·숏 0.70 |
| 집중 관리 | 숏 업종당 최대 3종목, 양쪽 업종 비중 30% 목표 상한 |
| 노출 | 진입 시 롱 100%·숏 100%. 공매도 금지 기간에는 롱 100%만 |
| 손절·비용 | 숏 종가 +30% 도달 후 다음 종가 환매. 편도 25bp·대차 연 3%·CD91 리베이트 |

숏 유니버스에 KOSDAQ150 편입 조건은 사용하지 않습니다. 역공분산 해를 음수 절단·재정규화하는 구현은 엄밀한 제약 QP와 다르며, 후보 업종 수가 부족하면 업종 비중 상한을 완화합니다. [산식과 구현 상세 →](docs/STRATEGY.md)

## 03. 성과: 최종안은 Sharpe 최대안이 아니다

보유 2017년 1월~2026년 8월 **116개월**. 숏 운용 86개월, 롱만 보유한 30개월을 포함합니다.

| 같은 신호, 다른 비중 | CAGR | Sharpe | 연 변동성 | 월간 MDD |
|---|---:|---:|---:|---:|
| 동일가중 기반 | 21.66% | 1.082 | 17.60% | −20.12% |
| 최소분산 기반 | 23.61% | **1.476** | **13.58%** | **−11.21%** |
| **최종 거래대금 혼합** | **26.81%** | **1.254** | 18.70% | −18.92% |

Sharpe는 CD91 차감, 수익률은 현금배당 포함·모형 비용 후입니다. MDD는 초기 NAV=1을 포함한 월간 관측치 기준입니다. 기존 집계 코드의 첫 월말 기준으로는 최소분산 MDD가 −11.02%이며, 원래 CSV를 수정하지 않고 두 정의를 구분했습니다.

![비중별 누적 성과와 낙폭](assets/performance.svg)

벤치마크는 구성종목·시가총액·배당 포함 가격으로 **재구성한 KOSPI200 TR 대용치**이며 공식 TR 지수가 아닙니다. 구성 이력·가중 방식의 차이가 있을 수 있습니다. 회색 구간은 공매도 금지로 롱만 보유한 월입니다.

**해석:** 최종안은 최소분산 단독보다 Sharpe가 낮습니다. 대신 거래대금을 반영했을 때의 주문 소화 가능성과 성과 간 절충을 택했습니다. CAGR 상승만으로 모든 면에서 개선됐다고 주장하지 않습니다.

## 04. 실행 가능성: 5일 안에 주문을 소화할 수 있는가

가정은 **롱·숏 각 1,000억원**, **21일 평균 일거래대금의 10% 한도**, **최대 5거래일**입니다.

| 과거 저장 체결 추정 결과 | 전체 | 롱 | 숏 |
|---|---:|---:|---:|
| MV 비교 전략 | 50.7% | 49.4% | 54.7% |
| **최종 혼합 전략** | **81.0%** | **81.2%** | **80.2%** |

![운용 규모별 체결 가능성](assets/capacity.svg)

이 수치는 **전 기간 주문 금액 가중 추정치**입니다. 모든 달에 80%를 넘는다는 뜻이 아닙니다. 최종 혼합도 월별 전체 추정치가 80% 미만인 달이 약 39.7%였습니다. 실제 호가, 시장 충격, 대차 물량 및 미체결 손익은 반영하지 않았습니다. 체결 추정 표는 과거 v7/v8 저장 결과이고, 이를 성과표의 실현 수익으로 바꿔 제시하지 않습니다.

## 05. 비중을 바꿔도 팩터 선택에 의미가 있는가

업종·규모·유동성이 유사한 종목으로 신호를 치환하고 **동일한 비중 규칙**을 적용한 대조군을 검토했습니다.

| 최종 비중을 유지한 비교 | 실제 / 대조군 중앙값 Sharpe |
|---|---:|
| 실제 SUR·DTC 선택 | **1.254** |
| SUR만 치환 | 0.786 |
| DTC만 치환 | 0.863 |
| 양쪽 모두 치환 | 0.280 |

![매칭 대조군과 실제 전략의 비교](assets/attribution.svg)

비교별 200회, 전체 7개 비교 유형의 집계 결과를 포함했습니다. 표본 내에서는 비중 규칙만으로 설명되지 않는 선별 효과가 관찰됐습니다. 다만 매칭이 업종 총비중·베타까지 같게 만드는 것은 아니며 **사후 검증이지 독립 OOS나 인과적 알파 분해는 아닙니다.** 최근 신호월 2022년 이후 DTC 비교는 HAC t≈1.43, p≈0.153으로 근거가 약해집니다. [검증 설계와 반례 →](docs/VALIDATION.md)

## 06. 노출과 리스크

![진입 노출과 월말 노출](assets/exposure.svg)

달러 중립은 진입 시점의 금액 기준입니다. 가격 변화·손절 뒤에도 노출이 고정된다는 뜻은 아니며, 시장 베타 중립도 보장하지 않습니다. 금지 기간은 롱만 보유하므로 전체 성과에는 방향성 노출도 들어 있습니다.

남은 과제는 규칙 고정 후 미관측 기간 검증, 시점 일치 업종 자료, 종목별 대차비용·리콜·주문 자료, 미체결을 반영한 손익 모형입니다. [전체 한계 →](docs/LIMITATIONS.md)

## 07. 직접 확인하기

### 원천 데이터 없이: 결과 검토

```bash
python -m unittest discover -s tests -v
python review.py
python -m pip install -r requirements-review.txt
python scripts/build_figures.py
```

[결과 검토 노트북](notebooks/01_research_review.ipynb)은 포함된 집계 CSV에서 표와 그림을 읽습니다. **저장 결과를 검토하는 실행이지 전략을 새로 백테스트한 것이 아닙니다.**

### 권한 있는 데이터로: 전체 엔진 실행

```bash
python -m pip install -r requirements.txt
python run_backtest.py --check-data
python run_backtest.py
```

필요한 입력 15개를 `3_processed_data/`에 준비해야 합니다. [데이터 안내](docs/DATA.md) · [전체 실행 노트북](notebooks/02_backtest_with_licensed_data.ipynb) · [재현 범위](docs/REPRODUCIBILITY.md)

## 08. 보고서와 연구 기록

| 자료 | 내용 |
|---|---|
| [전략 보고서 · PDF](reports/Strategy_Report.pdf) | 제공된 한국어 최종 전략 보고서 26쪽. 내용·연락처는 원본 유지 |
| [최종 발표자료 · PDF](reports/Final_Presentation.pdf) | 제공된 한국어 최종 발표자료 33쪽. PPT의 PDF 버전 |
| [Research brief · PDF](reports/research_brief.pdf) | 이 저장소의 수치·그림·검증 범위를 요약한 새 연구 노트 |
| [기존 팀 보고서 · English archive](reports/team_report_en.pdf) | 공동 산출물의 기존 영문 번역본 26쪽. 연락처와 작성자 메타데이터를 제거한 사본 |
| [전략 상세](docs/STRATEGY.md) | 신호 산식, 비중, 비용, 실행 조건 |
| [선택과 보류의 기록](docs/DECISIONS.md) | 채택한 방법의 이유와 남긴 절충 |
| [검증 설계](docs/VALIDATION.md) | 대조군, 체결 추정, 최근 구간의 약한 근거 |
| [출처·버전 안내](docs/SOURCE_NOTES.md) | 원본 코드·저장 결과·새 편집물의 구분 |

상단의 두 PDF는 새로 제공된 최종 산출물입니다. 별도 영문 번역본은 보존용 아카이브입니다. 문서와 코드의 버전·계산 기준이 다를 수 있으므로, 수치 비교 시 해당 자료의 가정과 출처를 함께 확인해야 합니다.

## 09. 팀과 기여

**공동 연구:** 류지연 · 채종원 · 이재상 · 장서현 · 권태은 — QUANTIFI 3팀.

전략 설계, 실험·검증, 결과 해석과 보고서 작성의 상당 부분을 팀원들과 함께 수행했습니다. 개인 단독 연구나 단독 개발로 표시하지 않으며 임의의 기여율을 붙이지 않았습니다.

이 저장소는 장서현의 포트폴리오 정리본입니다. 공동 연구 엔진을 보존하면서 소개문·시각화·결과 검토 노트북·검증 문서를 새로 구성했습니다. 정리 과정에 AI 도구를 활용했으며, 연구 당시의 협업을 새 커밋 기록으로 소급해 표현하지 않습니다.

팀원의 [공개 아카이브](https://github.com/ryujiyeon02/QUANTIFI-SUR-DTC-longshort)는 동일 공동 연구의 별도 정리본입니다. 이 저장소의 소개 흐름과 그림은 기존 로컬 공동 산출물·집계 결과에서 새로 작성했습니다.

## Repository map

```text
├── README.md
├── review.py                    # 데이터 없이 집계 결과 대조
├── run_backtest.py              # 기존 v8 엔진 실행 진입점
├── 4_code/                     # 공동 연구 엔진·원천 변환 코드 보존
├── assets/                     # 새 전략 구조도·성과·capacity·attribution 그림
├── notebooks/                  # 결과 검토 / 라이선스 데이터 실행 분리
├── docs/                       # 산식·선택 이유·검증·출처·한계
├── reports/                    # 새 연구 노트 + 기존 팀 보고서 사본
├── results/                    # 펀드 수준 집계 결과와 사후 대조군 결과
├── scripts/build_figures.py     # 포함 CSV에서 그림 재생성
└── tests/                      # 저장 결과·노트북·입력 경로 점검
```

**Tools:** Python · NumPy · pandas · scikit-learn · statsmodels · Matplotlib · Jupyter.

원천·가공 종목별 DataGuide 데이터는 포함하지 않습니다. 코드·보고서의 재배포 라이선스는 공동 권리자의 합의 없이 임의로 부여하지 않았습니다. 공개 범위는 팀과 데이터 공급자의 조건을 확인해야 합니다. 본 자료는 연구 포트폴리오이며 투자 권유가 아닙니다.
