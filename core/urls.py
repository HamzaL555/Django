from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from article.views import HomeView, ArticleListView, ArticleDetailView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", HomeView.as_view(), name="home"),
    path("articles/", ArticleListView.as_view(), name="articles"),
    path("article-detail/<int:id>/", ArticleDetailView.as_view(), name="article-detail"),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
