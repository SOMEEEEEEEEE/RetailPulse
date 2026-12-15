# RetailPulse — Data Quality Report

**Date:** 15 December 2026  
**Stage:** Day 2 — Data Quality & Cleaning

## 1. Dataset Overview

| Dataset | Records | Fields |
|---|---:|---:|
| Stores | 12 | 4 |
| Sales | 775 | 5 |
| Promotions | 8 | 5 |
| Stock Checks | 406 | 5 |
| **Total** | **1,201** | **19** |

## 2. Data Cleaning

### Data Types
- Converted sales week_start to datetime.
- Converted promotion start_week and end_week to datetime.
- Converted stock_checks checked_on to datetime.
- Retained appropriate numeric and string types.

### Missing Values
- No missing values found in Stores, Sales or Promotions.
- 30 missing values found in Stock Checks status.
- Missing inventory statuses were retained as null rather than inferred.

### Inventory Status Standardisation

| Standardised Status | Records |
|---|---:|
| In stock | 335 |
| Out of stock | 41 |
| Missing | 30 |

Whitespace, letter case and the OOS abbreviation were standardised.

## 3. Data Integrity

- No duplicate records found.
- All primary keys passed uniqueness checks.
- No missing primary keys found.
- No invalid store_id references found in Sales or Stock Checks.

## 4. Validation Results

All four processed datasets passed validation.

| Dataset | Expected Rows | Actual Rows | Result |
|---|---:|---:|---|
| Stores | 12 | 12 | PASS |
| Sales | 775 | 775 | PASS |
| Promotions | 8 | 8 | PASS |
| Stock Checks | 406 | 406 | PASS |

- No duplicate rows detected.
- Missing values match the documented cleaning strategy.
- Inventory status counts match expected values.

## 5. Output

Four cleaned datasets were saved in `data/processed/`:
- stores.csv
- sales.csv
- promotions.csv
- stock_checks.csv

Original source files remain unchanged in `data/raw/`.

## 6. Outstanding Considerations

- Investigate the 30 missing inventory statuses if source information becomes available.
- Validate promotion date ranges and business relationships in a later analysis stage.

