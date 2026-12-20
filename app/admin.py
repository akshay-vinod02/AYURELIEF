from django.contrib import admin
from .models import Disease, Remedy, Contact, DoshaTest, Feedback, UserActivityLog

@admin.register(UserActivityLog)
class UserActivityLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity_type', 'timestamp')
    list_filter = ('activity_type', 'timestamp')
    search_fields = ('user__username',)


@admin.register(Disease)
class DiseaseAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name", "description")


@admin.register(Remedy)
class RemedyAdmin(admin.ModelAdmin):
    list_display = ("remedy_name", "disease")
    list_filter = ("disease",)
    search_fields = ("remedy_name", "ingredients", "instructions")


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    search_fields = ('name', 'email')


@admin.register(DoshaTest)
class DoshaTestAdmin(admin.ModelAdmin):
    list_display = ('user', 'result', 'last_updated')
    search_fields = ('user__username', 'result')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('name', 'email', 'comments')