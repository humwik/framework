from django.shortcuts import render
from models.templates import find_template_by_id
from storage import load_catalog


def templates(request):
    catalog = load_catalog()
    return render(
        request,
        "doctemplates/template_list.html",
        {"templates": catalog.templates},
    )


def template_detail(request, template_id):
    catalog = load_catalog()
    template = find_template_by_id(catalog.templates, template_id)
    return render(
        request,
        "doctemplates/template_detail.html",
        {"template": template},
        status=404 if template is None else 200,
    )
