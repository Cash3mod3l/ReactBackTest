import uuid

from django.db import models


class WorkPlace(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    type = models.IntegerField()
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    ipaddress = models.GenericIPAddressField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
