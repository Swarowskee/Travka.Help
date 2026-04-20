from django import forms
from .models import Blog

class FeedbackForm(forms.Form):
    name = forms.CharField(label='Ваше имя', max_length=100, required=True)
    email = forms.EmailField(label='Email', required=True)
    general_rating = forms.ChoiceField(label='Общая оценка', choices=[('5', 'Отлично'), ('4', 'Хорошо'), ('3', 'Нормально'), ('2', 'Плохо'), ('1', 'Ужасно')], widget=forms.RadioSelect)
    navigation_rating = forms.ChoiceField(label='Удобство навигации', choices=[('5', 'Отлично'), ('4', 'Хорошо'), ('3', 'Нормально'), ('2', 'Плохо'), ('1', 'Ужасно')], widget=forms.RadioSelect)
    recommend = forms.ChoiceField(label='Рекомендуете?', choices=[('yes', 'Да'), ('maybe', 'Возможно'), ('no', 'Нет')], widget=forms.RadioSelect)
    visit_frequency = forms.ChoiceField(label='Частота посещений', choices=[('daily', 'Ежедневно'), ('weekly', 'Раз в неделю'), ('monthly', 'Раз в месяц'), ('rarely', 'Редко')], widget=forms.RadioSelect)
    discovery = forms.ChoiceField(label='Как узнали?', choices=[('search', 'Поиск'), ('social', 'Соцсети'), ('friend', 'Друзья'), ('ad', 'Реклама')])
    liked_features = forms.MultipleChoiceField(label='Что понравилось?', choices=[('design', 'Дизайн'), ('content', 'Контент'), ('catalog', 'Каталог'), ('advice', 'Советы')], required=False, widget=forms.CheckboxSelectMultiple)
    suggestions = forms.CharField(label='Пожелания', widget=forms.Textarea, required=False)
    newsletter_subscription = forms.BooleanField(label='Подписка на новости', required=False)
    privacy_agreement = forms.BooleanField(label='Согласие на обработку данных', required=True)

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['title', 'description', 'content', 'image', 'category']