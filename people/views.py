from decimal import Decimal

from django.db.models import F, Sum
from django.http import JsonResponse

from .models import Person


def _decimal_as_string(value):
    return format(Decimal(value).normalize(), "f")


def aggregate_balance(request):
    total_balance = Person.objects.aggregate(total=Sum("balance"))["total"] or Decimal("0")
    return JsonResponse({"total_balance": _decimal_as_string(total_balance)})


def people_with_total_money(request):
    people = Person.objects.annotate(total_money=F("salary") + F("balance"))
    results = [
        {
            "name": person.name,
            "total_money": _decimal_as_string(person.total_money),
        }
        for person in people
    ]
    return JsonResponse(results, safe=False)


def lazy_almaty_people(request):
    people = Person.objects.filter(city="Алматы")
    print("QuerySet создан")
    print(people.query)
    results = list(people)
    print("Запрос выполнен")

    return JsonResponse(
        [
            {
                "name": person.name,
                "city": person.city,
                "salary": _decimal_as_string(person.salary),
                "balance": _decimal_as_string(person.balance),
            }
            for person in results
        ],
        safe=False,
    )
