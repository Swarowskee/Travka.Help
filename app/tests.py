import django
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Blog, Comment


class ViewTest(TestCase):
    if django.VERSION[:2] >= (1, 7):
        @classmethod
        def setUpClass(cls):
            super(ViewTest, cls).setUpClass()
            django.setup()
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        self.blog_post = Blog.objects.create(
            title='Тестовая статья о растениях',
            description='Это тестовое описание',
            content='Это тестовое содержание статьи'
        )

    def test_home(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Travka.Help')

    def test_contact(self):
        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Контакты')

    def test_about(self):
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'О проекте')
    
    def test_catalog(self):
        response = self.client.get(reverse('catalog'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Каталог растений')
    
    def test_blog_list(self):
        response = self.client.get(reverse('blog'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Тестовая статья')
    
    def test_blog_detail(self):
        response = self.client.get(reverse('blogpost', args=[self.blog_post.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Тестовая статья о растениях')