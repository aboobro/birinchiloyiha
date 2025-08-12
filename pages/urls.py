from django.urls import path
from .views import homapageviewpage , abboutpageview , ownerpageview

urlpatterns = [
    path('', homapageviewpage.as_view(), name='homepage'),
    path('about', abboutpageview.as_view(), name='about'),
    path('owner', ownerpageview.as_view(), name='owner'),
]