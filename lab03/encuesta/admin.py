from django.contrib import admin
from .models import Pregunta, Opcion

class OpcionInline(admin.TabularInline):
    model = Opcion
    extra = 1

@admin.register(Pregunta)
class PreguntaAdmin(admin.ModelAdmin):
    list_display = ('pregunta_texto', 'pub_date')
    search_fields = ('pregunta_texto',)
    inlines = [OpcionInline]

@admin.register(Opcion)
class OpcionAdmin(admin.ModelAdmin):
    list_display = ('opcion_texto', 'pregunta', 'votos')
    list_filter = ('pregunta',)
