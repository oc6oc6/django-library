
from django.urls import include, path
from . import views

urlpatterns = [
    path('', views.regist),
    path('adminka', views.adminka),
    path('forma', views.forma),
    path('zayavka', views.zayavka),
    path('avtoriz', views.avtoriz)
]
