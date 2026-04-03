from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer
import random
from django.core.mail import send_mail
from .models import User
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


# registre view

class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            # 1. Save user but keep them inactive
            user = serializer.save()
            
            # 2. Generate and save OTP
            otp_code = str(random.randint(100000, 999999))
            user.otp = otp_code
            user.save()

            # 3. Send the OTP via Email
            try:
                send_mail(
                    'Verify your ProLeague Account',
                    f'Your verification code is: {otp_code}',
                    'monusinan4567@gmail.com',
                    [user.email],
                    fail_silently=False,
                )
            except Exception as e:
                return Response({"error": "Email failed to send"}, status=500)

            return Response({
                "message": "OTP sent! Please verify your email.",
                "email": user.email
            }, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# Login view

class LoginView(APIView):
    
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        try:
            User.objects.get(email=email)
        except User.DoesNotExist:

            return Response(
                {"error": "This email is not registered with ProLeague."}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        user = authenticate(request, email=email, password=password)

        if user is not None:

            refresh = RefreshToken.for_user(user)
            
            is_admin = (user.role == 'admin' or user.is_superuser)
            
            response = Response({
                "message": "Login successful",
                "is_admin": is_admin  
            }, status=status.HTTP_200_OK)

            response.set_cookie(
                key='access_token',
                value=str(refresh.access_token),
                httponly=True,
                secure=False,
                samesite='Lax',
                max_age=3600, 
                path='/',
            )
            response.set_cookie(
                key='refresh_token',
                value=str(refresh),
                httponly=True,
                secure=False,
                samesite='Lax',
                max_age=604800,
                path='/', 
            )
            return response
        
        return Response({"error": "Incorrect password. Please check and try again."}, status=status.HTTP_401_UNAUTHORIZED)  

# Refresh Token

class RefreshTokenView(APIView):

    def post(self, request):

        refresh_token = request.COOKIES.get('refresh_token')
        if not refresh_token:
            return Response({"error": "Incorrect password. Please check and try again."}, status=401)

        try:
            refresh = RefreshToken(refresh_token)
            response = Response({"status": "refreshed"})
            response.set_cookie(
                key='access_token',
                value=str(refresh.access_token),
                httponly=True,
                secure=False,
                samesite='Lax',
                max_age=3600
            )
            return response
        except:
            return Response({"error": "Invalid token"}, status=401)
        

# verifyopt registration

class VerifyOTPView(APIView):

    def post(self, request):
        email = request.data.get('email')
        otp_received = request.data.get('otp')

        try:
            user = User.objects.get(email=email)
            
            if user.otp == otp_received:
                user.is_verified=True
                user.is_active = True  
                user.otp = None        
                user.save()
                return Response({"message": "Verification successful! You can now login."}, status=200)
            
            return Response({"error": "Invalid OTP"}, status=400)
            
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)        


# logout view

class LogoutView(APIView):
    
    def post(self, request):
        response = Response({"message": "Logout successful"}, status=200)
        
        # You MUST use the same path and domain used when creating the cookie
        response.delete_cookie('access_token', path='/', samesite='Lax')
        response.delete_cookie('refresh_token', path='/', samesite='Lax')
        
        return response        

class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        image_url = request.build_absolute_uri(user.profile_image.url) if user.profile_image else None
        
        return Response({
            "username": user.username,
            "email": user.email,
            "role": user.role,
            "points": getattr(user, 'points', 0),
            "profile_image": image_url,
        })

    def put(self, request):
        user = request.user
        data = request.data

        # 1. Update basic info
        user.username = data.get('username', user.username)
        user.email = data.get('email', user.email)

        if 'profile_image' in request.FILES:
            user.profile_image = request.FILES['profile_image']

        new_password = data.get('password')
        if new_password and new_password.strip() != "":
            user.set_password(new_password)

        user.save()

        image_url = request.build_absolute_uri(user.profile_image.url) if user.profile_image else None

        return Response({
            "message": "Profile updated successfully!",
            "username": user.username,
            "email": user.email,
            "profile_image": image_url,
        })
    
# Forgot password

class ForgotPasswordView(APIView):
    def post(self, request):
        email = request.data.get('email')
        try:
            user = User.objects.get(email=email)
            otp = random.randint(1000, 9999)
            user.otp = otp 
            user.save()

            send_mail(
                'Password Reset OTP',
                f'Your OTP for resetting your ProLeague password is: {otp}',
                'monusinan4567@gmail.com',
                [email],
            )
            return Response({"message": "OTP sent to your email"}, status=200)
        except User.DoesNotExist:
            return Response({"error": "User with this email not found"}, status=404)

class ResetPasswordConfirmView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        new_password = request.data.get('password')

        try:
            user = User.objects.get(email=email, otp=otp)
            user.set_password(new_password)
            user.otp = None  
            user.save()
            return Response({"message": "Password reset successful!"}, status=200)
        except User.DoesNotExist:
            return Response({"error": "Invalid OTP or Email"}, status=400)
