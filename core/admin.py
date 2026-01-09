from django.contrib import admin
from .models import Article,Faq,ProductCategory,SubCategory,Brand,Product,GalleryImage,Purchase,Sales,Sales_items,Purchase_items,Expense

# Register your models here.

# admin.site.register(ArticleCategory)
admin.site.register(Article)
admin.site.register(Faq)
admin.site.register(ProductCategory)
admin.site.register(SubCategory)
admin.site.register(Brand)
admin.site.register(Product)
admin.site.register(GalleryImage)
admin.site.register(Purchase)
admin.site.register(Sales)
admin.site.register(Sales_items)
admin.site.register(Purchase_items)
admin.site.register(Expense)
