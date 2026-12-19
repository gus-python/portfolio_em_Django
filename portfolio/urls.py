from django.contrib import admin
from django.urls import path, include
from seo import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('seo.urls_seo'))
]
