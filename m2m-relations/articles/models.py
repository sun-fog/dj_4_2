# models.py
from django.db import models

class Tag(models.Model):
    """Теги статей"""
    name = models.CharField(max_length=50, verbose_name='Название тега')

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'

    def __str__(self):
        return self.name



class Article(models.Model):
    """Статьи"""
    title = models.CharField(max_length=256, verbose_name='Название')
    text = models.TextField(verbose_name='Текст')
    published_at = models.DateTimeField(verbose_name='Дата публикации')
    image = models.ImageField(null=True, blank=True, verbose_name='Изображение')

    # Связь многие‑ко‑многим через промежуточную модель
    scopes = models.ManyToManyField(
        Tag,
        through='Scope',
        related_name='articles',  # Позволяет: tag.articles.all()
        verbose_name='Темы статьи'
    )


    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-published_at']

    def __str__(self):
        return self.title



class Scope(models.Model):
    """Таблица-связка между статьями и тегами"""
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name='scopes_relations'  # Для доступа к связям: article.scopes_relations.all()
    )
    tag = models.ForeignKey(
        Tag,
        on_delete=models.CASCADE,
        related_name='scope_tags'  # Для доступа: tag.scope_tags.all()
    )

    is_main = models.BooleanField(default=False, verbose_name='Основная тема')


    class Meta:
        verbose_name = 'Тема статьи'
        verbose_name_plural = 'Темы статей'
        # Уникальность комбинации статья+тег
        unique_together = ('article', 'tag')
        # Сортировка по умолчанию: основные темы вверху
        ordering = ['-is_main', 'tag__name']

    def __str__(self):
        return f"{self.article.title} → {self.tag.name} (основная: {self.is_main})"