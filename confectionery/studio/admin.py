from django.contrib import admin
from .models import CakeCard

@admin.register(CakeCard)
class CakeCardAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_text')
    fields = ('title', 'image_name', 'date_text', 'recipe_ingredients', 'recipe_instructions')