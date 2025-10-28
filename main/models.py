from django.db import models
from ckeditor.fields import RichTextField

# ---------------------------
# 1️⃣ Category by BushrooTX
# ---------------------------
class Category(models.Model):
    name = models.CharField(
        max_length=200, 
        verbose_name="Название категории"
    )
    description = RichTextField(
        blank=True, 
        null=True, 
        verbose_name="Описание категории"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


# ---------------------------
# 2️⃣ Article by BushrooTX
# ---------------------------

class Article(models.Model):
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        related_name="articles",
        verbose_name="Категория статьи"
    )
    title = models.CharField(
        max_length=200, 
        verbose_name="Заголовок статьи"
    )
    content = RichTextField(
        verbose_name="Содержимое статьи"
    )
    image = models.ImageField(
        upload_to="articles/", 
        blank=True, 
        null=True, 
        verbose_name="Изображение статьи"
    )
    published_at = models.DateTimeField(
        auto_now_add=True, 
        verbose_name="Дата публикации"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"
        ordering = ["-published_at"]


# ---------------------------
# 3️⃣ ContactInfo by BushrooTX
# ---------------------------

class ContactInfo(models.Model):
    company_name = models.CharField(
        max_length=200, 
        verbose_name="Название компании"
    )
    about = RichTextField(
        verbose_name="О компании"
    )
    address = models.CharField(
        max_length=255, 
        verbose_name="Адрес компании"
    )
    phone = models.CharField(
        max_length=50, 
        verbose_name="Телефон"
    )
    email = models.EmailField(
        verbose_name="Электронная почта"
    )
    working_hours = models.CharField(
        max_length=100, 
        verbose_name="Часы работы"
    )
    facebook_link = models.URLField(
        blank=True, 
        null=True, 
        verbose_name="Ссылка на Facebook"
    )
    instagram_link = models.URLField(
        blank=True, 
        null=True, 
        verbose_name="Ссылка на Instagram"
    )
    telegram_link = models.URLField(
        blank=True, 
        null=True, 
        verbose_name="Ссылка на Telegram"
    )

    def __str__(self):
        return self.company_name

    class Meta:
        verbose_name = "Контактная информация"
        verbose_name_plural = "Контактная информация"
