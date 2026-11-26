from django.http import HttpResponse


def page(title, content):
    bootstrap = (
        "https://cdn.jsdelivr.net/npm/bootstrap@5.3.3"
        "/dist/css/bootstrap.min.css"
    )
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
 <meta charset="UTF-8">
 <meta name="viewport" content="width=device-width, initial-scale=1">
 <title>{title}</title>
 <link rel="stylesheet" href="{bootstrap}">
</head>
<body>
 <nav class="nav">
 <a class="nav-link" href="/">Главная</a>
 <a class="nav-link" href="/categories/">Категории</a>
 <a class="nav-link" href="/templates/">Шаблоны</a>
 <a class="nav-link" href="/documents/">Документы</a>
 </nav>
 <main class="container">{content}</main>
</body>
</html>"""


def index(request):
    content = """
 <h1 class="display-4">Doc Templates</h1>
 <p class="lead">Система шаблонов документов.</p>
 <p>Основные разделы:</p>
 <a href="/categories/" class="btn btn-primary me-2">Категории</a>
 <a href="/templates/" class="btn btn-secondary me-2">Шаблоны</a>
 <a href="/documents/" class="btn btn-success">Документы</a>
 """
    return HttpResponse(page("Doc Templates", content))


def page_not_found(request, exception):
    content = """
 <h1 class="text-danger">404 – страница не найдена</h1>
 <p>Проверьте адрес или вернитесь на главную.</p>
 <a href="/" class="btn btn-primary">На главную</a>
 """
    return HttpResponse(
        page("404 – страница не найдена", content),
        status=404,
    )
