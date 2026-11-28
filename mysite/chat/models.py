from django.db import models
from django.contrib.auth.models import User

class Thread(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    header = models.CharField(max_length=500)
    content = models.TextField()
    pub_date = models.DateTimeField('date sent')

    def __str__(self):
        return self.header

class Message(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    thread =  models.ForeignKey(Thread, on_delete=models.CASCADE)
    message = models.TextField()

    def __str__(self):
        return self.message
