from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiParameter,
    OpenApiExample,
)
from drf_spectacular.types import OpenApiTypes

from .models import Task
from .serializers import TaskSerializer, TaskCreateSerializer, TaskUpdateSerializer
from .permissions import IsTaskOwnerOrAdmin


# ==============================
# Reusable OpenAPI Examples
# ==============================

COMPLETED_TRUE = OpenApiExample(
    name="Completed Example",
    value=True,
    description="Returns only completed tasks",
)

COMPLETED_FALSE = OpenApiExample(
    name="Pending Example",
    value=False,
    description="Returns only incomplete tasks",
)

SEARCH_EXAMPLE = OpenApiExample(
    name="Search Example",
    value="meeting",
    description="Search tasks containing 'meeting'",
)

ORDERING_NEWEST = OpenApiExample(
    name="Newest First",
    value="-created_at",
)

ORDERING_OLDEST = OpenApiExample(
    name="Oldest First",
    value="created_at",
)

ORDERING_TITLE = OpenApiExample(
    name="Alphabetical",
    value="title",
)


@extend_schema_view(
    list=extend_schema(
        tags=["Tasks"],
        summary="List all tasks",
        description="""
Get a paginated list of tasks.

Admin users see all tasks.
Regular users see only their own tasks.
        """,
        parameters=[
            OpenApiParameter(
                name="completed",
                type=OpenApiTypes.BOOL,
                location=OpenApiParameter.QUERY,
                description="Filter by completion status",
                examples=[COMPLETED_TRUE, COMPLETED_FALSE],
            ),
            OpenApiParameter(
                name="search",
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description="Search in title and description",
                examples=[SEARCH_EXAMPLE],
            ),
            OpenApiParameter(
                name="ordering",
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description="Order results by field",
                examples=[ORDERING_NEWEST, ORDERING_OLDEST, ORDERING_TITLE],
            ),
            OpenApiParameter(
                name="page",
                type=OpenApiTypes.INT,
                location=OpenApiParameter.QUERY,
                description="Page number",
            ),
        ],
        responses={200: TaskSerializer(many=True)},
    ),
    create=extend_schema(
        tags=["Tasks"],
        summary="Create a new task",
        description="Create a new task. The authenticated user will be set as the creator.",
        request=TaskCreateSerializer,
        responses={201: TaskSerializer},
    ),
    retrieve=extend_schema(
        tags=["Tasks"],
        summary="Retrieve task details",
        responses={200: TaskSerializer},
    ),
    update=extend_schema(
        tags=["Tasks"],
        summary="Full update of task",
        request=TaskUpdateSerializer,
        responses={200: TaskSerializer},
    ),
    partial_update=extend_schema(
        tags=["Tasks"],
        summary="Partial update of task",
        request=TaskUpdateSerializer,
        responses={200: TaskSerializer},
    ),
    destroy=extend_schema(
        tags=["Tasks"],
        summary="Delete task",
        responses={204: None},
    ),
)
class TaskViewSet(viewsets.ModelViewSet):

    permission_classes = [IsAuthenticated, IsTaskOwnerOrAdmin]

    # Filtering / Searching / Ordering
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["completed"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "updated_at", "title", "completed"]
    ordering = ["-created_at"]

    def get_queryset(self):
        user = self.request.user

        if getattr(user, "role", None) == "admin":
            return Task.objects.select_related("created_by").all()

        return Task.objects.select_related("created_by").filter(
            created_by=user
        )

    def get_serializer_class(self):
        if self.action == "create":
            return TaskCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return TaskUpdateSerializer
        return TaskSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    # ==========================
    # CUSTOM ACTIONS
    # ==========================

    @extend_schema(
        tags=["Tasks"],
        summary="Get completed tasks",
        responses={200: TaskSerializer(many=True)},
    )
    @action(detail=False, methods=["get"])
    def completed(self, request):
        queryset = self.get_queryset().filter(completed=True)
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = TaskSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = TaskSerializer(queryset, many=True)
        return Response(serializer.data)

    @extend_schema(
        tags=["Tasks"],
        summary="Get pending tasks",
        responses={200: TaskSerializer(many=True)},
    )
    @action(detail=False, methods=["get"])
    def pending(self, request):
        queryset = self.get_queryset().filter(completed=False)
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = TaskSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = TaskSerializer(queryset, many=True)
        return Response(serializer.data)

    @extend_schema(
        tags=["Tasks"],
        summary="Mark task as complete",
        request=None,
        responses={200: TaskSerializer},
    )
    @action(detail=True, methods=["post"])
    def mark_complete(self, request, pk=None):
        task = self.get_object()
        task.completed = True
        task.save()
        return Response(TaskSerializer(task).data)

    @extend_schema(
        tags=["Tasks"],
        summary="Mark task as incomplete",
        request=None,
        responses={200: TaskSerializer},
    )
    @action(detail=True, methods=["post"])
    def mark_incomplete(self, request, pk=None):
        task = self.get_object()
        task.completed = False
        task.save()
        return Response(TaskSerializer(task).data)