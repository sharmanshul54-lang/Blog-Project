from django.shortcuts import render
from .models import Post, Comment, Like
from django.shortcuts import render, redirect
from .forms import PostForm, CommentForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from rest_framework.response import Response
from rest_framework.decorators import api_view


# Create your views here.

def post_list(request):

    posts = Post.objects.all()

    return render(request, 'blog/post_list.html', {'posts': posts})#context


@login_required# If a user isn't logged in, they are immediately kicked out and sent to the login page
def create_post(request):

    if request.method == 'POST':

        form = PostForm(request.POST)

        if form.is_valid():

            post = form.save(commit=False) #Create the post object in memory, but don't save it to the database

            post.author = request.user

            post.save()

            return redirect('post_list')

    else:

        form = PostForm()

    return render(request, 'blog/create_post.html', {'form': form})


@login_required
def update_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        return redirect('post_list')

    if request.method == 'POST':

        form = PostForm(request.POST, instance=post)

        if form.is_valid():

            form.save()

            return redirect('post_list')

    else:

        form = PostForm(instance=post)

    return render(request, 'blog/update_post.html', {'form': form})

@login_required
def delete_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        return redirect('post_list')

    post.delete()

    return redirect('post_list')

@login_required
def post_detail(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    comments = post.comments.all()

    form = CommentForm()

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })

@login_required
def add_comment(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':

        form = CommentForm(request.POST)

        if form.is_valid():

            comment = form.save(commit=False)

            comment.user = request.user
            comment.post = post

            comment.save()

    return redirect('post_detail', post_id=post.id)

@login_required
def delete_comment(request, comment_id):

    comment = get_object_or_404(Comment, id=comment_id)

    if comment.user != request.user:
        return redirect('post_list')

    post_id = comment.post.id

    comment.delete()

    return redirect('post_detail', post_id=post_id)

@login_required
def my_posts(request):

    posts = Post.objects.filter(author=request.user)

    return render(
        request,
        'blog/my_posts.html',
        {'posts': posts}
    )

@login_required
def like_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)

    already_liked = Like.objects.filter(
        post=post,
        user=request.user
    ).exists()

    if not already_liked:

        Like.objects.create(
            post=post,
            user=request.user
        )

    return redirect('post_detail', post_id=post.id)

# from rest_framework.response import Response
# from rest_framework.decorators import api_view

@api_view(['GET'])
def hello_api(request):
    return Response({
        'message': 'Hello Anshul'
    })