from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<int:id>', views.post_detail, name='post_detail'),
    path('category/<int:id>', views.category_posts, name='category_posts'),
]