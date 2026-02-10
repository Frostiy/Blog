from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.views import View

from main.models import *

def HomeView(request):

    articles = Article.objects.all()
    context = {
        'articles': articles
    }

    return render(request, 'index.html', context)

def generate_unique_slug(title):
    base_slug = slugify(title)
    slug = base_slug
    counter = 1
    while Article.objects.filter(slug=slug).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1
    return slug

@login_required
def MyArticlesView(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        context = request.POST.get('context')
        tags_input = request.POST.get('tags')

        slug = generate_unique_slug(title)

        article = Article.objects.create(
            title=title,
            slug=slug,
            context=context,
            author=request.user
        )

        if tags_input:
            tags_list = tags_input.split()
            for t in tags_list:
                tag, created = Tag.objects.get_or_create(name=t)
                article.tags.add(tag)

        return redirect('my-articles')

    articles = Article.objects.filter(author=request.user)
    return render(request, 'my-articles.html', {'articles': articles})

class RegisterView(View):
    def get(self, request):
        return render(request, 'register.html')

    def post(self, request):
        if request.POST.get('username') not in User.objects.values_list('username', flat=True):
            user = User.objects.create_user(
                username=request.POST['username'],
                password=request.POST['password']
            )
            login(request, user)
            return redirect('home')
        return redirect('login')

class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request, user)
            return redirect('home')
        return redirect('login')

def LogoutView(request):
    logout(request)
    return redirect('login')

def ArticleDetailView(request, slug):
    article = get_object_or_404(Article, slug=slug)

    context = {
        'article': article
    }

    return render(request, 'article_detail.html', context)

def ArticleEditView(request, slug):
    article = get_object_or_404(Article, slug=slug)

    # Faqat muallif o‘zi tahrir qila oladi
    if article.author != request.user:
        return redirect('my-articles')

    if request.method == 'POST':
        article.title = request.POST.get('title')
        article.context = request.POST.get('context')

        tags_input = request.POST.get('tags')
        if tags_input:
            tags_list = tags_input.split()
            tags_objs = []
            for t in tags_list:
                tag, created = Tag.objects.get_or_create(name=t)
                tags_objs.append(tag)
            article.tags.set(tags_objs)
        else:
            article.tags.clear()

        article.save()
        return redirect('my-articles')

    return render(request, 'article-edit.html', {'article': article})

@login_required
def ArticleDeleteView(request, slug):
    article = get_object_or_404(Article, slug=slug)

    if article.author == request.user:
        article.delete()

    return redirect('my-articles')