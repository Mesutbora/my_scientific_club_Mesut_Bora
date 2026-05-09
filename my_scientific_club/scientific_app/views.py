from decimal import Decimal

from django.shortcuts import render

from .models import InvestmentCalculation


def compound_interest(principal: float, rate: float, years: float):
    """Bedrijfseconomische formule voor samengestelde interest.

    Inputs : principal (P), rate (r %), years (t)
    Outputs: final_amount (A), total_interest (I)
    """
    final_amount = principal * (1 + rate / 100) ** years
    total_interest = final_amount - principal
    return round(final_amount, 2), round(total_interest, 2)


def calculate(request):
    context = {}

    if request.method == "POST":
        try:
            principal = float(request.POST.get("principal", 0))
            rate = float(request.POST.get("rate", 0))
            years = int(request.POST.get("years", 0))
        except ValueError:
            context["error"] = "Geef geldige numerieke waarden in."
        else:
            final_amount, total_interest = compound_interest(principal, rate, years)

            InvestmentCalculation.objects.create(
                principal=Decimal(str(principal)),
                rate=Decimal(str(rate)),
                years=years,
                final_amount=Decimal(str(final_amount)),
                total_interest=Decimal(str(total_interest)),
            )

            context.update({
                "principal": principal,
                "rate": rate,
                "years": years,
                "final_amount": final_amount,
                "total_interest": total_interest,
            })

    context["history"] = InvestmentCalculation.objects.order_by("-created_at")[:5]
    return render(request, "index.html", context)
