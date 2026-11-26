from django.http import HttpResponse
from homepage.views import page
from models.templates import find_template_by_id
from storage import load_catalog


def templates(request):
    catalog = load_catalog()
    items = ""
    for template in catalog.templates:
        status = "опубликован" if template.is_published else "черновик"
        link = "/templates/%d/" % template.id
        items += (
            '<li class="list-group-item">'
            '<a href="%s">%s</a> – %s</li>'
            % (link, template.title, status)
        )
    content = """
 <h1>Шаблоны</h1>
 <ul class="list-group">%s</ul>
 """ % items
    return HttpResponse(page("Doc Templates – шаблоны", content))


def template_detail(request, template_id):
    catalog = load_catalog()
    template = find_template_by_id(catalog.templates, template_id)
    if template is None:
        content = """
 <h1 class="text-danger">Шаблон не найден</h1>
 <a href="/templates/" class="btn btn-outline-secondary">
  ← к списку шаблонов
 </a>
 """
        return HttpResponse(
            page("Шаблон не найден", content), status=404
        )
    fields = "".join("<li>%s</li>" % field for field in template.fields)
    status = "опубликован" if template.is_published else "черновик"
    content = """
 <div class="card">
  <div class="card-body">
   <h5 class="card-title">%s</h5>
   <p class="card-text"><strong>ID:</strong> %d</p>
   <p class="card-text"><strong>Категория:</strong> %s</p>
   <p class="card-text"><strong>Статус:</strong> %s</p>
   <p class="card-text"><strong>Поля:</strong></p>
   <ul>%s</ul>
   <a href="/templates/" class="btn btn-outline-secondary">
    ← к списку шаблонов
   </a>
  </div>
 </div>
 """ % (template.title, template.id, template.category.name, status, fields)
    return HttpResponse(page(template.title, content), status=200)
