from django.urls import path
from .import views

from django.contrib.auth.decorators import login_required

urlpatterns=[
path('dashboard', views.dashboard,name="dashboard"),
path('inventory', views.inventory,name="inventory"),
path('inventory_masters', views.inventory_masters,name="inventory_masters"),
path('monthlyreport', views.monthlyreport,name="monthlyreport"),


    # Product Category
    path('addproductcategory/',views.add_productcategory.as_view(),name="addproductcategory"),
    path('listproductcategory/',views.list_productcategory.as_view(),name="listproductcategory"),
    path('deleteproductcategory/<pk>/',views.delete_productcategory.as_view(),name="deleteproductcategory"),
    path('updateproductcategory/<pk>/',views.update_productcategory.as_view(),name="updateproductcategory"),

    # Expense    
    path('addexpense/',views.add_expense.as_view(),name="addexpense"),
    path('listexpense/',views.list_expense.as_view(),name="listexpense"),
    path('deleteexpense/<pk>/',views.delete_expense.as_view(),name="deleteexpense"),
    path('updateexpense/<pk>/',views.update_expense.as_view(),name="updateexpense"),

    # Product
    path('addproduct/',views.add_product.as_view(),name="addproduct"),
    path('listproduct/',views.list_product.as_view(),name="listproduct"),
    path('deleteproduct/<pk>/',views.delete_product.as_view(),name="deleteproduct"),
    path('updateproduct/<pk>/',views.update_product.as_view(),name="updateproduct"),

    # # Purchase
    # path('addpurchase/',views.add_product.as_view(),name="addpurchase"),
    path('listpurchase/',views.list_purchase.as_view(),name="listpurchase"),
    # path('deletepurchase/<pk>/',views.delete_product.as_view(),name="deletepurchase"),
    # path('updatepurchase/<pk>/',views.update_product.as_view(),name="updatepurchase"),

    path('listsale/',views.list_sale.as_view(),name="listsale"),
    
    # Product
    path('addproduct/',views.add_product.as_view(),name="addproduct"),
    path('listproduct/',views.list_product.as_view(),name="listproduct"),
    path('deleteproduct/<pk>/',views.delete_product.as_view(),name="deleteproduct"),
    path('updateproduct/<pk>/',views.update_product.as_view(),name="updateproduct"),
    
    # Sub-Category
    path('addsubcategory/',views.add_subcategory.as_view(),name="addsubcategory"),
    path('listsubcategory/',views.list_subcategory.as_view(),name="listsubcategory"),
    path('updatesubcategory/<pk>/',views.update_subcategory.as_view(),name="updatesubcategory"),
    path('deletesubcategory/<pk>/',views.delete_subcategory.as_view(),name="deletesubcategory"),

    #Brand
    path('addbrand/',views.add_brand.as_view(),name="addbrand"),
    path('listbrand/',views.list_brand.as_view(),name="listbrand"),
    path('deletebrand/<pk>/',views.delete_brand.as_view(),name="deletebrand"),
    path('updatebrand/<pk>/',views.update_brand.as_view(),name="updatebrand"),

    #GalleryImage
    path('addgalleryimage/',views.add_galleryimage.as_view(),name="addgalleryimage"),
    path('listgalleryimage/',views.list_galleryimage.as_view(),name="listgalleryimage"),
    path('deletegalleryimage/<pk>/',views.delete_galleryimage.as_view(),name="deletegalleryimage"),
    path('updategalleryimage/<pk>/',views.update_galleryimage.as_view(),name="updategalleryimage"),
    
    # Sales
    path('create_sale/',views.create_sale,name='create_sale'),
    path('sale/<pk>',views.sale,name='sale'),
    path('invoice/<pk>',views.invoice,name='invoice'),
    path('delete_sale_item/<id>/<sid>',views.delete_sale_item,name='delete_sale_item'),
    path('saleitems/<pk>',views.saleitems,name='saleitems'),

    # Purchases
    path('create_purchase/',views.create_purchase,name='create_purchase'),
    path('purchase/<pk>',views.purchase,name='purchase'),
    path('delete_purchase_item/<id>/<sid>',views.delete_purchase_item,name='delete_purchase_item'),

    #Contacts & Users
    path('contacts/',views.list_contacts.as_view(),name="contacts"),
    path('addmember/',views.add_user.as_view(),name="addmember"),
    path('users/',views.list_users.as_view(),name="users"),

    # Article
    path('addarticle/',views.add_article.as_view(),name="addarticle"),
    path('listarticle/',views.list_article.as_view(),name="listarticle"),
    path('deletearticle/<pk>/',views.delete_article.as_view(),name="deletearticle"),
    path('updatearticle/<pk>/',views.update_article.as_view(),name="updatearticle"),

    # # ArticleCategory
    # path('addarticlecategory/',views.add_articlecategory.as_view(),name="addarticlecategory"),
    # path('listarticlecategory/',views.list_articlecategory.as_view(),name="listarticlecategory"),
    # path('deletearticlecategory/<pk>/',views.delete_articlecategory.as_view(),name="deletearticlecategory"),
    # path('updatearticlecategory/<pk>/',views.update_articlecategory.as_view(),name="updatearticlecategory"),

    #Faq
    path('addfaq/',views.add_faq.as_view(),name="addfaq"),
    path('listfaq/',views.list_faq.as_view(),name="listfaq"),
    path('deletefaq/<pk>/',views.delete_faq.as_view(),name="deletefaq"),
    path('updatefaq/<pk>/',views.update_faq.as_view(),name="updatefaq"),
]                              
