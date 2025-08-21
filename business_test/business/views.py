from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from django.core.exceptions import ObjectDoesNotExist

from .models import Business
from .serializers import BusinessSerializer

class BusinessListCreateView(APIView):


    def get(self, request):

        # Filter out businesses that are marked as deleted
        businesses = Business.objects.filter(businesses_is_deleted=False)
        # Serialize the queryset of businesses. `many=True` indicates it's a list of objects.
        serializer = BusinessSerializer(businesses, many=True)
        return Response({
            "success": True,
            "status": 200,
            "message": "Fetched business records successfully",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    @transaction.atomic
    def post(self, request):

        serializer = BusinessSerializer(data=request.data)
        
        # Validate the incoming data against the serializer's rules
        if serializer.is_valid():

            serializer.save()
            return Response({
                "success": True,
                "status": 201,
                "message": "Business created successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        # If validation fails, prepare a detailed error response.
        # It tries to get the first error field and its message for a more user-friendly error.
        error_field = list(serializer.errors.keys())[0] if serializer.errors else "unknown"
        error_message = serializer.errors[error_field][0] if serializer.errors else "Invalid input"

        return Response({
            "success": False,
            "status": 400,
            "message": "Invalid input",
            "error_field": error_field,
            "error": error_message
        }, status=status.HTTP_400_BAD_REQUEST)


class BusinessDetailView(APIView):


    def get_object(self, pk):

        try:
            return Business.objects.get(businesses_unique_id=pk, businesses_is_deleted=False)
        except Business.DoesNotExist:
            # If no business matches the criteria, return None
            return None

    def get(self, request, pk):

        # Attempt to get the business object
        business = self.get_object(pk)
        if not business:
            return Response({
                "success": False,
                "status": 404,
                "error": "Business not found"
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = BusinessSerializer(business)
        return Response({
            "success": True,
            "status": 200,
            "message": "Fetched business successfully",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

    @transaction.atomic
    def put(self, request, pk):

        business = self.get_object(pk)
        if not business:
            return Response({
                "success": False,
                "status": 404,
                "error": "Business not found"
            }, status=status.HTTP_404_NOT_FOUND)


        serializer = BusinessSerializer(business, data=request.data, partial=True)
        
        # Validate the incoming data
        if serializer.is_valid():

            serializer.save()
            return Response({
                "success": True,
                "status": 200,
                "message": "Business updated successfully",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        # If validation fails, prepare a detailed error response.
        error_message = list(serializer.errors.values())[0][0] if serializer.errors else "Invalid input"
        return Response({
            "success": False,
            "status": 400,
            "error": error_message
        }, status=status.HTTP_400_BAD_REQUEST)

    @transaction.atomic
    def delete(self, request, pk):

        # Attempt to get the business object to delete
        business = self.get_object(pk)
        if not business:
            return Response({
                "success": False,
                "status": 404,
                "error": "Business not found"
            }, status=status.HTTP_404_NOT_FOUND)

        business.businesses_is_deleted = True
        business.save()


        return Response({
            "success": True,
            "status": 200,
            "message": "Business soft-deleted successfully"
        }, status=status.HTTP_200_OK)