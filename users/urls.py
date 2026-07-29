from django.urls import path
from .views import SignUpAPI, LoginAPI, ProfileAPI, LogoutAPI
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('signup/', SignUpAPI.as_view()),
    path('login/', LoginAPI.as_view()),
    path('profile/', ProfileAPI.as_view()),
    path('logout/', LogoutAPI.as_view()),
    path('refresh_token/', TokenRefreshView.as_view()),
]