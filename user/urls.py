from django.urls import path
from .import views
from django.contrib.auth import views as auth_views
from django.conf.urls import include

urlpatterns=[
    path('message/', views.message,name="message"),
    path("accounts/", include("django.contrib.auth.urls")),

    path('reset_password/', auth_views.PasswordResetView.as_view(
        template_name='registration/password_reset_form.html',
        html_email_template_name='registration/html_password_reset_email.html',
        email_template_name='registration/password_reset_email.html',  
    ), name="password_reset"),
]