from django.contrib import admin
from documents.models import Document


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("id", "template", "user", "created_date", "is_cancelled")
    list_filter = ("is_cancelled", "created_date")
    search_fields = ("template__title", "user__name")
    ordering = ("-created_date",)
