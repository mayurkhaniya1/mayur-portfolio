from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages
from .models import BlogPost, Category, Comment
from .forms import CommentForm


def blog_list(request):
    posts = BlogPost.objects.filter(status='published')
    categories = Category.objects.all()
    
    # Category Filter
    category_slug = request.GET.get('category')
    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        posts = posts.filter(category=selected_category)
        
    # Search Query
    query = request.GET.get('q')
    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(body__icontains=query) |
            Q(summary__icontains=query)
        )
        
    context = {
        'posts': posts,
        'categories': categories,
        'selected_category': selected_category,
        'query': query,
        'active_page': 'blog',
    }
    return render(request, 'blog/blog_list.html', context)


def blog_detail(request, slug):
    # Support staff previewing drafts
    if request.user.is_staff:
        post = get_object_or_404(BlogPost, slug=slug)
    else:
        post = get_object_or_404(BlogPost, slug=slug, status='published')
        
    comments = post.comments.filter(active=True)
    new_comment = None
    
    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            new_comment = comment_form.save(commit=False)
            new_comment.post = post
            new_comment.save()
            messages.success(request, "Your comment has been posted successfully!")
            return redirect('blog:blog_detail', slug=post.slug)
    else:
        comment_form = CommentForm()
        
    # Query related posts (same category, excluding current post)
    related_posts = BlogPost.objects.filter(status='published', category=post.category).exclude(id=post.id)[:3]
    
    context = {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'related_posts': related_posts,
        'active_page': 'blog',
    }
    return render(request, 'blog/blog_detail.html', context)
