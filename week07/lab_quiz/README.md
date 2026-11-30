# Week 07 Lab Quiz — Inventory Desk

## Test Performed
- Tested the `sell` command on `PRD104` (`27-Inch Monitor`, starting stock `5`) by entering a non-numeric quantity (`abc`), a quantity above available stock (`9`), and a valid quantity (`2`), then ran `report` to verify the updated stock (`3`) and total valuation.

## Change Made After Testing
- Added input normalization (`normalize_code` and comma-to-dot decimal handling on price input) plus explicit guards against zero/negative numbers and `EOFError`/`KeyboardInterrupt` so invalid inputs print a clean error message instead of raising an exception.
