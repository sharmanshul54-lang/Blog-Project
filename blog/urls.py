from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('create/', views.create_post, name='create_post'),
    path('update/<int:post_id>/', views.update_post, name='update_post'),
    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('post/<int:post_id>/comment/', views.add_comment, name='add_comment'),
    path('comment/delete/<int:comment_id>/',views.delete_comment,name='delete_comment'),
    path('my-posts/',views.my_posts,name='my_posts'),
    path('like/<int:post_id>/', views.like_post,name='like_post'),
    path('hello/', views.hello_api, name='hello_api'),
]