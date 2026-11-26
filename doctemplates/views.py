from django.shortcuts import get_object_or_404, render
from doctemplates.models import Template


def templates(request):
    return render(
        request,
        "doctemplates/template_list.html",
        {"templates": Template.objects.order_by("title")},
    )


def template_detail(request, template_id):
    template = get_object_or_404(Template, pk=template_id)
    return render(
        request,
        "doctemplates/template_detail.html",
        {"template": template},
    )
