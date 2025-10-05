from django.urls import path
from django.contrib import admin
from .views import yollo

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', yollo, name='yollo'),
    ]