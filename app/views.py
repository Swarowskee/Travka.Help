from django.shortcuts import render, get_object_or_404, redirect
from datetime import datetime
from django import forms
from .forms import FeedbackForm, BlogForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Blog, Comment, Category, Product
from django.contrib.auth.decorators import user_passes_test


class CommentForm(forms.Form):
    text = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 4, 'class': 'form-control', 'placeholder': 'Введите ваш комментарий...'}),
        required=True,
        label='Текст комментария'
    )


def home(request):
    categories = Category.objects.all().order_by('order')
    latest_posts = Blog.objects.all().order_by('-posted')[:3]
    return render(request, 'app/index.html', {
        'title': 'Travka.Help - Главная страница',
        'year': datetime.now().year,
        'categories': categories,
        'latest_posts': latest_posts,
    })


def about(request):
    return render(request, 'app/about.html', {'title': 'О проекте Travka.Help', 'year': datetime.now().year})


def contact(request):
    return render(request, 'app/contact.html', {'title': 'Контакты - Travka.Help', 'year': datetime.now().year})


def catalog(request):
    products = Product.objects.filter(in_stock=True)
    return render(request, 'app/catalog.html', {'title': 'Каталог растений - Travka.Help', 'year': datetime.now().year, 'products': products})


def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, in_stock=True)
    return render(request, 'app/category_products.html', {
        'title': f'{category.name} - Travka.Help',
        'year': datetime.now().year,
        'category': category,
        'products': products,
    })


def categories_list(request):
    categories = Category.objects.all().order_by('order')
    return render(request, 'app/categories.html', {'title': 'Категории растений - Travka.Help', 'year': datetime.now().year, 'categories': categories})


def blogpost(request, parametr):
    post_1 = get_object_or_404(Blog, id=parametr)
    posts = Blog.objects.all().order_by('-posted')
    comments = Comment.objects.filter(post=post_1)
    
    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect('login')
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(post=post_1, author=request.user, text=form.cleaned_data['text'])
            return redirect('blogpost', parametr=post_1.id)
    else:
        form = CommentForm()

    return render(request, 'app/blogpost.html', {
        'post_1': post_1,
        'posts': posts,
        'comments': comments,
        'form': form,
        'title': post_1.title,
        'year': datetime.now().year,
    })


def blog(request):
    posts = Blog.objects.all().order_by('-posted')
    return render(request, 'app/blog.html', {'posts': posts, 'title': 'Блог о растениях - Travka.Help', 'year': datetime.now().year})


@user_passes_test(lambda u: u.is_superuser)
def newpost(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog_post = form.save(commit=False)
            blog_post.posted = datetime.now()
            blog_post.save()
            return redirect('blogpost', parametr=blog_post.id)
    else:
        form = BlogForm()
    return render(request, 'app/newpost.html', {'form': form, 'title': 'Добавить статью о растениях', 'year': datetime.now().year})


def videopost(request):
    return render(request, 'app/videopost.html', {'title': 'Видео о растениях - Travka.Help', 'year': datetime.now().year})


def feedback(request):
    success = False
    submitted_data = None
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            cleaned_data = form.cleaned_data
            submitted_data = {
                'name': cleaned_data.get('name', ''),
                'email': cleaned_data.get('email', ''),
                'general_rating': cleaned_data.get('general_rating', 'Не указано'),
                'navigation_rating': cleaned_data.get('navigation_rating', 'Не указано'),
                'recommend': cleaned_data.get('recommend', 'Не указано'),
                'visit_frequency': cleaned_data.get('visit_frequency', 'Не указано'),
                'discovery': cleaned_data.get('discovery', 'Не указано'),
                'liked_features': ', '.join(cleaned_data.get('liked_features', [])) or 'Ничего не отмечено',
                'suggestions': cleaned_data.get('suggestions', 'Не указано'),
                'newsletter': 'Да' if cleaned_data.get('newsletter_subscription', False) else 'Нет',
            }
            success = True
    else:
        form = FeedbackForm()
    return render(request, 'app/feedback.html', {'form': form, 'submitted_data': submitted_data, 'success': success, 'title': 'Обратная связь - Travka.Help', 'year': datetime.now().year})


def registration(request):
    if request.method == "POST":
        regform = UserCreationForm(request.POST)
        if regform.is_valid():
            user = regform.save()
            login(request, user)
            return redirect('home')
    else:
        regform = UserCreationForm()
    return render(request, 'app/registration.html', {'regform': regform, 'title': 'Регистрация - Travka.Help', 'year': datetime.now().year})