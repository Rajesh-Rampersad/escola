from django.contrib import admin
from escola.models import Estudante, Curso, Matricula

@admin.register(Estudante)
class Estudantes(admin.ModelAdmin):
    list_display = ('id', 'nome', 'email', 'cpf', 'data_nascimento', 'celular')
    list_display_links = ('id', 'nome')
    ordering = ('nome',)
    search_fields = ('nome', 'email', 'cpf')
    list_filter = ('data_nascimento',)
    list_per_page = 20


@admin.register(Curso)
class Cursos(admin.ModelAdmin):
    list_display = ('id', 'codigo', 'descricao', 'nivel')
    list_display_links = ('id', 'codigo')
    ordering = ('codigo',)
    search_fields = ('codigo',)
    list_filter = ('nivel',)

@admin.register(Matricula)
class matriculas(admin.ModelAdmin):
    list_display = ('id', 'estudante', 'curso', 'periodo')
    list_display_links = ('id',)