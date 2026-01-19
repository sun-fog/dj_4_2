# views.py
from django.views.generic import ListView
from django.shortcuts import render
from articles.models import Article

def articles_list(request):
    template = 'articles/news.html'
    ordering = '-published_at'
    news = Article.objects.all().order_by(ordering).prefetch_related('scopes_relations__tag')
    context = {'object_list': news}
    return render(request, template, context)

