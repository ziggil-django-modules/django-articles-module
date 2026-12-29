from django.db import models


class Articles(models.Model):
    # Типы полей: CharField — ограниченная строка, TextField — большой текст, DateTimeField — дата и время
    title = models.CharField('Название', max_length=50, default='Статья')
    anons = models.CharField('Анонс', max_length=50, default='Статья')
    full_text = models.TextField('Статья')
    date = models.DateTimeField('Дата')

    def __str__(self):
        return f"Статья: {self.title}"

    def get_absolute_url(self):
        return f'/articles/{self.id}'

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"


class ArticleReadProgress(models.Model):
    """Отслеживание прогресса чтения статей пользователями."""
    # Связь с пользователем (кто прочитал)
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
        verbose_name='Пользователь'
    )
    # Связь со статьей (какую прочитал)
    article = models.ForeignKey(
        Articles,
        on_delete=models.CASCADE,
        verbose_name='Статья'
    )
    # Когда прочитал
    read_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата прочтения'
    )

    class Meta:
        verbose_name = 'Прогресс чтения'
        verbose_name_plural = 'Прогресс чтения'
        unique_together = ('user', 'article')  # Один пользователь — одна статья

    def __str__(self):
        return f"{self.user.username} прочитал {self.article.title}"