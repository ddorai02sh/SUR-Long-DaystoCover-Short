# 입력 데이터와 재현 범위

원천 데이터와 가공 종목별 데이터는 이 패키지에 포함하지 않습니다. 아래 파일은 사용 권한을 가진 이용자가 직접 준비해야 합니다. 데이터 공급자의 배포 가능 범위를 이 문서가 대신 보장하지 않습니다.

## 실행 엔진의 입력

위치: 저장소 루트의 `3_processed_data/`.

| 파일 | 내용 |
|---|---|
| `px_close_tr.parquet` | 일별 현금배당 포함 수정종가 |
| `mktcap.parquet` | 일별 시가총액, 기존 원천 단위 백만원 |
| `tradeval.parquet` | 일별 거래대금, 원 |
| `short_bal.parquet` | 일별 차입공매도 잔고비율, 기존 원천 단위 % |
| `eps_rev_fy1.parquet`, `eps_rev_fy2.parquet` | 월별 EPS 전망 1개월 변화율, % |
| `fn_ig27_monthly.parquet` | 월별 FnGuide Industry Group 27 |
| `cd91.parquet` | 연 % 단위 `CD91` 열을 가진 금리 자료 |
| `index_px.parquet` | 지수 시계열. 엔진은 KOSPI200 열 코드 `I.101`을 참조 |
| `ff3.parquet` | 기존 코드가 HML·SMB·CP91 순으로 해석하는 요인 시계열 |
| `k200_member_monthly.parquet` | 월별 KOSPI200 구성 여부 Y/N |
| `overheat.parquet` | 일별 공매도 과열종목 거래제한 플래그 |
| `stock_names.csv` | `code`, `name` 열의 종목명 목록 |
| `kospi200_kosdaq150_membership.csv` | `rebal_date`, `ticker`, `index` 열의 지수 구성 이력 |
| `industry_fill.csv` | `code`, `ig27` 열의 업종 결측 보완 자료 |

대부분의 parquet는 일자 인덱스 × 6자리 종목코드 열의 넓은 표입니다. 단위·열 순서·날짜 달력이 기존 원천에 의존하므로 이름만 맞춘다고 재현되는 것은 아닙니다. 기존 변환 코드를 확인해야 합니다.

## 구성종목 자료의 사용

- 숏 선정에는 KOSPI200만 사용합니다. KOSDAQ150 편입 여부를 필터로 사용하지 않습니다.
- 2026년 3월까지는 KRX 구성 이력, 이후에는 DataGuide 월별 KOSPI200 구성 여부를 사용합니다.
- 원래 엑셀 파일명에 '코스닥100'이 들어 있어도 변환 코드는 첫 번째 KOSPI200 시트만 읽습니다.
- 현재 구성 종목만으로 과거 전 기간을 소급하지 않도록 주의해야 합니다.

## 원천 변환

`4_code/build_processed_data.py`는 기존 프로젝트의 파일명·시트명을 전제로 합니다. 원천은 `2_raw_data/dataguide/`, `2_raw_data/krx/`, `2_raw_data/naver/` 구조로 준비합니다. 공급자나 내려받기 설정을 바꾸면 입력 스키마를 확인하고 변환 코드를 맞춰야 합니다.

가상 종목별 데이터나 원천 데이터 없는 전체 전략 실행 예제는 제공하지 않습니다. 대신 포함된 펀드 수준 집계 결과로 `01_research_review.ipynb`, `review.py`와 자동 테스트를 실행할 수 있습니다. 전체 엔진 실행 안내는 권한 있는 종목별 데이터를 준비한 이용자를 위한 것입니다.
