
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "is_completed",
        "priority",
        "due_date",
        "created_at",
    )

    list_filter = (
        "is_completed",
        "priority",
        "created_at",
    )

    search_fields = (
        "title",
        "description",
    )

    list_editable = (
        "is_completed",
        "priority",
    )
