"""Calculs pédagogiques; les résultats sont indicatifs et hors frais/fiscalité."""
def dividend(shares: int, buy_price: float, dividend_per_share: float, variation_pct: float = 0):
    invested = shares * buy_price
    gross = shares * dividend_per_share
    yield_pct = gross / invested * 100 if invested else 0
    market_value = invested * (1 + variation_pct / 100)
    return {"invested": invested, "gross_dividend": gross, "yield_pct": yield_pct, "market_value": market_value, "pnl": market_value - invested}

def bond(amount: float, coupon_pct: float, years: float, frequency: int):
    periods = round(years * frequency)
    coupon = amount * coupon_pct / 100 / frequency
    total_interest = coupon * periods
    return {"periods": periods, "coupon": coupon, "interest": total_interest, "total": amount + total_interest}

def portfolio(rows):
    total = sum(max(0, float(r.get("amount", 0))) for r in rows)
    return [{**r, "weight": (float(r.get("amount", 0)) / total * 100 if total else 0), "estimated_gain": float(r.get("amount", 0)) * float(r.get("return_pct", 0)) / 100} for r in rows]
