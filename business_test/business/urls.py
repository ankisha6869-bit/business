from django.urls import path
from .views import BusinessListCreateView, BusinessDetailView

urlpatterns = [

    path('businesses/', BusinessListCreateView.as_view(), name='business-list-create'),

    path('businesses/<str:pk>/', BusinessDetailView.as_view(), name='business-detail'),
]