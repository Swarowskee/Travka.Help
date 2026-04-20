from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from datetime import datetime

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название категории")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="URL-метка")
    icon = models.CharField(max_length=10, default='🌿', verbose_name="Иконка")
    description = models.TextField(blank=True, verbose_name="Описание категории")
    order = models.IntegerField(default=0, verbose_name="Порядок сортировки")
    
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название растения")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name="Категория")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    icon = models.CharField(max_length=10, default='🌱', verbose_name="Иконка")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Изображение")
    in_stock = models.BooleanField(default=True, verbose_name="В наличии")
    
    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        ordering = ['category', 'name']
    
    def __str__(self):
        return f"{self.name}"

class Blog(models.Model):
    title = models.CharField(max_length=100, unique=True, verbose_name="Заголовок статьи")
    description = models.TextField(verbose_name="Краткое содержание")
    content = models.TextField(verbose_name="Полное содержание")
    posted = models.DateTimeField(default=datetime.now, db_index=True, verbose_name="Опубликована")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Категория")
    image = models.ImageField(upload_to='blog_images/', blank=True, null=True, verbose_name="Изображение")
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-posted']

class Comment(models.Model):
    text = models.TextField(verbose_name="Текст комментария")
    date = models.DateTimeField(default=datetime.now, db_index=True, verbose_name="Дата добавления")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор комментария")
    post = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='comments', verbose_name="Статья блога")
    
    class Meta:
        ordering = ["-date"]
    
    def __str__(self):
        return f"Комментарий {self.author} к {self.post.title}"