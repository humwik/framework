from django.db import models


class User(models.Model):
    name = models.CharField(max_length=200, verbose_name="РРјСЏ")
    email = models.EmailField(verbose_name="Р­Р»РµРєС‚СЂРѕРЅРЅР°СЏ РїРѕС‡С‚Р°")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "РџРѕР»СЊР·РѕРІР°С‚РµР»СЊ"
        verbose_name_plural = "РџРѕР»СЊР·РѕРІР°С‚РµР»Рё"
        ordering = ["name"]
