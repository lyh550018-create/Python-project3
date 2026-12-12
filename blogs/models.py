from django.contrib.auth.models import User
from django.db import models


class BlogPost(models.Model):
    """一篇博客帖子：标题、正文、发布时间与作者。"""

    title = models.CharField(max_length=200)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
