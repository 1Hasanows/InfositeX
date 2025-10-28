from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Category, Article, ContactInfo
from .translation import *  # регистрируем переводы

# ---------------------------
# 1️⃣ Category by BushrooTX
# ---------------------------
@admin.register(Category)
class CategoryAdmin(TranslationAdmin):
    fieldsets = (
        ("Русская версия", {
            'fields': ['name_ru', 'description_ru'],
        }),
        ("Английская версия", {
            'fields': ['name_en', 'description_en'],
        }),
        ("Кыргызская версия", {
            'fields': ['name_ky', 'description_ky'],
        }),
    )
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


# ---------------------------
# 2️⃣ Article by BushrooTX
# ---------------------------
@admin.register(Article)
class ArticleAdmin(TranslationAdmin):
    fieldsets = (
        ("Основное", {
            'fields': ['category', 'image'],
        }),
        ("Русская версия", {
            'fields': ['title_ru', 'content_ru'],
        }),
        ("Английская версия", {
            'fields': ['title_en', 'content_en'],
        }),
        ("Кыргызская версия", {
            'fields': ['title_ky', 'content_ky'],
        }),
    )
    list_display = ('title', 'category', 'published_at')
    search_fields = ('title', 'content')
    list_filter = ('category', 'published_at')
    ordering = ('-published_at',)
    readonly_fields = ('published_at',)

# ---------------------------
# 3️⃣ ContactInfo by BushrooTX
# ---------------------------
