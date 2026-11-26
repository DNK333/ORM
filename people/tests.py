from io import StringIO
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse

from .models import Person


class PeopleEndpointTests(TestCase):
    def setUp(self):
        Person.objects.create(
            name="Магомед",
            city="Алматы",
            salary="300000.00",
            balance="100000.00",
        )
        Person.objects.create(
            name="Айгерим",
            city="Алматы",
            salary="500000.00",
            balance="335000.00",
        )
        Person.objects.create(
            name="Елена",
            city="Астана",
            salary="200000.00",
            balance="0.00",
        )

    def test_aggregate_returns_total_balance(self):
        response = self.client.get(reverse("people-aggregate"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"total_balance": "435000"})

    def test_annotate_returns_salary_plus_balance(self):
        response = self.client.get(reverse("people-annotate"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0], {"name": "Магомед", "total_money": "400000"})

    def test_lazy_endpoint_logs_query_lifecycle_and_filters_almaty(self):
        output = StringIO()
        with patch("sys.stdout", output):
            response = self.client.get(reverse("people-lazy"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 2)
        self.assertEqual(
            [person["name"] for person in response.json()],
            ["Магомед", "Айгерим"],
        )
        log = output.getvalue()
        self.assertLess(log.index("QuerySet создан"), log.index("SELECT"))
        self.assertLess(log.index("SELECT"), log.index("Запрос выполнен"))
