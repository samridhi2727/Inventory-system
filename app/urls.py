from django.urls import path
from .import views

urlpatterns=[
        path('', views.home, name="home"),
    path('home/', views.home, name="home"),
    path('about/', views.about, name="about"),
    path('contact/', views.contact, name="contact"),
    path('blog/', views.blog, name="blog"),
    path('faq/', views.faq, name="faq"),
    path('article/<id>', views.article, name="article"),
    path('news/', views.news, name="news"),
    path('gallery/', views.gallery, name="gallery"),
]