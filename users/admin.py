from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """
    Admin configuration for the User model.
    This provides a nice interface in Django admin for managing users.
    """
    list_display = [
        'full_name', 'email', 'phone', 'status', 
        'created_at', 'updated_at'
    ]
    list_filter = [
        'status', 'gender', 'created_at', 'updated_at'
    ]
    search_fields = [
        'first_name', 'last_name', 'email', 'phone'
    ]
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Personal Information', {
            'fields': ('date_of_birth', 'gender', 'address'),
            'classes': ('collapse',)
        }),
        ('System Information', {
            'fields': ('status', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    list_per_page = 25
    
    def get_queryset(self, request):
        """Optimize queries by selecting related fields."""
        return super().get_queryset(request).select_related()