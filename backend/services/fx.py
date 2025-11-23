from datetime import datetime
RATES = {
  "USD": 1.00,
  "EUR": 0.92,   # set sane defaults
  "CHF": 0.91,
  "GBP": 0.78,
}

def to_currency(amount: float, src: str, dst: str="CHF")->float:
    src=src or "USD"
    if src not in RATES or dst not in RATES: return amount
    usd = amount / RATES[src]
    return round(usd * RATES[dst], 2)
