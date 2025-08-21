from django.db import models

class Business(models.Model):
    businesses_id = models.AutoField(primary_key=True) 
    businesses_unique_id = models.CharField(max_length=255, unique=True, null=True, blank=True) 
    businesses_user_name = models.CharField(max_length=255, unique=True, null=True, blank=True) 
    businesses_legal_name = models.CharField(max_length=255, unique=True, null=True, blank=True) 
    businesses_organization_name = models.CharField(max_length=255, unique=True, null=True, blank=True) 
    businesses_gst_number = models.CharField(max_length=255, unique=True, null=True, blank=True) 
    businesses_website = models.CharField(max_length=255, null=True, blank=True) 
    businesses_documents = models.TextField(null=True, blank=True)
    businesses_logo = models.TextField(null=True, blank=True)
    businesses_is_active = models.BooleanField(default=True) 
    businesses_is_deleted = models.BooleanField(default=False)
    businesses_created_at = models.DateTimeField(auto_now_add=True)
    businesses_updated_at = models.DateTimeField(auto_now=True) # This field will store the timestamp when the business record was last updated

    class Meta:
        db_table = 'businesses'