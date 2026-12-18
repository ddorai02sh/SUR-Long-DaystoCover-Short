# 두 가지 실행 경로

## A. 데이터 없이 결과를 검토한다

집계 월수익률·비용·체결 추정치·대조군 결과가 저장소에 포함됩니다. 종목별 가격·컨센서스·잔고 데이터는 포함되지 않습니다.

```bash
python -m unittest discover -s tests -v
python review.py
python -m pip install -r requirements-review.txt
python scripts/build_figures.py
```

`notebooks/01_research_review.ipynb`는 같은 집계 CSV와 그림을 읽습니다. 저장된 출력은 이 경로를 실제 실행한 결과이며 종목별 재백테스트가 아닙니다. 그림만 보고 숫자를 새로 입력하지 않고 CSV의 값에서 계산합니다.

## B. 권한 있는 데이터로 전체 엔진을 실행한다

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python run_backtest.py --check-data
python run_backtest.py
```

`3_processed_data/`에 필요한 15개 입력을 넣습니다. 입력 파일 이름·단위·열 순서는 [데이터 안내](DATA.md)를 참고하세요. 결과는 `results/local_run/`에 기록되며 기존 공개 집계 결과를 덮어쓰지 않습니다.

`notebooks/02_backtest_with_licensed_data.ipynb`도 같은 경로를 제공합니다. 파일이 없으면 전체 실행을 명시적으로 건너뜁니다. `--check-data`는 파일 존재 여부만 확인하며 스키마·내용의 타당성을 보장하지 않습니다.

## 환경과 검증 범위

- 저장소 준비에 사용한 Python은 3.12입니다. 자동 테스트는 표준 라이브러리만 사용합니다.
- 전체 엔진의 요구 라이브러리는 `requirements.txt`, 결과 검토·그림 생성은 `requirements-review.txt`로 분리합니다.
- 의존성은 연구 당시의 완전한 lockfile이 아닙니다. 버전 변경에 따른 수치·행동 차이는 별도 검증해야 합니다.
- 원래 종목별 엔진 두 파일은 변경 없이 보존합니다. `run_backtest.py`, `review.py`, 테스트와 시각화는 저장소용 보조 도구입니다.
- 이번 저장소 개편에서는 전체 라이선스 데이터를 다시 읽어 전략이나 대조군을 새로 생성하지 않았습니다. 기존 재검증 결과의 산술 대조와 시각화·노트북 실행을 확인했습니다.
- 테스트 통과를 독립 OOS 검증이나 투자 성과 보장으로 표현하지 않습니다.
