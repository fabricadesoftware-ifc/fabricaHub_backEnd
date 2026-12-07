from django.contrib import admin

from .models import Area, Curso, Funcao, Label, Prioridade, Tecnologia


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ("id", "area")
    search_fields = ("area",)


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "id_area")
    list_filter = ("id_area",)
    search_fields = ("nome",)


@admin.register(Funcao)
class FuncaoAdmin(admin.ModelAdmin):
    list_display = ("id", "descricao")
    search_fields = ("descricao",)


@admin.register(Prioridade)
class PrioridadeAdmin(admin.ModelAdmin):
    list_display = ("id", "descricao", "cor")
    search_fields = ("descricao", "cor")


@admin.register(Label)
class LabelAdmin(admin.ModelAdmin):
    list_display = ("id", "descricao", "cor")
    search_fields = ("descricao", "cor")


@admin.register(Tecnologia)
class TecnologiaAdmin(admin.ModelAdmin):
    list_display = ("id", "descricao", "icone")
    search_fields = ("descricao", "icone")
