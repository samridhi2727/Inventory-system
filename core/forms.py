from django import forms
from .models import Article,Faq,GalleryImage,ProductCategory,SubCategory,Brand,Product,Expense
from ckeditor.widgets import CKEditorWidget
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class ProductCategoryForm(forms.ModelForm):
    class Meta:
        model=ProductCategory
        fields=('category','icon')
        widgets={
            'category':forms.TextInput(attrs={'class':'form-control'}),
        }
class MemberForm(UserCreationForm):
    class Meta:
        model=User
        fields=('first_name','last_name','username','email','password1','password2')
        widgets={
            'first_name':forms.TextInput(attrs={'class':'form-control'}),
            'last_name':forms.TextInput(attrs={'class':'form-control'}),
            'username':forms.TextInput(attrs={'class':'form-control'}),
            'email':forms.EmailInput(attrs={'class':'form-control'}),
            'password1':forms.PasswordInput(attrs={'class':'form-control'}),
            'password2':forms.PasswordInput(attrs={'class':'form-control'}),
        }

class ExpenseForm(forms.ModelForm):
    class Meta:
        model=Expense
        fields=('title','amount')
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'amount':forms.TextInput(attrs={'class':'form-control'}),
        }

subcategories=SubCategory.objects.all().values_list('category','category')
brand=Brand.objects.all().values_list('brand','brand')
class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields=('title','subcategory','brand','description','image','opening_stock')
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'opening_stock':forms.NumberInput(attrs={'class':'form-control'}),
            'subcategory':forms.Select(attrs={'class':'form-control'},choices=subcategories),
            'brand':forms.Select(attrs={'class':'form-control'},choices=brand),
            'description':forms.TextInput(attrs={'class':'form-control'}),
        }
products=Product.objects.all().values_list('title','title')
# class PurchaseForm(forms.ModelForm):
#     class Meta:
#         model=Purchase
#         fields=('product','qty','rate','amount','seller')
#         widgets={
#             'product':forms.Select(attrs={'class':'form-control'},choices=products),
#             'qty':forms.TextInput(attrs={'class':'form-control'}),
#             'rate':forms.TextInput(attrs={'class':'form-control'}),
#             'amount':forms.TextInput(attrs={'class':'form-control'}),
#             'seller':forms.TextInput(attrs={'class':'form-control'}),
#         }

productcategory=ProductCategory.objects.all().values_list('category','category')
class SubCategoryForm(forms.ModelForm):
    class Meta:
        model=SubCategory
        fields=('subcategory','category')
        widgets={
            'subcategory':forms.TextInput(attrs={'class':'form-control'}),
            'category':forms.Select(attrs={'class':'form-control'},choices=productcategory),
        }
    
class BrandForm(forms.ModelForm):
    class Meta:
        model=Brand
        fields=('brand','logo')
        widgets={
            'brand':forms.TextInput(attrs={'class':'form-control'}),
        }

class GalleryImageForm(forms.ModelForm):
    class Meta:
        model=GalleryImage
        fields=('name','image')
        widgets={
            'name':forms.TextInput(attrs={'class':'form-control'}),
        }

# class ArticleCategoryForm(forms.ModelForm):
#     class Meta:
#         model=ArticleCategory
#         fields=('category','icon')
#         widgets={
#             'category':forms.TextInput(attrs={'class':'form-control'}),
#         }
# types=ArticleCategory.objects.all().values_list('category','category')

class ArticleForm(forms.ModelForm):
    content= forms.CharField(widget=CKEditorWidget())
    class Meta:
        model=Article
        fields=('title','content','articleimage')
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control'}),
        }

class FaqForm(forms.ModelForm):
    answer=forms.CharField(widget=CKEditorWidget())
    class Meta:
        model=Faq
        fields=('question','answer')
        widgets={
            'question':forms.TextInput(attrs={'class':'form-control'}),
        }

