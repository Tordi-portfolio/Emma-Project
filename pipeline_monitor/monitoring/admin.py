from django.contrib import admin
from .models import PipelineData, Alert

admin.site.register(PipelineData)
admin.site.register(Alert)