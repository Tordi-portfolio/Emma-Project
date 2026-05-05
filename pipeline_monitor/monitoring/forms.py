from django import forms
from .models import PipelineData

class PipelineDataForm(forms.ModelForm):
    class Meta:
        model = PipelineData
        fields = [
            'pressure',
            'flow_rate',
            'temperature',
            'density',
            'viscosity'
        ]