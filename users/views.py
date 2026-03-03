from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model, authenticate
from drf_spectacular.utils import extend_schema, extend_schema_view

from .serializers import (
    UserSerializer,
    RegisterSerializer,
    LoginSerializer,
    ChangePasswordSerializer
)
from .permissions import IsAdminOrSelf

User = get_user_model()


@extend_schema(tags=['Authentication'])
class RegisterView(generics.CreateAPIView):
    """
    Register a new user.
    
    Create a new user account with email, password, and profile information.
    After registration, use the login endpoint to get JWT tokens.
    """
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer


@extend_schema(tags=['Authentication'])
class LoginView(generics.GenericAPIView):
    """
    User login.
    
    Authenticate user with email and password.
    Returns JWT access and refresh tokens along with user profile.
    
    **Access Token**: Valid for 1 hour
    **Refresh Token**: Valid for 1 day
    """
    permission_classes = (AllowAny,)
    serializer_class = LoginSerializer
    
    @extend_schema(
        request=LoginSerializer,
        responses={
            200: {
                'type': 'object',
                'properties': {
                    'refresh': {'type': 'string', 'description': 'JWT Refresh Token'},
                    'access': {'type': 'string', 'description': 'JWT Access Token'},
                    'user': {'$ref': '#/components/schemas/User'}
                }
            },
            401: {
                'type': 'object',
                'properties': {
                    'detail': {'type': 'string', 'example': 'Invalid credentials'}
                }
            }
        }
    )
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']
        
        # Authenticate using email
        user = authenticate(request, username=email, password=password)
        
        if user:
            refresh = RefreshToken.for_user(user)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user': UserSerializer(user).data
            })
        
        return Response(
            {'detail': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )


@extend_schema_view(
    list=extend_schema(
        tags=['Users'],
        description="List all users (Admin only)",
        summary="List users"
    ),
    retrieve=extend_schema(
        tags=['Users'],
        description="Get user details by ID",
        summary="Get user"
    ),
    update=extend_schema(
        tags=['Users'],
        description="Update user profile",
        summary="Update user"
    ),
    partial_update=extend_schema(
        tags=['Users'],
        description="Partially update user profile",
        summary="Partial update user"
    ),
    destroy=extend_schema(
        tags=['Users'],
        description="Delete user (Admin only)",
        summary="Delete user"
    ),
)
class UserViewSet(viewsets.ModelViewSet):
    """User management endpoints"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdminOrSelf]
    
    @extend_schema(
        tags=['Users'],
        description="Get current authenticated user's profile",
        summary="Get my profile",
        responses={200: UserSerializer}
    )
    @action(detail=False, methods=['get', 'put', 'patch'])
    def me(self, request):
        """Get or update current user profile"""
        if request.method == 'GET':
            serializer = self.get_serializer(request.user)
            return Response(serializer.data)
        
        # Update profile
        serializer = self.get_serializer(
            request.user,
            data=request.data,
            partial=request.method == 'PATCH'
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    
    @extend_schema(
        tags=['Users'],
        description="Change current user's password",
        summary="Change password",
        request=ChangePasswordSerializer,
        responses={
            200: {
                'type': 'object',
                'properties': {
                    'detail': {'type': 'string', 'example': 'Password changed successfully'}
                }
            }
        }
    )
    @action(detail=False, methods=['post'])
    def change_password(self, request):
        """Change current user's password"""
        serializer = ChangePasswordSerializer(
            data=request.data,
            context={'request': request}
        )
        serializer.is_valid(raise_exception=True)
        
        user = request.user
        user.set_password(serializer.validated_data['new_password'])
        user.save()
        
        return Response({'detail': 'Password changed successfully'})