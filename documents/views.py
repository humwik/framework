from django.shortcuts import render
from storage import load_catalog


def documents(request):
    catalog = load_catalog()
    return render(
        request,
        "documents/document_list.html",
        {"documents": catalog.documents},
    )


def document_detail(request, document_id):
    catalog = load_catalog()
    document = None
    for doc in catalog.documents:
        if doc.id == document_id:
            document = doc
            break
    return render(
        request,
        "documents/document_detail.html",
        {"document": document},
        status=404 if document is None else 200,
    )
