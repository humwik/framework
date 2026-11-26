from django.shortcuts import get_object_or_404, render
from documents.models import Document


def documents(request):
    return render(
        request,
        "documents/document_list.html",
        {"documents": Document.objects.order_by("id")},
    )


def document_detail(request, document_id):
    document = get_object_or_404(Document, pk=document_id)
    return render(
        request,
        "documents/document_detail.html",
        {"document": document},
    )
