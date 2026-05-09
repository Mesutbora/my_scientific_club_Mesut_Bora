from django.db import models


class InvestmentCalculation(models.Model):
    """Slaat een uitgevoerde berekening van samengestelde interest op (SQLite)."""

    principal = models.DecimalField(max_digits=12, decimal_places=2)
    rate = models.DecimalField(max_digits=5, decimal_places=2)
    years = models.PositiveIntegerField()

    final_amount = models.DecimalField(max_digits=14, decimal_places=2)
    total_interest = models.DecimalField(max_digits=14, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"P={self.principal} r={self.rate}% t={self.years}j -> A={self.final_amount}"
