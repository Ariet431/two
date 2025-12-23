from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Post, Category


def home(request):
    posts = Post.objects.all().order_by('-created_at')
    paginator = Paginator(posts, 3)
    page = request.GET.get('page')
    posts = paginator.get_page(page)
    categories = Category.objects.all()

    return render(request, 'blog/home.html', {
        'posts': posts,
        'categories': categories
    })


def category_posts(request, id):
    category = Category.objects.get(id=id)
    posts = Post.objects.filter(category=category)
    return render(request, 'blog/category_posts.html', {
        'posts': posts,
        'category': category
    })


def post_detail(request, id):
    post = Post.objects.get(id=id)
    return render(request, 'blog/post_detail.html', {
        'post': post
    })
