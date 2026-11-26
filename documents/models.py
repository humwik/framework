from django.db import models

from doctemplates.models import Template
from users.models import User


class Document(models.Model):
    template = models.ForeignKey(
        Template,
        on_delete=models.PROTECT,
        related_name="documents",
        verbose_name="Шаблон",
    )
    user = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="documents",
        verbose_name="Пользователь",
    )
    created_date = models.DateField(verbose_name="Дата создания")
    is_cancelled = models.BooleanField(
        default=False, verbose_name="Отменён"
    )

    def __str__(self):
        return "Документ №%d" % self.id

    class Meta:
        verbose_name = "Документ"
        verbose_name_plural = "Документы"
        ordering = ["id"]
