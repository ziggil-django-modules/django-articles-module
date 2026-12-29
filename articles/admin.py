from django.contrib import admin
from .models import Articles, ArticleReadProgress

# Регистрируем модель Articles в админке (стандартное отображение)
admin.site.register(Articles)


@admin.register(ArticleReadProgress)
class ArticleReadProgressAdmin(admin.ModelAdmin):
    # Какие поля показывать в списке записей
    list_display = ('user', 'article', 'read_at')
    
    # По каким полям можно фильтровать (справа в админке)
    list_filter = ('read_at', 'article')
    
    # Поля, по которым работает поиск (сверху в админке)
    search_fields = ('user__username', 'article__title')
    
    # Сортировка по умолчанию (новые сверху)
    ordering = ('-read_at',)