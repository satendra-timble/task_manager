from django.db import models
from django.conf import settings


class Task(models.Model):
    """
    Task model with all required fields.
    
    Fields:
    - id: Auto-generated primary key
    - title: Task title (required)
    - description: Detailed task description
    - completed: Boolean status
    - created_at: Timestamp when created
    - updated_at: Timestamp when last updated
    - created_by: Foreign key to User
    """
    
    title = models.CharField(max_length=255, db_index=True)
    description = models.TextField(blank=True, default='')
    completed = models.BooleanField(default=False, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tasks',
        help_text='User who created this task'
    )
    
    class Meta:
        db_table = 'tasks'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['created_by', 'completed']),
            models.Index(fields=['completed', '-created_at']),
        ]
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'
    
    def __str__(self):
        status = 'Completed' if self.completed else 'Pending'
        return f"{self.title} - {status}"