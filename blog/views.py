from django.shortcuts import render, get_object_or_404
from .models import Post, Tag

def home(request):
    posts = Post.objects.all()
    return render(request, 'blog/home.html', {'posts': posts})


def post_detail(request, post_slug):
    post = get_object_or_404(Post, slug=post_slug)
    return render(request, 'blog/post_detail.html', {'post': post})


def posts_by_tag(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    posts = tag.posts.all()
    return render(request, 'blog/tag_posts.html', {
        'tag': tag,
        'posts': posts
    })