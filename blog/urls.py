from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog, name='blog'),
    path('about/', views.About, name='about'),
    path('contact/', views.Contact, name='contact'),
    path('ancient/', views.Ancient, name='ancient'),
    path('ancient/<int:post_id>/', views.anera_detail, name='andet'),
    path('islamic/', views.Islamic, name='islamic'),
    path('islamic/<int:post_id>/', views.isera_detail, name='isdet'),
    ]
