from django.shortcuts import render, redirect
from django.views.generic import DetailView, UpdateView, DeleteView
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from .models import Articles, ArticleReadProgress
from .forms import ArticlesForm


def articles_home(request):
    """Страница со всеми статьями."""
    articles = Articles.objects.order_by('-date')
    return render(request, 'articles/articles_home.html', {'articles': articles})


class ArticlesDetailView(DetailView):
    """Страница конкретной статьи."""
    model = Articles
    template_name = 'articles/details_view.html'
    context_object_name = 'article'


class ArticlesUpdateView(UpdateView):
    """Редактирование статьи."""
    model = Articles
    template_name = "articles/create.html"
    form_class = ArticlesForm


class ArticlesDeleteView(DeleteView):
    """Удаление статьи."""
    model = Articles
    success_url = '/articles/'
    template_name = "articles/articles-delete.html"


def create(request):
    """Создание новой статьи."""
    error = ''
    if request.method == "POST":
        form = ArticlesForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('articles:articles_home')
        else:
            error = "Форма была неверной"

    form = ArticlesForm()
    return render(request, "articles/create.html", {'form': form, 'error': error})


def mark_article_read(request, pk):
    """API для отметки статьи как прочитанной (вызывается из JS)."""
    if request.method == 'POST' and request.user.is_authenticated:
        article = get_object_or_404(Articles, pk=pk)
        obj, created = ArticleReadProgress.objects.get_or_create(
            user=request.user,
            article=article
        )
        if created:
            return JsonResponse({'status': 'ok', 'message': 'Статья отмечена как прочитанная'})
        else:
            return JsonResponse({'status': 'ok', 'message': 'Уже прочитано'})

    return JsonResponse({'status': 'error', 'message': 'Не авторизован или не POST'}, status=400)