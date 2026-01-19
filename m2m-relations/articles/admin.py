# admin.py
from django.contrib import admin
from django.core.exceptions import ValidationError
from django.forms import BaseInlineFormSet
from .models import Article, Scope, Tag


class ScopeInlineFormSet(BaseInlineFormSet):
    def clean(self):
        if any(self.errors):
            return

        main_count = 0
        for form in self.forms:
            if not form.cleaned_data:
                continue
            if self.can_delete and self._should_delete_form(form):
                continue
            if form.cleaned_data.get('is_main'):
                main_count += 1

        if main_count == 0:
            raise ValidationError(
                'Необходимо указать ровно одну основную тему (is_main=True).'
            )
        if main_count > 1:
            raise ValidationError(
                'Можно указать только одну основную тему (is_main=True).'
            )

        return super().clean()



class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormSet
    extra = 1
    # Поля для отображения в админке
    fields = ['tag', 'is_main']
    # Сортировка в инлайн-форме
    ordering = ['-is_main', 'tag__name']



@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [ScopeInline]
    list_display = ['title', 'published_at']
    search_fields = ['title']
    list_filter = ['published_at']



@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
