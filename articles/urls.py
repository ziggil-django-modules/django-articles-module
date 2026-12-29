from django.urls import path
from . import views

app_name = 'articles'

urlpatterns = [
    path('', views.articles_home, name='articles_home'),
    path('create', views.create, name='create'),
    path('<int:pk>', views.ArticlesDetailView.as_view(), name='articles-detail'),
    path('<int:pk>/update', views.ArticlesUpdateView.as_view(), name='articles-update'),
    path('<int:pk>/delete', views.ArticlesDeleteView.as_view(), name='articles-delete'),
    path('<int:pk>/mark-read', views.mark_article_read, name='mark-read'),
]