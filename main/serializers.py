from rest_framework import serializers
from .models import Category, Article, ContactInfo

# ---------------------------
# 1️⃣ CategorySerializer by BushrooTX
# ---------------------------
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            'id',
            'name',
            'name_ru', 'name_en', 'name_ky',
            'description',
            'description_ru', 'description_en', 'description_ky',
        ]


# ---------------------------
# 2️⃣ ArticleSerializer by BushrooTX
# ---------------------------
class ArticleSerializer(serializers.ModelSerializer):
    category_name = serializers.ReadOnlyField(source='category.name')

    class Meta:
        model = Article
        fields = [
            'id',
            'category', 'category_name',
            'title', 'title_ru', 'title_en', 'title_ky',
            'content', 'content_ru', 'content_en', 'content_ky',
            'image',
            'published_at',
        ]


# ---------------------------
# 3️⃣ ContactInfoSerializer by BushrooTX
# ---------------------------
class ContactInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInfo
        fields = [
            'id',
            'company_name', 'company_name_ru', 'company_name_en', 'company_name_ky',
            'about', 'about_ru', 'about_en', 'about_ky',
            'address', 'address_ru', 'address_en', 'address_ky',
            'phone',
            'email',
            'working_hours', 'working_hours_ru', 'working_hours_en', 'working_hours_ky',
            'facebook_link',
            'instagram_link',
            'telegram_link',
        ]
