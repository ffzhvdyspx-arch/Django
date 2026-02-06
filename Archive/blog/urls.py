from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<slug:post_slug>/', views.post_detail, name='post_detail'),
    path('tag/<slug:tag_slug>/', views.posts_by_tag, name='posts_by_tag'),
]