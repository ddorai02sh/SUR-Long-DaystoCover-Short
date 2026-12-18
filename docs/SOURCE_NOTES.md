# 출처와 편집 범위

- 사용자가 추가 제공한 최종 전략 보고서와 최종 발표자료는 각각 `reports/Strategy_Report.pdf`(26쪽), `reports/Final_Presentation.pdf`(33쪽)로 보관합니다. 요청에 따라 파일명에서 QUANTIFI를 제외했을 뿐 문서 내용·연락처·메타데이터는 변경하지 않았으며 원본과 SHA256이 일치합니다. 상단의 표지 미리보기는 이 두 원본 PDF의 첫 페이지를 렌더링한 것입니다.

- `4_code/strategy_v8.py`와 `4_code/build_processed_data.py`: 기존 `factor_attribution_20261028/4_code/`의 파일을 내용 변경 없이 복사한 팀 프로젝트 코드입니다.
- `results/weighting_comparison.csv`: 기존 `factor_attribution_20261028/results/actual_summary.csv`를 내용 변경 없이 복사한 집계 결과입니다. 원자료 값은 소수 단위이며 README에서 %로 변환·반올림했습니다. MDD는 초기 자본 포함 여부에 따른 차이를 구분하며 원래 값은 그대로 보존합니다.
- README와 데이터·한계 문서, `.gitignore`, 실행 진입점은 GitHub 게시 준비를 위해 새로 작성했습니다. 공개용 정리는 AI 도구의 도움을 받았습니다. 원래 연구 코드의 개별 작성자별 기여율을 이 문서에서 추정하지 않습니다.
- 게시 준비 단계에서 전체 백테스트나 사후 대조군 실험을 다시 실행하지 않았습니다. 집계 결과의 산술 대조, 비용 분해, 테스트, 노트북 실행 및 시각화를 확인합니다.
- `results/archive/`는 과거 펀드 수준 월수익률·체결 가능성·노출 결과를 보존합니다. `monthly_returns.csv`, `monthly_costs.csv`, `capacity_estimates.csv`, `exposure.csv`는 이를 영문 열 이름으로 정리한 검토용 파일입니다. 종목별 원천·가공 가격·컨센서스·잔고 데이터는 포함하지 않습니다.
- `results/attribution_comparison.csv`, `control_trials.csv`, `signal_exposure.csv`, `matching_summary.csv`, `regression_checks.csv`는 기존 사후 대조군 실험의 집계 결과입니다. `experiment_metadata.json`과 `reproduction_audit.json`은 당시 재현 점검 기록입니다. 새 검증 결과인 것처럼 날짜를 바꾸지 않았습니다.
- TR 대용치는 과거 구성종목·배당 포함 가격·시가총액으로 재구성한 결과입니다. 공식 KOSPI200 TR 자료가 아니며 기존 처리 코드와 현재 검토본에서 그 차이를 명시합니다.
- `assets/`의 전략 구조도와 그래프는 이 포트폴리오를 위해 새로 작성했습니다. 연구 신호·엔진의 공동 저작과 새 편집물을 구분합니다. 팀원의 별도 공개 아카이브는 동일 연구의 참고 링크이며 해당 저장소의 README나 그림을 복제하지 않았습니다.
- `reports/research_brief.pdf`는 현재 집계 결과와 한계를 반영한 새 4쪽 연구 노트입니다. `reports/team_report_en.pdf`는 이전에 작성한 팀 보고서 영문 번역본의 보존용 사본이며 팀원 이메일·메일 링크·기존 작성자 메타데이터를 제거했습니다. 원본 파일은 변경하지 않았습니다.
- 기존 팀 보고서의 일부 과거 도표와 표시 수치는 현재 CSV 검토 결과와 다를 수 있습니다. 역사적 보고서를 새 실험 결과로 제시하지 않으며 현재의 수치 해석은 검토 노트·CSV·자동 대조 결과를 기준으로 합니다. 과거 보고서의 시황 서술은 이 저장소 개편에서 재검증하지 않았습니다.
- 별도 오픈소스 라이선스는 부여하지 않았습니다. 팀의 코드·보고서 공개 동의와 라이선스 합의를 확인한 후 공개 여부를 결정해야 합니다.
