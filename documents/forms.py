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
                attrs={"class": "form-control"}
            ),
            "user": forms.Select(
                attrs={"class": "form-control"}
            ),
            "created_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                    "placeholder": "Выберите дату",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["template"].empty_label = "Выберите шаблон"
        self.fields["user"].empty_label = "Выберите пользователя"
