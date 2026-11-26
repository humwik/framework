import json

from django.db import models

from categories.models import Category


class Template(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="templates",
        verbose_name="Категория",
    )
    fields = models.TextField(verbose_name="Поля")
    is_published = models.BooleanField(
        default=False, verbose_name="Опубликован"
    )

    def __str__(self):
        return self.title

    @property
    def fields_list(self):
        try:
            return json.loads(self.fields)
        except (json.JSONDecodeError, TypeError):
            return []

    @property
    def fields_count(self):
        return len(self.fields_list)

    class Meta:
        verbose_name = "Шаблон"
        verbose_name_plural = "Шаблоны"
        ordering = ["title"]
