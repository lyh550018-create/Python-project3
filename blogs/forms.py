from django import forms

from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    """新建/编辑帖子共用的表单：只暴露标题与正文两个字段。"""

    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        labels = {'title': '标题', 'text': '正文'}
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}
