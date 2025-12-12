from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import NoteViewSet, RegisterView, LoginView, ProfileView


router = DefaultRouter()
router.register(r'notes', NoteViewSet, basename='note')


urlpatterns = [
path('', include(router.urls)),
path('register/', RegisterView.as_view(), name='register'),
path('login/', LoginView.as_view(), name='login'),
path('profile/', ProfileView.as_view(), name='profile'),
]