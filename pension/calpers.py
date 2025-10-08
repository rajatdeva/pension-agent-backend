from decimal import Decimal
from pathlib import Path
import csv

DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "plans" / "calpers"
BF_TABLE = []
with open(DATA_DIR / "bf_2_at_62.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        BF_TABLE.append((int(row["age_year"]), int(row["age_quarter"]), Decimal(row["factor_decimal"])))

def _floor_to_quarter(age_years: Decimal) -> tuple[int,int]:
    # exact floor to prior 0.25 boundary
    q = int((age_years * 100) // 25)
    return int(q // 4), int(q % 4)

def age_factor_2_at_62(age_years: Decimal) -> Decimal:
    y, q = _floor_to_quarter(age_years)
    if y >= 67:
        return Decimal("0.02500")
    for ay, aq, fac in BF_TABLE:
        if ay == y and aq == q:
            return fac
    raise ValueError("Age not found in benefit factor table")

def annual_unmodified(factor: Decimal, fas: Decimal, service_years: Decimal) -> Decimal:
    return (factor * fas * service_years).quantize(Decimal("0.01"))
