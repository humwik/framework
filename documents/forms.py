from django import forms
from documents.models import Document


class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ["template", "user", "created_date"]
        labels = {
            "template": "Шаблон",
            "user": "Пользователь",
            "created_date": "Дата создания",
        }
        widgets = {
            "template": forms.Select(
                attrs={
                    "class": "form-control",
                    "placeholder": "Выберите шаблон",
                }
            ),
            "user": forms.Select(
                attrs={
                    "class": "form-control",
                    "placeholder": "Выберите пользователя",
                }
            ),
            "created_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                    "placeholder": "Выберите дату",
                }
            ),
        }
