from django.contrib import admin
from .models import Thread, Message
#from .models import Thread, Message, FailedLogin # fix to flaw 5

admin.site.register(Thread)
admin.site.register(Message)
#admin.site.register(FailedLogin) # fix to flaw 5
