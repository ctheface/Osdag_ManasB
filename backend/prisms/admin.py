from django.contrib import admin
from .models import Prism


@admin.register(Prism)
class PrismAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "shape", "updated_at")
    list_filter = ("shape",)


