from .views import RegisterView,LoginView,RefreshTokenView,VerifyOTPView,LogoutView,UserProfileView,ResetPasswordConfirmView,ForgotPasswordView
from django.urls import path

urlpatterns=[
  path('register/',RegisterView.as_view()),
  path('login/', LoginView.as_view(), name='login'),
  path('refresh/', RefreshTokenView.as_view(), name='token_refresh'),
  path('verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),
  path('logout/', LogoutView.as_view()),
  path('profile/',UserProfileView.as_view()),
  path('forgot-password/',ForgotPasswordView.as_view()),
  path('reset-password-confirm/',ResetPasswordConfirmView.as_view()),


]