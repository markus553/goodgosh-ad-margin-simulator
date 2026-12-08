"""Synthetic first-order paid-social sensitivity model; nothing is persisted."""
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

D = Decimal

@dataclass(frozen=True)
class Inputs:
    revenue: Decimal
    baseline_cost: Decimal
    return_cost: Decimal
    target_cpa: Decimal
    reserve: Decimal
    orders: int

    def __post_init__(self):
        amounts = (self.revenue, self.baseline_cost, self.return_cost,
                   self.target_cpa, self.reserve)
        if any(not x.is_finite() or x < 0 for x in amounts) or self.revenue <= 0:
            raise ValueError("Revenue must be positive; costs must be finite and non-negative.")
        if self.orders < 1:
            raise ValueError("Enter at least one planned order.")

    def margin(self, rate: Decimal) -> Decimal:
        if not rate.is_finite() or not 0 <= rate <= 1:
            raise ValueError("Return rate must be between zero and one.")
        return self.revenue * (1 - rate) - self.baseline_cost - self.return_cost * rate

    def row(self, percent: int) -> dict:
        ceiling = self.margin(D(percent) / 100)
        return {"Return rate (%)": percent, "Break-even CPA": money(ceiling),
                "CPA ceiling with reserve": money(ceiling - self.reserve),
                "Planned CPA": money(self.target_cpa),
                "Projected contribution": money((ceiling - self.target_cpa) * self.orders),
                "Meets reserve": ceiling - self.target_cpa >= self.reserve}

    def boundary(self):
        """Max return rate for the chosen CPA + reserve; None if not viable at 0%."""
        cushion = self.revenue - self.baseline_cost - self.target_cpa - self.reserve
        if cushion < 0:
            return None
        return min(D(1), cushion / (self.revenue + self.return_cost))

def money(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)
