# RetailPulse – Data Dictionary

## 1. Stores

| Field | Data Type | Description |
|---|---|---|
| store_id | int64 | Unique store identifier |
| store_name | object | Store name |
| city | object | Store location |
| format | object | Store format |

**Grain:** One row per store.

## 2. Weekly Sales

| Field | Data Type | Description |
|---|---|---|
| store_id | int64 | Store identifier |
| week_start | datetime | Start date of sales week |
| category | object | Product category |
| net_sales | float64 | Net sales value |
| units | int64 | Units sold |

**Grain:** One row per store, week and category.

## 3. Promotions

| Field | Data Type | Description |
|---|---|---|
| promo_id | object | Promotion identifier |
| category | object | Product category |
| start_week | datetime | Promotion start date |
| end_week | datetime | Promotion end date |
| offer | object | Promotion description |

**Grain:** One row per promotion.

## 4. Stock Checks

| Field | Data Type | Description |
|---|---|---|
| check_id | object | Unique stock check identifier |
| store_id | int64 | Store identifier |
| sku | object | Product name |
| checked_on | datetime | Stock check date |
| status | object | Stock availability status |

**Grain:** One row per stock check.

## Data Quality Notes

- Stores: 12 records.
- Weekly Sales: 775 records.
- Promotions: 8 records.
- Stock Checks: 406 records.
- 30 missing values in stock check status.
- Stock statuses standardised to `In Stock` and `Out of Stock`.
- No duplicate sales business keys.
- No duplicate stock check IDs.
- All store IDs in Sales and Stock Checks match the Stores table.

## Data Limitations

- Sales data is aggregated at store-week-category level.
- Stock checks are recorded at store-SKU-date level.
- No direct SKU-level sales information is available.
- Actual inventory quantities are not available.
- SKU-level sales rates and precise replenishment quantities cannot be calculated from the original dataset.