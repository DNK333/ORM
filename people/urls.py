from django.urls import path

from . import views


urlpatterns = [
    path("api/people/aggregate/", views.aggregate_balance, name="people-aggregate"),
    path("api/people/annotate/", views.people_with_total_money, name="people-annotate"),
    path("api/people/lazy/", views.lazy_almaty_people, name="people-lazy"),
]
