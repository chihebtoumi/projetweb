from django.contrib import admin
from .models import *
from appointementapp.models import Appointement
from django.contrib.auth.admin import UserAdmin

# Register your models here.
#admin.site.register(User)
@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + ('information', {'fields': ('email','first_name','last_name')}),


class DoctorPerso(admin.StackedInline):
    model=Appointement
    extra=1
    fieldsets = (
        ("Description", {
            'fields': ("reason", "status", "prescription")
        }),("Date + duration", {
            'fields': ("appointement_date", "duration_minutes")
        }),("Patient", {
            'fields': ("patient",)

        })
        
    )
    readonly_fields = ("created_at", "updated_at")
class DoctorPersoClass(admin.ModelAdmin):
    inlines=[DoctorPerso,]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)
admin.site.register(Doctor,DoctorPersoClass)
admin.site.register(Patient)
admin.site.register(Speciality)
