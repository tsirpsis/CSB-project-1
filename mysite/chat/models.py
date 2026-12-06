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

# Flaw 5: Security Logging and Monitoring Failures - fix
#class FailedLogin(models.Model):
#    username = models.CharField(max_length=50)
#    ip_address = models.CharField(max_length=50)
#    timestamp = models.DateTimeField(auto_now_add=True)

#    def __str__(self):
#        return f"Failed login at [{self.timestamp}] by username: [{self.username}], ip address: [{self.ip_address}]"
