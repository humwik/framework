from django import forms
from doctemplates.models import Template


class TemplateForm(forms.ModelForm):
    class Meta:
        model = Template
        fields = ["title", "category", "fields", "is_published"]
        labels = {
            "title": "Название",
            "category": "Категория",
            "fields": "Поля (через запятую)",
            "is_published": "Опубликован",
        }
