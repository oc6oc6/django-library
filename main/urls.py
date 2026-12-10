
from django.urls import include, path
from . import views

urlpatterns = [
    path('', views.regist, name='regist'),
    path('adminka/', views.adminka, name='adminka'),
    path('forma/', views.forma, name='forma'),
    path('zayavka/', views.zayavka, name='zayavka'),
    path('avtoriz/', views.avtoriz, name='avtoriz'),
]
