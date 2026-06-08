from django.db import models

class CakeCard(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок")
    image_name = models.CharField(max_length=100, verbose_name="Имя файла картинки (например: image2.jpg)")
    date_text = models.CharField(max_length=20, verbose_name="Дата текстом (например: 12.07.2025)")
    recipe_ingredients = models.TextField(verbose_name="Ингредиенты", blank=True, null=True)
    recipe_instructions = models.TextField(verbose_name="Приготовление", blank=True, null=True)

    class Meta:
        verbose_name = "Карточка блога"
        verbose_name_plural = "Карточки блога"

    def __str__(self):
        return self.title