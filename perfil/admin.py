from django.contrib import admin
from .models import Perfil, Link

class LinkInline(admin.TabularInline):
    model = Link
    extra = 1
    fields = ['titulo', 'descricao', 'url', 'icone', 'ordem']

@admin.register(Perfil)

class PerfilAdmin(admin.ModelAdmin):
    list_display = ['nome', 'slug', 'total_links']
    prepopulated_fields = {'slug': ('nome',)}
    inlines = [LinkInline]
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('nome', 'slug', 'bio', 'foto_perfil')
        }),
        ('Personalização', {
            'fields': ('cor_primaria', 'cor_secundaria', 'cor_fundo')
        }),
    )
    
    def total_links(self, obj):
        return obj.links.count()
    total_links.short_description = 'Total de Links'

@admin.register(Link)
class LinkAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'perfil', 'url', 'ordem']
    list_filter = ['perfil']
    search_fields = ['titulo', 'url']
    list_editable = ['ordem']