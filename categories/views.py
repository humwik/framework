from django.shortcuts import render
from categories.models import Category


def categories(request):
    return render(
        request,
        "categories/category_list.html",
        {"categories": Category.objects.order_by("name")},
    )
