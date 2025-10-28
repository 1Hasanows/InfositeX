from rest_framework import viewsets
from .models import Category, Article, ContactInfo
from .serializers import CategorySerializer, ArticleSerializer, ContactInfoSerializer

# ---------------------------
# 1️⃣ CategoryViewSet by BushrooTX
# ---------------------------
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# ---------------------------
# 2️⃣ ArticleViewSet by BushrooTX
# ---------------------------
class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer


# ---------------------------
# 3️⃣ ContactInfoViewSet by BushrooTX
# ---------------------------
class ContactInfoViewSet(viewsets.ModelViewSet):
    queryset = ContactInfo.objects.all()
    serializer_class = ContactInfoSerializer


