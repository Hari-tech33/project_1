from django.urls import path
from gallery_website import views
urlpatterns = [
    path('', views.contact),
    path('gallery/', views.gallery, name= 'gallery')
]