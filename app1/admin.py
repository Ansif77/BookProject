from django.contrib import admin
from .models import Book,Cart

# Register your models here.

# class BookAdmin(admin.ModelAdmin):
    # list_display =('name','author','price','description','cover')
    # list_filter = ('author','price')
    # search_fields = ('name','price')
    # list_editable = ['price']


class BookPirivilage(admin.ModelAdmin):
    list_display =('name','author','price','description','cover')
    list_filter = ('author','price')
    search_fields = ('name','price')
    list_editable = ['price']

    actions = ['make_free']

    def make_free(self,request,queryset):
        queryset.update(price=0)
        self.message_user(request, 'book marked as free.')
    make_free.short_description= 'Mark selected books as free'






admin.site.register(Book,BookPirivilage)
admin.site.register(Cart)