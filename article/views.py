from django.views.generic import ListView, DetailView, TemplateView
from .models import Article


class HomeView(TemplateView):
    template_name = "index.html"


class ArticleListView(ListView):
    model = Article
    template_name = "articles.html"
    context_object_name = "articles"


class ArticleDetailView(DetailView):
    model = Article
    template_name = "article_detail.html"
    context_object_name = "article"
    pk_url_kwarg = "id"
