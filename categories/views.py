from django.shortcuts import render
from storage import load_catalog


def categories(request):
    catalog = load_catalog()
    return render(
        request,
        "categories/category_list.html",
        {"categories": catalog.categories},
    )
