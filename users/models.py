from django.db import models
from django.core.validators import EmailValidator
from django.utils import timezone

class User(models.Model):
    """
    User model representing a user in our system.
    This is the Model part of MVC - it defines the data structure.
    """
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('suspended', 'Suspended'),
    ]
    
    # Basic Information
    first_name = models.CharField(max_length=50, help_text="User's first name")
    last_name = models.CharField(max_length=50, help_text="User's last name")
    email = models.EmailField(unique=True, validators=[EmailValidator()], help_text="User's email address")
    phone = models.CharField(max_length=15, blank=True, null=True, help_text="User's phone number")
    
    # Personal Information
    date_of_birth = models.DateField(blank=True, null=True, help_text="User's date of birth")
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True, help_text="User's gender")
    address = models.TextField(blank=True, null=True, help_text="User's address")
    
    # System Information
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active', help_text="User's current status")
    created_at = models.DateTimeField(auto_now_add=True, help_text="When the user was created")
    updated_at = models.DateTimeField(auto_now=True, help_text="When the user was last updated")
    
    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"
    
    @property
    def full_name(self):
        """Return the user's full name."""
        return f"{self.first_name} {self.last_name}"
    
    def is_active(self):
        """Check if the user is active."""
        return self.status == 'active'
    
    def get_age(self):
        """Calculate user's age if date of birth is provided."""
        if self.date_of_birth:
            today = timezone.now().date()
            return today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
        return None