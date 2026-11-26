from django.contrib import admin
from doctemplates.models import Template


@admin.register(Template)
class TemplateAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "category", "is_published")
    list_filter = ("is_published", "category")
    search_fields = ("title",)
    ordering = ("title",)
