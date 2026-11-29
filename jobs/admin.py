from django.contrib import admin
from .models import Job, SavedJob


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "company_name",
        "location",
        "job_type",
        "is_active",
        "created_at",
    )

    list_filter = (
        "job_type",
        "is_active",
        "location",
    )

    search_fields = (
        "title",
        "company_name",
        "location",
        "skills",
    )

    ordering = ("-created_at",)


@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ("candidate", "job", "saved_at")