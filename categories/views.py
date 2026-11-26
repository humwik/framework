from django.http import HttpResponse
from homepage.views import page
from storage import load_catalog


def categories(request):
    catalog = load_catalog()
    items = ""
    for category in catalog.categories:
        items += '<li class="list-group-item">%s</li>' % category.name
    content = """
 <h1>Категории</h1>
 <ul class="list-group">%s</ul>
 """ % items
    return HttpResponse(page("Doc Templates – категории", content))
