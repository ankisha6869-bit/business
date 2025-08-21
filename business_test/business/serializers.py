from rest_framework import serializers
from django.db import transaction
from django.utils import timezone
import re
import uuid
from .mixin import Regex

from .models import Business
def generate_unique_business_id():
    """Generates a unique ID for a business."""
    return "BIZ-" + str(uuid.uuid4()).split("-")[0] # Example: BIZ-3fa85f

class BusinessSerializer(Regex,serializers.Serializer):
    
    
    businesses_id = serializers.IntegerField(read_only=True) 
    businesses_unique_id = serializers.CharField(required=False, read_only=True)
    businesses_user_name = serializers.CharField(
        max_length=255, 
        required=False, 
        allow_blank=True, 
        allow_null=True, 
        trim_whitespace=True,
        help_text="User-defined unique name for the business."
    )
    businesses_legal_name = serializers.CharField(
        max_length=255, 
        required=True, 
        allow_blank=False, 
        trim_whitespace=True,
        help_text="The official legal name of the business. Required."
    )
    businesses_organization_name = serializers.CharField(
        max_length=255, 
        required=False, 
        allow_blank=True, 
        allow_null=True, 
        trim_whitespace=True,
        help_text="The common organization name, if different from legal name."
    )
    businesses_gst_number = serializers.CharField(
        max_length=255, 
        required=False, 
        allow_blank=True, 
        allow_null=True, 
        trim_whitespace=True,
        help_text="Goods and Services Tax (GST) number, if applicable."
    )
    businesses_website = serializers.URLField(
        max_length=255, 
        required=False, 
        allow_blank=True, 
        allow_null=True,
        help_text="Official website URL of the business."
    )
    businesses_documents = serializers.CharField(
        required=False, 
        allow_blank=True, 
        allow_null=True,
        help_text="Text field for storing document references or paths (e.g., JSON string of file paths)."
    )
    businesses_logo = serializers.CharField(
        required=False, 
        allow_blank=True, 
        allow_null=True,
        help_text="Text field for storing logo data (e.g., base64 string or URL)."
    )
    businesses_is_active = serializers.BooleanField(
        required=False, 
        default=True,
        help_text="Indicates if the business is currently active."
    )



    def to_representation(self, instance):

        data = super().to_representation(instance)
        logo = data.get("businesses_logo")

        # Assuming logo is stored as a base64 string without the prefix
        if logo and not logo.startswith("data:image"):

            data["businesses_logo"] = f"data:image/jpeg;base64,{logo}" 

        return data

    # Custom Validators for specific fields
    def validate_businesses_gst_number(self, value):
        if value:
            if not re.match(Regex.regex_gst, value, re.IGNORECASE):
                raise serializers.ValidationError("Invalid GST number format.")
        return value

    def validate_businesses_user_name(self, value):

        if value and not re.match(r'^[a-zA-Z0-9_.-]+$', value):
            raise serializers.ValidationError("User name can only contain letters, numbers, underscores, dots, or hyphens.")
        return value

    def validate_businesses_legal_name(self, value):

        if value and not re.match(r'^[a-zA-Z0-9\s.,&()-]+$', value):
            raise serializers.ValidationError("Legal name contains invalid characters.")
        return value

    def validate_businesses_organization_name(self, value):

        if value and not re.match(r'^[a-zA-Z0-9\s.,&()-]+$', value):
            raise serializers.ValidationError("Organization name contains invalid characters.")
        return value

    def create(self, validated_data):

        try:
            with transaction.atomic():
                # Assign generated unique ID
                validated_data["businesses_unique_id"] = generate_unique_business_id()


                instance = Business.objects.create(**validated_data)
                return instance
        except Exception as e:
            raise serializers.ValidationError(f"Error creating business: {str(e)}")

    def update(self, instance, validated_data):

        try:
            with transaction.atomic():

                for attr, value in validated_data.items():
                    setattr(instance, attr, value)

                instance.save()
                return instance
        except Exception as e:
            raise serializers.ValidationError(f"Error updating business: {str(e)}")