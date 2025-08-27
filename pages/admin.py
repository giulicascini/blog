from django.contrib import admin
from .models import Page

admin.site.register
@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    search_fields = ("title", "subtitle", "body")
    list_filter = ("created_at",)