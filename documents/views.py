from django.shortcuts import get_object_or_404, redirect, render
from documents.forms import DocumentForm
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


def document_create(request):
    if request.method == "POST":
        form = DocumentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("documents:list")
    else:
        form = DocumentForm()
    return render(
        request,
        "documents/document_form.html",
        {"form": form},
    )
