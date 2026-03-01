from django.db import models


class Route(models.Model):

    path_prefix = models.CharField(
        max_length=255,
        unique=True,
        help_text="URL path prefix that triggers this route (e.g., /users)",
    )

    target_url = models.URLField(
        help_text="Backend service URL to forward requests to (e.g., http://127.0.0.1:8001)"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Route"
        verbose_name_plural = "Routes"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.path_prefix} → {self.target_url}"
