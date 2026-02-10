
from django.contrib import admin
from django.urls import path

from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', HomeView, name='home'),

    path('articles/<slug:slug>/', ArticleDetailView, name='article-detail'),

    path('register/', RegisterView.as_view(), name='register'),

    path('login/', LoginView.as_view(), name='login'),

    path('logout/', LogoutView, name='logout'),

    path('my-articles/', MyArticlesView, name='my-articles'),

    path('articles/<slug:slug>/edit/', ArticleEditView, name='article-edit'),

    path('articles/<slug:slug>/delete/', ArticleDeleteView, name='article-delete'),
]
