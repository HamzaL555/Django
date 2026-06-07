from django.db import models


class Article(models.Model):
    title = models.CharField(max_length=150, verbose_name="Başlıq")
    content = models.TextField(verbose_name="Məzmun")
    author = models.ForeignKey("auth.User", on_delete=models.CASCADE, verbose_name="Yazar")
    image = models.FileField(upload_to="uploads/%Y/%m/", blank=True, null=True, verbose_name="Şəkil")
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Məqalə"
        verbose_name_plural = "Məqalələr"

    def __str__(self):
        return f"{self.title} — {self.author}"


class Comment(models.Model):
    comment_author = models.CharField(max_length=50, verbose_name="Ad")
    comment_content = models.CharField(max_length=200, verbose_name="Şərh")
    comment_date = models.DateTimeField(auto_now_add=True)
    article = models.ForeignKey(Article, on_delete=models.CASCADE, verbose_name="Məqalə", related_name="comments")

    class Meta:
        ordering = ["-comment_date"]
        verbose_name = "Şərh"
        verbose_name_plural = "Şərhlər"

    def __str__(self):
        return f"{self.comment_author}: {self.comment_content[:50]}"

