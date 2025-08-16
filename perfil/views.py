from django.shortcuts import render, get_object_or_404
from .models import Perfil

def perfil_view(request, slug):
    """
    View que recebe o slug/nome personalizado e exibe o linktree
    URL: /joao ou /maria etc
    """
    perfil = get_object_or_404(Perfil, slug=slug)
    links = perfil.links.all()  # Já vem ordenado pelo Meta do modelo
    
    # Prepara as variáveis para o template HTML
    context = {
        'nome': perfil.nome,
        'bio': perfil.bio,
        'foto_perfil': perfil.foto_perfil.url if perfil.foto_perfil else 'https://via.placeholder.com/120x120/6366f1/ffffff?text=USER',
        'cor_primaria': perfil.cor_primaria,
        'cor_secundaria': perfil.cor_secundaria,
        'cor_fundo': perfil.cor_fundo,
        'links': links,
        
        # Valores padrão para campos que não temos no modelo simplificado
        'cor_texto': '#f1f5f9',
        'cor_card': 'rgba(255, 255, 255, 0.1)',
        'tema_classe': '',
        'instagram': '',
        'twitter': '',
        'linkedin': '',
        'youtube': '',
        'tiktok': '',
    }
    return render(request, 'linktree/perfil.html', context)