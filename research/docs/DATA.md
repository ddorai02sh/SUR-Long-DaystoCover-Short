# Data requirements and distribution

Licensed raw and processed security-level data are not included. Users must obtain their own permissions; this document does not grant vendor redistribution rights.

## Engine inputs

Location: 3_processed_data/ at the repository root.

| File | Content |
|---|---|
| px_close_tr.parquet | Daily cash-dividend-adjusted total-return closing prices |
| mktcap.parquet | Daily market capitalization; legacy source unit: KRW million |
| tradeval.parquet | Daily traded value, KRW |
| short_bal.parquet | Daily short-interest ratio, legacy source unit: percent |
| eps_rev_fy1.parquet, eps_rev_fy2.parquet | Monthly one-month EPS forecast revisions, percent |
| fn_ig27_monthly.parquet | Monthly FnGuide Industry Group 27 |
| cd91.parquet | CD91 column; annual interest rate in percent |
| index_px.parquet | Index panel; the engine references KOSPI200 code I.101 |
| ff3.parquet | Factor series interpreted in legacy HML, SMB, CP91 order |
| k200_member_monthly.parquet | Monthly KOSPI200 membership, Y/N |
| overheat.parquet | Daily short-selling restriction flags |
| stock_names.csv | code and name columns |
| kospi200_kosdaq150_membership.csv | rebal_date, ticker and index membership history |
| industry_fill.csv | code and ig27 industry backfill |

Most parquet panels use dates as rows and six-digit security codes as columns. Names alone are insufficient: units, column order, source calendar and availability timing must agree with the converter.

## Index membership

- Short selection filters KOSPI200 only, not KOSDAQ150.
- KRX membership history is used through March 2026; DataGuide monthly KOSPI200 flags supplement later months.
- The legacy Excel file name includes a KOSDAQ label, but the converter reads its first KOSPI200 sheet.
- Do not use today's constituent list to reconstruct the entire historical universe.

## Raw-data conversion

4_code/build_processed_data.py expects the original source file names and sheet layout under 2_raw_data/dataguide/, 2_raw_data/krx/ and 2_raw_data/naver/. Adjust conversion only after checking a new export's schema.

No synthetic security-level dataset or full data-free strategy simulation is supplied. Included fund-level aggregates support the review notebooks, review.py and tests. English-normalized diagnostic CSVs coexist with unchanged archival source outputs.
