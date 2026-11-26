from django.http import HttpResponse
from homepage.views import page
from storage import load_catalog


def documents(request):
    catalog = load_catalog()
    items = ""
    for document in catalog.documents:
        status = "отменён" if document.is_cancelled else "активен"
        link = "/documents/%d/" % document.id
        items += (
            '<li class="list-group-item">'
            '<a href="%s">%s</a> '
            '<span class="badge bg-secondary">%s</span></li>'
            % (link, document, status)
        )
    content = """
 <h1>Документы</h1>
 <ul class="list-group">%s</ul>
 """ % items
    return HttpResponse(page("Doc Templates – документы", content))


def document_detail(request, document_id):
    catalog = load_catalog()
    document = None
    for doc in catalog.documents:
        if doc.id == document_id:
            document = doc
            break
    if document is None:
        content = """
 <h1 class="text-danger">Документ не найден</h1>
 <a href="/documents/" class="btn btn-outline-secondary">
  ← к списку документов
 </a>
 """
        return HttpResponse(
            page("Документ не найден", content), status=404
        )
    status = "отменён" if document.is_cancelled else "активен"
    content = """
 <div class="card">
  <div class="card-body">
   <h5 class="card-title">Документ №%d</h5>
   <p class="card-text"><strong>Шаблон:</strong> %s</p>
   <p class="card-text"><strong>Пользователь:</strong> %s</p>
   <p class="card-text"><strong>Дата:</strong> %s</p>
   <p class="card-text"><strong>Статус:</strong> %s</p>
   <a href="/documents/" class="btn btn-outline-secondary">
    ← к списку документов
   </a>
  </div>
 </div>
 """ % (
     document.id,
     document.template.title,
     document.user.name,
     document.created_date,
     status,
     )
    return HttpResponse(
        page("Документ №%d" % document.id, content),
        status=200,
    )
