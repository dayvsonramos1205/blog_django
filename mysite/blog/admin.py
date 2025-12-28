from django.contrib import admin
from .models import Post

# Register your models here.

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_date', 'published_date')
    list_filter = ('published_date', 'created_date', 'author')
    search_fields = ('title', 'text')
    ordering = ('-created_date',)
    date_hierarchy = 'created_date'
    fieldsets = (
        ('Informações do Post', {
            'fields': ('title', 'author', 'text')
        }),
        ('Datas', {
            'fields': ('created_date', 'published_date'),
            'classes': ('collapse',)
        }),
    )

admin.site.register(Post, PostAdmin)
