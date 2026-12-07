from django.contrib import admin

from .models import Area, Curso


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ("id", "area")
    search_fields = ("area",)


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "id_area")
    list_filter = ("id_area",)
    search_fields = ("nome",)
