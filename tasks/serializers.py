from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """Full task serializer with all fields and related data"""
    
    created_by_email = serializers.EmailField(source='created_by.email', read_only=True)
    
    class Meta:
        model = Task
        fields = ('id', 'title', 'description', 'completed', 'created_at', 
                  'updated_at', 'created_by', 'created_by_email')
        read_only_fields = ('id', 'created_at', 'updated_at', 'created_by')
    
    def validate_title(self, value):
        """Validate task title"""
        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "Title must be at least 3 characters long"
            )
        return value.strip()


class TaskCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating new tasks"""
    
    class Meta:
        model = Task
        fields = ('title', 'description', 'completed')
    
    def validate_title(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "Title must be at least 3 characters long"
            )
        return value.strip()


class TaskUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating existing tasks"""
    
    class Meta:
        model = Task
        fields = ('title', 'description', 'completed')
        extra_kwargs = {
            'title': {'required': False},
            'description': {'required': False},
            'completed': {'required': False},
        }
    
    def validate_title(self, value):
        if value and len(value.strip()) < 3:
            raise serializers.ValidationError(
                "Title must be at least 3 characters long"
            )
        return value.strip() if value else value