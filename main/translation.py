from modeltranslation.translator import register, TranslationOptions
from .models import Category, Article, ContactInfo

# ---------------------------
# 1️⃣ Category by BushrooTX
# ---------------------------
@register(Category)
class CategoryTranslation(TranslationOptions):
    fields = ('name', 'description')


# ---------------------------
# 2️⃣ Article by BushrooTX
# ---------------------------
@register(Article)
class ArticleTranslation(TranslationOptions):
    fields = ('title', 'content')


# ---------------------------
# 3️⃣ ContactInfo by BushrooTX
# ---------------------------
@register(ContactInfo)
class ContactInfoTranslation(TranslationOptions):
    fields = ('company_name', 'about', 'address', 'working_hours')
