from django.contrib import admin
from .models import Article, Comment


class CommentInline(admin.StackedInline):
    model = Comment
    extra = 1
    verbose_name = "Şərh"
    verbose_name_plural = "Şərhlər"


class ArticleAdmin(admin.ModelAdmin):
    inlines = [CommentInline]
    list_display = ["title", "author", "created_date"]
    list_filter = ["created_date", "author"]
    search_fields = ["title", "content"]
    date_hierarchy = "created_date"


class CommentAdmin(admin.ModelAdmin):
    list_display = ["comment_author", "article", "comment_date"]
    list_filter = ["comment_date"]
    search_fields = ["comment_content"]


admin.site.register(Article, ArticleAdmin)
admin.site.register(Comment, CommentAdmin)