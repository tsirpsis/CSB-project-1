from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('<int:thread_id>/', views.thread, name='thread'),
    path('delete/', views.delete_thread , name='delete'),
    path('userpage/<int:user_id>/', views.userpage , name='userpage'), # flaw 1
    #path('userpage/', views.userpage , name='userpage'), # fix to flaw 1
    path('search/', views.search , name='search'),
]
