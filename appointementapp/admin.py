from datetime import timedelta

from django.contrib import admin

from .models import Appointement,Doctor
from django.utils import timezone
# Register your models here.
#admin.site.register(Appointement)

class dateappointementfilter(admin.SimpleListFilter):
    title = "Date du rendez-vous"
    parameter_name = "filter"
    def lookups(self, request, model_admin):
        return [("today", "today"),
            ("upcoming", "upcoming"),
            ("this_week", "this week")]

        
    def queryset(self,request,queryset):
        today= timezone.now().date()
        if self.value() == "today":
            return queryset.filter(appointement_date__date=today)
        if self.value() == "upcoming":
            return queryset.filter(appointement_date__gt=today)
        if self.value() == "this_week":
            start_of_week = today - timedelta(days=today.weekday())
            end_of_week = start_of_week + timedelta(days=6)
            return queryset.filter(appointement_date__range=(start_of_week, end_of_week))
        return queryset

    

@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirm_appointement(modeladmin, request, queryset):
    queryset.update(status="CONFIRMED")
@admin.register(Appointement)
class AppointementAdminPers(admin.ModelAdmin):
    actions = [confirm_appointement]
    list_display = ("id", "reason", "status", "appointement_date", "doctor", "patient")
    list_filter = ("status", "appointement_date", "doctor", "patient", dateappointementfilter)
    list_editable = ("status",)
    search_fields = ("reason", "doctor__username", "patient__username")
    list_per_page = 2 
    ordering = ("-appointement_date",)
    fieldsets = (
        ("Description", {
            'fields': ("reason", "status", "prescription")
        }),("Date + duration", {
            'fields': ("appointement_date", "duration_minutes")
        }),("Doctor + Patient", {
            'fields': ("patient","doctor")
        }) ,("planification", {
            'fields': ("created_at", "updated_at")

        })
        
    )
    readonly_fields = ("created_at", "updated_at")
