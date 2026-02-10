from django.contrib import admin

# Register your models here.
from .models import Post
from .models import eradet
from .models import eraisl

admin.site.register(Post)
admin.site.register(eradet)
admin.site.register(eraisl)
