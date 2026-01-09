from django.db import models
from ckeditor.fields import RichTextField

# Create your models here.


class Expense(models.Model):
    title= models.CharField(max_length=255)
    amount= models.IntegerField(default=0)
    description = RichTextField(blank=True,null=True)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.title

class ProductCategory(models.Model):
    category= models.CharField(max_length=255)
    icon= models.ImageField(upload_to="productcategoryicons/",blank=True,null=True)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.category
    class Meta:
        verbose_name_plural="product_categories"

class SubCategory(models.Model):
    subcategory=models.CharField(max_length=255)
    category=models.ForeignKey(ProductCategory, on_delete=models.CASCADE , null=True,default=1)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.subcategory
    class Meta:
        verbose_name_plural="subcategories"

class Brand(models.Model):
    brand= models.CharField(max_length=255)
    logo= models.ImageField(upload_to="brand/",blank=True,null=True)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.brand
        
class Product(models.Model):
    title=models.CharField(max_length=255)
    opening_stock=models.IntegerField(default=0)
    current_stock=models.IntegerField(default=0)
    subcategory=models.ForeignKey(SubCategory, on_delete=models.CASCADE , null=True,default=1)
    brand=models.ForeignKey(Brand, on_delete=models.CASCADE , null=True,default=1)
    description = RichTextField(blank=True,null=True)
    image=models.ImageField(upload_to="product/",blank=True,null=True)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.title

class Purchase(models.Model):
    invoice_no=models.CharField(max_length=255)
    supplier=models.CharField(max_length=255,blank=True,null=True)
    phone=models.CharField(max_length=255,blank=True,null=True)
    mode=models.CharField(max_length=255,blank=True,null=True)
    status=models.CharField(max_length=255,default='Pending')
    amount=models.CharField(max_length=255,blank=True,null=True)
    rate=models.CharField(max_length=255,blank=True,null=True)
    GST=models.CharField(max_length=255,blank=True,null=True)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.invoice_no + ' | ' +str(self.postdate)

class Purchase_items(models.Model):
    qty=models.CharField(max_length=255)
    rate=models.CharField(max_length=255)
    amount=models.CharField(max_length=255)
    invoice=models.ForeignKey(Purchase, on_delete=models.CASCADE , null=True,default=1)
    product=models.ForeignKey(Product, on_delete=models.CASCADE , null=True,default=1)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.amount + ' | ' +str(self.postdate)
    class Meta:
        verbose_name_plural="Purchase Items"

class Sales(models.Model):
    invoice_no=models.CharField(max_length=255)
    customer=models.CharField(max_length=255,blank=True,null=True)
    phone=models.CharField(max_length=255,blank=True,null=True)
    mode=models.CharField(max_length=255,blank=True,null=True)
    status=models.CharField(max_length=255,default='Pending')
    amount=models.CharField(max_length=255,blank=True,null=True)
    CGST=models.CharField(max_length=255,blank=True,null=True)
    SGST=models.CharField(max_length=255,blank=True,null=True)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.invoice_no + ' | ' +str(self.postdate)
    class Meta:
        verbose_name_plural="Sales"

class Sales_items(models.Model):
    qty=models.CharField(max_length=255)
    rate=models.CharField(max_length=255)
    amount=models.CharField(max_length=255)
    invoice=models.ForeignKey(Sales, on_delete=models.CASCADE , null=True,default=1)
    product=models.ForeignKey(Product, on_delete=models.CASCADE , null=True,default=1)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.amount + ' | ' +str(self.postdate)
    class Meta:
        verbose_name_plural="Sales Items"


class GalleryImage(models.Model):
    name=models.CharField(max_length=255)
    image=models.ImageField(upload_to="gallery/",blank=True,null=True)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.name + ' | ' +str(self.postdate)

class Faq(models.Model):
    question= models.CharField(max_length=255)
    answer = RichTextField(blank=True,null=True)
    postdate= models.DateField(auto_now_add=True)
    def __str__(self):        
        return f'{self.question}' + ' | ' +str(self.postdate)

# class ArticleCategory(models.Model):
#     category= models.CharField(max_length=255)
#     icon= models.ImageField(upload_to="articlecategoryicons/",blank=True,null=True)
#     postdate= models.DateField(auto_now_add=True)
#     def __str__(self):
#         return self.category
#     class Meta:
#         verbose_name_plural="article_categories"

class Article(models.Model):
    title=models.CharField(max_length=255)
    articleimage=models.ImageField(upload_to="article/",blank=True,null=True)
    # category=models.ForeignKey(ArticleCategory,on_delete=models.CASCADE,default=1)
    content=RichTextField(blank=True,null=True)
    postdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.title + ' | ' +str(self.postdate)







